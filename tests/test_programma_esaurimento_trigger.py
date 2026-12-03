import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock, patch

import main

SUFFIX = '/notifications/enqueue/programma-esaurimento'


def _fake_engine(rows):
    engine = MagicMock()
    conn = MagicMock()
    conn.execute.return_value.fetchall.return_value = rows
    engine.connect.return_value.__enter__.return_value = conn
    return engine


class ProgrammaEsaurimentoTriggerTest(unittest.TestCase):
    def _run(self, rows, hour):
        resp = MagicMock(status_code=200)
        resp.json.return_value = {'run_id': 1, 'ordini_count': 2}
        fake_now = MagicMock()
        fake_now.hour = hour
        with patch('sqlalchemy.create_engine', return_value=_fake_engine(rows)), \
                patch('src.config.database.DatabaseConfig'), \
                patch('requests.post', return_value=resp) as post, \
                patch('main._get_scheduler_base_url', return_value='http://sched'), \
                patch('main._scheduler_auth_headers', return_value={}), \
                patch('main.local_now', return_value=fake_now):
            main._trigger_scheduled_notifications(MagicMock(), datetime.now(timezone.utc))
        return [c.args[0] for c in post.call_args_list]

    def test_posts_at_configured_hour(self):
        urls = self._run([('programma_esaurimento_enabled', 'true'),
                          ('programma_esaurimento_hour', '7')], hour=7)
        self.assertEqual(len(urls), 1)
        self.assertTrue(urls[0].endswith(SUFFIX))

    def test_skips_other_hours_and_when_disabled(self):
        urls = self._run([('programma_esaurimento_enabled', 'true'),
                          ('programma_esaurimento_hour', '7')], hour=8)
        self.assertFalse([u for u in urls if u.endswith(SUFFIX)])
        urls = self._run([('programma_esaurimento_enabled', 'false'),
                          ('programma_esaurimento_hour', '7')], hour=7)
        self.assertFalse([u for u in urls if u.endswith(SUFFIX)])


class OrdiniRitardoTriggerTest(ProgrammaEsaurimentoTriggerTest):
    RITARDO = '/notifications/enqueue/ordini-ritardo'

    def test_posts_at_configured_hour(self):
        urls = self._run([('ordini_ritardo_enabled', 'true'),
                          ('ordini_ritardo_hour', '9')], hour=9)
        self.assertEqual([u for u in urls if u.endswith(self.RITARDO)], [urls[0]])

    def test_skips_other_hours_and_when_disabled(self):
        urls = self._run([('ordini_ritardo_enabled', 'true'),
                          ('ordini_ritardo_hour', '9')], hour=7)
        self.assertFalse([u for u in urls if u.endswith(self.RITARDO)])
        urls = self._run([('ordini_ritardo_enabled', 'false'),
                          ('ordini_ritardo_hour', '9')], hour=9)
        self.assertFalse([u for u in urls if u.endswith(self.RITARDO)])


if __name__ == '__main__':
    unittest.main()
