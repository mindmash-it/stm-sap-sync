import unittest

from src.mappings.anagrafica_articoli import _post_transform_articoli, is_ordine_a_programma


class IsOrdineAProgrammaTest(unittest.TestCase):
    def test_programma_is_true(self):
        self.assertTrue(is_ordine_a_programma('PROGRAMMA'))

    def test_tolerates_spaces_and_case(self):
        self.assertTrue(is_ordine_a_programma(' programma '))
        self.assertTrue(is_ordine_a_programma('Programma'))

    def test_null_and_empty_are_false(self):
        self.assertIs(is_ordine_a_programma(None), False)
        self.assertIs(is_ordine_a_programma(''), False)

    def test_other_values_are_false(self):
        self.assertIs(is_ordine_a_programma('ALTRO'), False)


class PostTransformOrdineAProgrammaTest(unittest.TestCase):
    def test_sets_flag_and_drops_temp_field(self):
        row = _post_transform_articoli({'critico': None, '_pezzatura': 'PROGRAMMA'})
        self.assertIs(row['ordine_a_programma'], True)
        self.assertNotIn('_pezzatura', row)

    def test_missing_pezzatura_gives_false_not_none(self):
        row = _post_transform_articoli({'critico': None, '_pezzatura': None})
        self.assertIs(row['ordine_a_programma'], False)


if __name__ == '__main__':
    unittest.main()
