"""
Utility di debug: fotografa ogni N secondi lo stato lato Deposyta (TUTTE le
colonne di v_objects_locations e Oggetti, senza filtro su Location, per
osservare anche eventuali righe in location diverse da 'Magazzino' durante
una movimentazione) e lo stato mirror lato Postgres (magazzino) per una
lista di articoli, per dimostrare se un flip di giacenza nasce lato Deposyta
o nel nostro pipeline di sync, e se altri campi (es. v_objects_locations.State)
permettono di riconoscere/ignorare le condizioni di azzeramento transitorio.

Strettamente READ-ONLY su entrambi i DB (solo SELECT, nessun commit/INSERT/
UPDATE/DELETE). Non interferisce con enrich_deposita_stock() che gira in
parallelo nel processo principale (quella funzione usa una query più
ristretta e filtrata, _DEPOSYTA_STOCK_QUERY in deposyta_enrichment.py).

Uso:
    python scripts/deposyta_flip_watcher.py [--codici DE01027,DE00074]
        [--auto-discover] [--interval-seconds 60] [--output-dir /tmp/...]
        [--max-iterations N]

Stop pulito (SIGINT/SIGTERM): chiude il file JSONL e stampa un riepilogo.
"""
import argparse
import json
import os
import signal
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv('.env')
os.environ.setdefault('DEPOSYTA_DB_DRIVER', 'SQL Server')

from sqlalchemy import bindparam, text

from src.config.database import DatabaseConfig
from src.sync.deposyta_enrichment import normalizza_qta_confezione, pezzi_da_confezioni

_shutdown_event = threading.Event()

# Query diagnostica: TUTTE le colonne di v_objects_locations (vol_*) e
# Oggetti (o_*), SENZA il filtro "Location = 'Magazzino'" della query di
# produzione — filtriamo solo sui codici osservati, per vedere anche righe
# in altre location (es. durante una movimentazione robot).
# Colonne accertate via INFORMATION_SCHEMA.COLUMNS il 28/08/2026.
_FULL_DEPOSYTA_QUERY = text(
    """
    SELECT
        LTRIM(RTRIM(vol.Code3)) AS join_code,
        vol.Code1 AS vol_Code1, vol.Code2 AS vol_Code2, vol.Code3 AS vol_Code3,
        vol.Description AS vol_Description, vol.Type AS vol_Type, vol.State AS vol_State,
        vol.MinQuantity AS vol_MinQuantity, vol.Quantity AS vol_Quantity,
        vol.Location AS vol_Location, vol.OSI AS vol_OSI,
        o.ID AS o_ID, o.EliminatoIl AS o_EliminatoIl, o.QtaConfezione AS o_QtaConfezione,
        o.Tipo AS o_Tipo, o.Stato AS o_Stato, o.Codice AS o_Codice, o.Codice2 AS o_Codice2,
        o.Descrizione AS o_Descrizione, o.Costo AS o_Costo, o.IDProduttore AS o_IDProduttore,
        o.QtaRiordino AS o_QtaRiordino, o.TempoDiConsegna AS o_TempoDiConsegna,
        o.VComboFornitura AS o_VComboFornitura, o.Scadenza AS o_Scadenza,
        o.MaxOreUtilizzo AS o_MaxOreUtilizzo, o.MinutiUtilizzo AS o_MinutiUtilizzo,
        o.IDNew AS o_IDNew, o.IDUsd AS o_IDUsd, o.IDRig AS o_IDRig, o.Note AS o_Note,
        o.Prezzo AS o_Prezzo, o.PrcSconto AS o_PrcSconto,
        o.VComboMantieniPos AS o_VComboMantieniPos, o.VComboGsLotti AS o_VComboGsLotti,
        o.VComboUsaVedi AS o_VComboUsaVedi, o.VcbSoloListe AS o_VcbSoloListe,
        o.[VcbUnitàMis] AS o_VcbUnitaMis, o.OSI AS o_OSI, o.Codice3 AS o_Codice3
    FROM dbo.v_objects_locations vol
    INNER JOIN dbo.Oggetti o
        ON LTRIM(RTRIM(o.Codice3)) = LTRIM(RTRIM(vol.Code3))
    WHERE LTRIM(RTRIM(vol.Code3)) IN :codes
    """
).bindparams(bindparam("codes", expanding=True))


