"""Probe una tantum (read-only): cerca evidenza di attivita' odierna sul magazzino Deposyta,
su TUTTI gli articoli (non solo quelli monitorati dal watcher)."""
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv('.env')
os.environ.setdefault('DEPOSYTA_DB_DRIVER', 'SQL Server')

from sqlalchemy import text
from src.config.database import DatabaseConfig

config = DatabaseConfig()
dep = config.get_deposyta_session()

print("=== Tabelle nello schema dbo ===")
tables = dep.execute(
    text("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_SCHEMA='dbo' ORDER BY 1")
).fetchall()
for t in tables:
    print(" ", t[0])

print("\n=== Totale quantita' per Location (TUTTI gli articoli) ===")
rows = dep.execute(
    text(
        """
        SELECT LTRIM(RTRIM(Location)) AS loc, COUNT(*) AS n_righe, SUM(Quantity) AS tot_qty
        FROM dbo.v_objects_locations
        GROUP BY LTRIM(RTRIM(Location))
        ORDER BY loc
        """
    )
).fetchall()
for r in rows:
    print(f"  {r[0]}: {r[1]} righe, tot quantity={r[2]}")

print("\n=== Oggetti.EliminatoIl: eventi di eliminazione recenti (ultimi 5 giorni) ===")
# EliminatoIl e' bigint, probabile epoch ms o simile; proviamo entrambe le interpretazioni
now_ms = int(datetime.now(timezone.utc).timestamp() * 1000)
five_days_ms = now_ms - 5 * 24 * 3600 * 1000
rows = dep.execute(
    text(
        """
        SELECT COUNT(*) FROM dbo.Oggetti WHERE EliminatoIl > 0
        """
    )
).fetchall()
print("  Oggetti con EliminatoIl > 0 (totale storico):", rows[0][0])

rows = dep.execute(
    text(
        """
        SELECT TOP 5 ID, Codice, Codice3, EliminatoIl
        FROM dbo.Oggetti
        WHERE EliminatoIl > 0
        ORDER BY EliminatoIl DESC
        """
    )
).fetchall()
print("  Ultimi 5 EliminatoIl (piu' recenti, valore grezzo):")
for r in rows:
    print(f"    ID={r[0]} Codice={r[1]} Codice3={r[2]} EliminatoIl={r[3]}")

dep.close()
