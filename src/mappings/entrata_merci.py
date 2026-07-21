from ..models.entrata_merci import SAP_EntrataMerci
from .base import SyncStrategy, TableMapping
from ..utils.transformers import safe_datetime, safe_int, safe_string


_ENTRATA_MERCI_MIN_SYNC_DATE = '2025-04-01'
_ENTRATA_MERCI_MAX_LOOKBACK_YEARS = 2

# Dal 01.04.2025 in poi, ma non oltre 2 anni di storico rispetto a oggi.
_ENTRATA_MERCI_SINCE_EXPR = (
    "CASE "
    f"WHEN CAST('{_ENTRATA_MERCI_MIN_SYNC_DATE}' AS DATE) "
    f"> DATEADD(year, -{_ENTRATA_MERCI_MAX_LOOKBACK_YEARS}, CAST(GETDATE() AS DATE)) "
    f"THEN CAST('{_ENTRATA_MERCI_MIN_SYNC_DATE}' AS DATE) "
    f"ELSE DATEADD(year, -{_ENTRATA_MERCI_MAX_LOOKBACK_YEARS}, CAST(GETDATE() AS DATE)) "
    "END"
)

_ENTRATA_MERCI_QUERY = f"""
SELECT
    DocEntry,
    DocDate,
    CardCode,
    DocStatus
FROM dbo.OPDN
WHERE DocDate >= {_ENTRATA_MERCI_SINCE_EXPR}
""".strip()


def _map_doc_status(value):
    """Mappa DocStatus SAP (C/O) in status (CLOSED/OPEN)."""
    if value == 'C':
        return 'CLOSED'
    return 'OPEN'


MAPPING_ENTRATA_MERCI = TableMapping(
    sap_table="dbo.OPDN",
    pg_model=SAP_EntrataMerci,
    column_mappings={
        "DocEntry": "id",
        "DocDate": "date_registration",
        "CardCode": "cod_business_partner",
        "DocStatus": "status",
    },
    transformations={
        "id": safe_int,
        "date_registration": safe_datetime,
        "cod_business_partner": safe_string,
        "status": _map_doc_status,
    },
    primary_key_sap=["DocEntry"],
    sync_strategy=SyncStrategy.TRUNCATE_INSERT,
    sap_query=_ENTRATA_MERCI_QUERY,
)