def _handle_signal(signum, _frame):
    print(f"[watcher] Segnale {signum} ricevuto, chiudo dopo l'iterazione corrente...", flush=True)
    _shutdown_event.set()


def _discover_codes(pg_session) -> list[str]:
    """Tutti gli articoli categoria DEPOSITA (indipendentemente dal legame art_equivalente)."""
    rows = pg_session.execute(
        text(
            """
            SELECT id
            FROM sap.anagrafica_articoli
            WHERE categoria = 'DEPOSITA'
            ORDER BY 1
            """
        )
    ).fetchall()
    return [r[0] for r in rows]


def _row_to_dict(row) -> dict:
    d = dict(row._mapping)
    d.pop("join_code", None)
    return d


def _read_deposyta_snapshot(deposyta_session, codes: set[str]) -> dict[str, dict]:
    """Legge TUTTE le righe (tutte le location) e TUTTE le colonne per i codici osservati."""
    result = {code: {"ok": True, "error": None, "rows": []} for code in codes}
    try:
        rows = deposyta_session.execute(_FULL_DEPOSYTA_QUERY, {"codes": list(codes)}).fetchall()
    except Exception as e:
        for code in codes:
            result[code] = {"ok": False, "error": f"{type(e).__name__}: {e}", "rows": []}
        return result

    for row in rows:
        row_map = dict(row._mapping)
        codice = (row_map.get("join_code") or "").strip()
        if codice not in codes:
            continue
        row_dict = _row_to_dict(row)
        # Riassunto comodo per la riga "operativa" (quella con Location='Magazzino'),
        # calcolato con la stessa logica di produzione, per continuità con le analisi precedenti.
        if (row_dict.get("vol_Location") or "").strip() == "Magazzino":
            qta_confezione = row_dict.get("o_QtaConfezione")
            row_dict["_qta_confezione_oggetti"] = normalizza_qta_confezione(qta_confezione)
            row_dict["_quantita_pezzi_calcolata"] = pezzi_da_confezioni(
                row_dict.get("vol_Quantity"), qta_confezione
            )
        result[codice]["rows"].append(row_dict)
    return result


_PG_ANAGRAFICA_QUERY = text(
    """
    SELECT id, categoria, ubicazione, art_equivalente
    FROM sap.anagrafica_articoli
    WHERE id = ANY(:codes)
    """
)
_PG_MAGAZZINO_QUERY = text(
    """
    SELECT articolo, posizione, quantita, data_aggiornamento, note
    FROM magazzino
    WHERE articolo = ANY(:codes)
    ORDER BY articolo, posizione
    """
)


