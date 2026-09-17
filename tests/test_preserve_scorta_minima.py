import unittest

from src.mappings.anagrafica_articoli import should_preserve_scorta_minima


class PreserveScortaMinimaRuleTestCase(unittest.TestCase):
    def test_preserves_for_modula(self):
        self.assertTrue(should_preserve_scorta_minima('MODULA'))

    def test_preserves_for_deposita(self):
        self.assertTrue(should_preserve_scorta_minima('DEPOSITA'))

    def test_does_not_preserve_for_ricambi(self):
        self.assertFalse(should_preserve_scorta_minima('RICAMBI'))

    def test_does_not_preserve_when_categoria_missing(self):
        self.assertFalse(should_preserve_scorta_minima(None))
        self.assertFalse(should_preserve_scorta_minima(''))

    def test_incoming_ricambi_does_not_preserve_even_if_was_gescor(self):
        self.assertFalse(should_preserve_scorta_minima('RICAMBI'))
