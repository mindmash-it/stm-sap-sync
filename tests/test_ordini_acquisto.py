import unittest
from datetime import datetime

from src.mappings.ordini_acquisto import MAPPING_ORDINI_ACQUISTO
from src.sync.engine import SyncEngine


class TestOrdiniAcquistoSync(unittest.TestCase):
    def test_always_full_sync_skips_delta_filter(self):
        engine = SyncEngine.__new__(SyncEngine)
        last_sync = datetime(2026, 7, 21, 15, 27, 37)

        query = engine._build_sync_query(MAPPING_ORDINI_ACQUISTO, last_sync)

        self.assertIn("FROM dbo.OPOR", query)
        self.assertNotIn("CONVERT(date, UpdateDate)", query)
        self.assertTrue(MAPPING_ORDINI_ACQUISTO.always_full_sync)

    def test_doc_status_mapping(self):
        row = MAPPING_ORDINI_ACQUISTO.transform_row({
            "DocEntry": 1,
            "DocNum": 100,
            "DocDate": "2026-07-21",
            "DocDueDate": "2026-07-28",
            "CardCode": "C0001",
            "DocStatus": "C",
            "UpdateDate": "2026-07-21",
            "UpdateTS": 120000,
        })
        self.assertEqual(row["status"], "CHIUSO")

        row_open = MAPPING_ORDINI_ACQUISTO.transform_row({
            "DocEntry": 2,
            "DocNum": 101,
            "DocDate": "2026-07-21",
            "DocDueDate": "2026-07-28",
            "CardCode": "C0001",
            "DocStatus": "O",
            "UpdateDate": "2026-07-21",
            "UpdateTS": 120000,
        })
        self.assertEqual(row_open["status"], "APERTO")


if __name__ == "__main__":
    unittest.main()
