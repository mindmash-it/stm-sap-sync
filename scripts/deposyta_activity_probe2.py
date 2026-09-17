"""Probe una tantum (read-only): schema e righe recenti di Prelievi/LogCarichi/Log/v_log."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv('.env')
os.environ.setdefault('DEPOSYTA_DB_DRIVER', 'SQL Server')

from sqlalchemy import text
from src.config.database import DatabaseConfig

config = DatabaseConfig()
dep = config.get_deposyta_session()

for table in ("Prelievi", "LogCarichi", "Log", "v_log"):
    print(f"\n=== dbo.{table} ===")
    cols = dep.execute(
        text(
            """
            SELECT COLUMN_NAME, DATA_TYPE
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA='dbo' AND TABLE_NAME=:t
            ORDER BY ORDINAL_POSITION
            """
        ),
        {"t": table},
    ).fetchall()
    print("colonne:", [f"{c[0]}({c[1]})" for c in cols])

    # prova a ordinare per la prima colonna che sembra una data/id crescente
    date_col = None
    for c in cols:
        name, dtype = c[0], c[1].lower()
        if dtype in ("datetime", "smalldatetime", "date", "datetime2") :
            date_col = name
            break
    if date_col is None:
        # fallback: prima colonna numerica che sembra un id
        for c in cols:
            if c[1].lower() in ("int", "bigint"):
                date_col = c[0]
                break

    try:
        if date_col:
            rows = dep.execute(
                text(f"SELECT TOP 5 * FROM dbo.[{table}] ORDER BY [{date_col}] DESC")
            ).fetchall()
        else:
            rows = dep.execute(text(f"SELECT TOP 5 * FROM dbo.[{table}]")).fetchall()
        colnames = [c[0] for c in cols]
        print(f"ultime 5 righe (ordinate per {date_col}):")
        for r in rows:
            print("  ", dict(zip(colnames, r)))
    except Exception as e:
        print("  errore lettura righe:", e)

dep.close()
