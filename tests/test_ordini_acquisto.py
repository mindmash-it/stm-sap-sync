import unittest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import MagicMock

from src.mappings.ordini_acquisto import MAPPING_ORDINI_ACQUISTO, _delete_ordini_fuori_filtro
from src.sync.engine import SyncEngine


class TestDeleteOrdiniFuoriFiltro(unittest.TestCase):
    def test_nessuna_riga_da_sap_non_cancella_nulla(self):
        session = MagicMock()

        deleted = _delete_ordini_fuori_filtro(session, [])

        self.assertEqual(deleted, 0)
        session.execute.assert_not_called()

    def test_scollega_entrate_merci_poi_cancella_le_testate_non_restituite(self):
        session = MagicMock()
        delete_result = MagicMock(rowcount=3)
        session.execute.side_effect = [MagicMock(), delete_result]
        rows = [SimpleNamespace(DocEntry=10), SimpleNamespace(DocEntry=20)]

        deleted = _delete_ordini_fuori_filtro(session, rows)

        self.assertEqual(deleted, 3)
        update_sql, delete_sql = (str(c.args[0]) for c in session.execute.call_args_list)
        self.assertIn("UPDATE sap.entrata_merci_lines", update_sql)
        self.assertIn("DELETE FROM sap.ordini_acquisto", delete_sql)
        # le testate collegate a una RFQ restano: il reconciler non deve ricollegarle altrove
        self.assertIn("richieste_offerte", delete_sql)
        self.assertIn("richieste_offerte", update_sql)
        for c in session.execute.call_args_list:
            self.assertEqual(sorted(c.args[1]["ids"]), [10, 20])

    def test_mapping_usa_il_callback(self):
        self.assertIs(MAPPING_ORDINI_ACQUISTO.post_sync_callback, _delete_ordini_fuori_filtro)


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
