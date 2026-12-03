import logging

from sqlalchemy import text

from ..models.ordini_acquisto import SAP_OrdiniAcquisto
from .base import SyncStrategy, TableMapping
from ..utils.transformers import safe_string, safe_int, safe_datetime

logger = logging.getLogger(__name__)

# Le testate collegate a una RFQ restano: senza, il reconciler ricollegherebbe la RFQ a un altro ordine.
_ORDINI_CON_RFQ = (
    "(SELECT ordine_acquisto_id FROM sap.richieste_offerte WHERE ordine_acquisto_id IS NOT NULL)"
)


_ORDINI_ACQUISTO_QUERY = """
SELECT
    DocEntry,
    DocNum,
    DocDate,
    DocDueDate,
    CardCode,
    DocStatus,
    UpdateDate,
    UpdateTS
FROM dbo.OPOR
WHERE DocDate >= DATEADD(year, -1, GETDATE())
  AND EXISTS (
      SELECT 1 FROM dbo.POR1 p
      INNER JOIN dbo.OITM i ON p.ItemCode = i.ItemCode
      WHERE p.DocEntry = dbo.OPOR.DocEntry
        AND (i.QryGroup14 = 'Y' OR i.QryGroup15 = 'Y' OR i.QryGroup16 = 'Y')
  )
""".strip()


def _map_doc_status(value):
    """Mappa DocStatus SAP (C/O) in status leggibile (CHIUSO/APERTO)"""
    if value == 'C':
        return 'CHIUSO'
    return 'APERTO'


def _delete_ordini_fuori_filtro(pg_session, rows):
    """
    Cancella le testate che SAP non restituisce più (più vecchie di un anno o senza
    righe con articoli QryGroup14/15/16): le loro righe le toglie già il truncate
    di ordini_acquisto_lines. Le entrate merci perdono il riferimento, come fa già
    il loro sync per gli ordini assenti (_align_order_reference).
    """
    if not rows:
        logger.warning("Nessun ordine da SAP: skip pulizia testate fuori filtro")
        return 0

    params = {"ids": [row.DocEntry for row in rows]}
    pg_session.execute(
        text(
            f"""
            UPDATE sap.entrata_merci_lines SET cod_order_acquisto = NULL, order_line = NULL
            WHERE cod_order_acquisto <> ALL(:ids)
              AND cod_order_acquisto NOT IN {_ORDINI_CON_RFQ}
            """
        ),
        params,
    )
    result = pg_session.execute(
        text(
            f"""
            DELETE FROM sap.ordini_acquisto
            WHERE id <> ALL(:ids)
              AND id NOT IN {_ORDINI_CON_RFQ}
            """
        ),
        params,
    )
    if result.rowcount:
        logger.info(f"Cancellate {result.rowcount} testate ordini acquisto fuori filtro SAP")
    return result.rowcount


MAPPING_ORDINI_ACQUISTO = TableMapping(
    sap_table="dbo.OPOR",
    pg_model=SAP_OrdiniAcquisto,  
    column_mappings={
        "DocEntry": "id",
        "DocNum": "code",
        "DocDate": "doc_date",
        "DocDueDate": "doc_due_date",
        "CardCode": "cod_business_partner",
        "DocStatus": "status",
        "UpdateDate": "_update_date",  # Campo temporaneo per la trasformazione
        "UpdateTS": "_update_ts"       # Campo temporaneo per la trasformazione
    },
    transformations={
        "code": safe_int,
        "doc_date": safe_datetime,
        "doc_due_date": safe_datetime,
        "cod_business_partner": safe_string,
        "status": _map_doc_status
    },
    primary_key_sap=["DocEntry"],
    sync_strategy=SyncStrategy.UPSERT,
    sap_query=_ORDINI_ACQUISTO_QUERY,
    # DocStatus può cambiare senza aggiornare UpdateDate/UpdateTS: serve full upsert ogni ciclo.
    always_full_sync=True,
    post_sync_callback=_delete_ordini_fuori_filtro,
)

