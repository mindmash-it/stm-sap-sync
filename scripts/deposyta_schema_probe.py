"""Probe una tantum (read-only): elenca tutte le colonne di v_objects_locations e Oggetti."""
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

for table in ("v_objects_locations", "Oggetti"):
    rows = dep.execute(
        text(
            """
            SELECT COLUMN_NAME, DATA_TYPE
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = 'dbo' AND TABLE_NAME = :t
            ORDER BY ORDINAL_POSITION
            """
        ),
        {"t": table},
    ).fetchall()
    print(f"\n=== dbo.{table} ({len(rows)} colonne) ===")
    for r in rows:
        print(f"  {r[0]}: {r[1]}")

dep.close()