def _read_postgres_snapshot(pg_session, codes: set[str]) -> dict[str, dict]:
    """Legge in due query batch (non una per codice) anagrafica e magazzino per tutti i codici."""
    codes_list = list(codes)
    result = {
        code: {"ok": True, "error": None, "anagrafica": None, "magazzino_righe": []}
        for code in codes
    }
    try:
        anagrafica_rows = pg_session.execute(
            _PG_ANAGRAFICA_QUERY, {"codes": codes_list}
        ).mappings().all()
        for r in anagrafica_rows:
            result[r["id"]]["anagrafica"] = {
                "categoria": r["categoria"],
                "ubicazione": r["ubicazione"],
                "art_equivalente": r["art_equivalente"],
            }

        magazzino_rows = pg_session.execute(
            _PG_MAGAZZINO_QUERY, {"codes": codes_list}
        ).mappings().all()
        for r in magazzino_rows:
            result[r["articolo"]]["magazzino_righe"].append(
                {
                    "posizione": r["posizione"],
                    "quantita": float(r["quantita"]) if r["quantita"] is not None else None,
                    "data_aggiornamento": r["data_aggiornamento"].isoformat()
                    if r["data_aggiornamento"]
                    else None,
                    "note": r["note"],
                }
            )
    except Exception as e:
        for code in codes:
            result[code] = {"ok": False, "error": f"{type(e).__name__}: {e}"}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--codici",
        default="DE01027",
        help="Lista di codici articolo separati da virgola (default: DE01027)",
    )
    parser.add_argument(
        "--auto-discover",
        action="store_true",
        help="Aggiunge tutti gli articoli DEPOSITA che sono art_equivalente di qualcos'altro",
    )
    parser.add_argument("--interval-seconds", type=float, default=60.0)
    parser.add_argument("--output-dir", default="/tmp/deposyta_flip_watcher")
    parser.add_argument("--max-iterations", type=int, default=None)
    args = parser.parse_args()

    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)

    config = DatabaseConfig()

    codes = {c.strip() for c in args.codici.split(",") if c.strip()}
    if args.auto_discover:
        pg = config.get_pg_session()
        try:
            discovered = _discover_codes(pg)
        finally:
            pg.close()
        print(f"[watcher] Auto-discover: {len(discovered)} articoli DEPOSITA con equivalente collegato", flush=True)
        codes |= set(discovered)

    if not codes:
        print("[watcher] Nessun codice da osservare, esco.")
        return

    print(f"[watcher] Osservo {len(codes)} codici: {sorted(codes)}", flush=True)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    start_ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_path = output_dir / f"deposyta_flip_watch_{start_ts}.jsonl"
    print(f"[watcher] Output: {output_path}", flush=True)

    iteration = 0
    errors_deposyta = 0
    errors_postgres = 0
    last_seen = {}

    with output_path.open("a", encoding="utf-8") as fh:
        while not _shutdown_event.is_set():
            iteration += 1
            ts_iso = datetime.now(timezone.utc).isoformat()

            deposyta_session = None
            pg_session = None
            try:
                deposyta_session = config.get_deposyta_session()
                deposyta_snap = _read_deposyta_snapshot(deposyta_session, codes)
            finally:
                if deposyta_session is not None:
                    deposyta_session.close()

            try:
                pg_session = config.get_pg_session()
                postgres_snap = _read_postgres_snapshot(pg_session, codes)
            finally:
                if pg_session is not None:
                    pg_session.close()

            for code in sorted(codes):
                dep = deposyta_snap.get(code, {"ok": False, "error": "codice non processato", "rows": []})
                pg_res = postgres_snap.get(code, {"ok": False, "error": "codice non processato"})
                if not dep.get("ok"):
                    errors_deposyta += 1
                if not pg_res.get("ok"):
                    errors_postgres += 1

                record = {
                    "ts_iso": ts_iso,
                    "iter": iteration,
                    "codice_articolo": code,
                    "deposyta": dep,
                    "postgres": pg_res,
                }
                fh.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")

                prev = last_seen.get(code)
                if prev is not None and prev != (dep, pg_res):
                    print(f"[watcher] iter={iteration} CAMBIAMENTO su {code}: {record}", flush=True)
                last_seen[code] = (dep, pg_res)

            fh.flush()
            os.fsync(fh.fileno())

            if args.max_iterations and iteration >= args.max_iterations:
                break

            _shutdown_event.wait(args.interval_seconds)

    print(
        f"[watcher] Riepilogo: {iteration} iterazioni, "
        f"{errors_deposyta} errori lato Deposyta, {errors_postgres} errori lato Postgres. "
        f"File: {output_path}",
        flush=True,
    )


if __name__ == "__main__":
    main()
