import unittest
from unittest.mock import MagicMock, call

from src.mappings.anagrafica_articoli import _cleanup_obsolete_articoli


class AnagraficaArticoliCleanupTestCase(unittest.TestCase):
    def test_skip_cleanup_when_no_valid_codes(self):
        session = MagicMock()

        deleted = _cleanup_obsolete_articoli(session, set())

        self.assertEqual(deleted, 0)
        session.execute.assert_not_called()

    def test_skip_cleanup_when_all_pg_rows_are_valid(self):
        session = MagicMock()
        session.execute.return_value.fetchall.return_value = []

        deleted = _cleanup_obsolete_articoli(session, {"A001", "A002"})

        self.assertEqual(deleted, 0)
        session.execute.assert_called_once()

    def test_cleanup_deletes_related_rows_for_obsolete_articles(self):
        session = MagicMock()
        select_result = MagicMock()
        select_result.fetchall.return_value = [("OBS1",), ("OBS2",)]
        delete_result = MagicMock()
        delete_result.rowcount = 2
        session.execute.side_effect = [select_result, MagicMock(), MagicMock(), delete_result]

        deleted = _cleanup_obsolete_articoli(session, {"A001"})

        self.assertEqual(deleted, 2)
        self.assertEqual(session.execute.call_count, 4)
        obsolete_calls = [
            call.args[1]["obsolete_ids"]
            for call in session.execute.call_args_list[1:]
        ]
        self.assertEqual(obsolete_calls, [["OBS1", "OBS2"], ["OBS1", "OBS2"], ["OBS1", "OBS2"]])
        session.flush.assert_called_once()


if __name__ == "__main__":
    unittest.main()
