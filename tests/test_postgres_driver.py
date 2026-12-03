import unittest

import sqlalchemy


class PostgresDriverTest(unittest.TestCase):
    """Gli URL postgresql:// devono trovare il driver installato.

    SQLAlchemy 2.1 li apre con psycopg 3 invece di psycopg2: un aggiornamento
    del genere passava i test (nessuno apre Postgres) e rompeva il deploy.
    """

    def test_postgresql_url_has_an_installed_driver(self):
        engine = sqlalchemy.create_engine('postgresql://u:p@localhost/db')  # non si connette
        self.assertTrue(engine.dialect.dbapi)


if __name__ == '__main__':
    unittest.main()
