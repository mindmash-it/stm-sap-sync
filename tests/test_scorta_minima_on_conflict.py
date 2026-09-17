import unittest

from sqlalchemy.dialects.postgresql import insert

from src.mappings.anagrafica_articoli import (
    MAPPING_ANAGRAFICHE_ARTICOLI,
    scorta_minima_on_conflict,
)
from src.models.anagrafica_articoli import SAP_AnagraficheArticoli
from src.sync.engine import build_conflict_update_set


class ScortaMinimaOnConflictTestCase(unittest.TestCase):
    def test_case_keeps_existing_value_for_gescor_categoria(self):
        stmt = insert(SAP_AnagraficheArticoli)
        expr = scorta_minima_on_conflict(stmt, SAP_AnagraficheArticoli.__table__)
        sql = str(expr.compile(compile_kwargs={"literal_binds": True}))
        self.assertIn("MODULA", sql)
        self.assertIn("DEPOSITA", sql)
        self.assertIn("anagrafica_articoli.scorta_minima", sql)

    def test_mapping_registers_scorta_minima_conflict_override(self):
        overrides = MAPPING_ANAGRAFICHE_ARTICOLI.conflict_set_overrides or {}
        self.assertIn("scorta_minima", overrides)
        self.assertIs(overrides["scorta_minima"], scorta_minima_on_conflict)

    def test_conflict_set_uses_case_for_scorta_minima_not_excluded(self):
        stmt = insert(SAP_AnagraficheArticoli)
        set_ = build_conflict_update_set(
            stmt,
            MAPPING_ANAGRAFICHE_ARTICOLI,
            ["description", "scorta_minima"],
        )
        self.assertEqual(set_["description"], stmt.excluded["description"])
        scorta_sql = str(set_["scorta_minima"].compile(compile_kwargs={"literal_binds": True}))
        excluded_sql = str(stmt.excluded["scorta_minima"].compile())
        self.assertNotEqual(scorta_sql, excluded_sql)
        self.assertIn("MODULA", scorta_sql)

    def test_tables_without_override_still_use_excluded_values(self):
        class Mapping:
            pg_model = SAP_AnagraficheArticoli
            conflict_set_overrides = {}

        stmt = insert(SAP_AnagraficheArticoli)
        set_ = build_conflict_update_set(stmt, Mapping, ["scorta_minima"])
        self.assertEqual(set_["scorta_minima"], stmt.excluded["scorta_minima"])
