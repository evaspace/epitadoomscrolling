#!/usr/bin/env python3
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

os.environ.setdefault('DB_PATH', os.path.join(tempfile.mkdtemp(), 'test.db'))
os.environ.update(COOKIE_INSECURE='1', SECRET_KEY='test')
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import casino  # noqa: E402
import levels  # noqa: E402


class Odds(unittest.TestCase):
    def test_every_machine_gives_back_about_96_percent(self):
        for rate in [casino.slot_rtp(m) for m in casino.SLOTS.values()] + [casino.plinko_rtp()]:
            self.assertAlmostEqual(rate, 0.96, delta=0.01)

    def test_line(self):
        fruits = casino.SLOTS['fruits']
        self.assertEqual(casino.line_mult(fruits, ['wild', 'wild', 'wild']), 88)
        self.assertEqual(casino.line_mult(fruits, ['seven', 'wild', 'seven']), 18)
        self.assertEqual(casino.line_mult(fruits, ['bell', 'cherry', 'bell']), 1)
        self.assertEqual(casino.line_mult(fruits, ['cherry', 'lemon', 'bell']), 0)

    def test_plinko_pays_the_bin_of_its_path(self):
        with mock.patch.object(casino.rng, 'choice', return_value=1):
            self.assertEqual(casino.draw('plinko', 100), ({'dirs': [1] * 8}, 1000))


class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import app as app_module
        cls.app = app_module.app

    def setUp(self):
        import ratelimit
        ratelimit._hits.clear()
        self.c = self.app.test_client()
        self.name = 'cas_' + self._testMethodName[5:20]
        self.assertTrue(self.c.post('/api/register', json={'username': self.name, 'password': 'secret1'}).get_json())
        with self.c.session_transaction() as sess:
            self.uid = sess['uid']

    def exos(self, n, secs=60, points=100, at=None):
        with levels.db() as conn:
            for _ in range(n):
                conn.execute("INSERT INTO exo_log (account_id, subject, level, exo_id, ok, secs, points, at) "
                             "VALUES (?, 's', 1, 'e', 1, ?, ?, COALESCE(?, CURRENT_TIMESTAMP))", (self.uid, secs, points, at))

    def play(self, game='fruits', bet=10):
        return self.c.post('/api/casino/play', json={'game': game, 'bet': bet})

    def test_no_exercise_no_game(self):
        self.exos(1, at='2026-01-01 12:00:00')
        self.exos(1, secs=5)
        self.assertEqual(self.play().status_code, 409)

    def test_one_exercise_gives_three_games(self):
        self.exos(1)
        with mock.patch.object(casino, 'draw', return_value=({'dirs': []}, 0)):
            got = [self.play() for _ in range(4)]
        self.assertEqual([r.status_code for r in got], [200, 200, 200, 409])
        self.assertEqual((got[2].get_json()['tours'], got[2].get_json()['jetons']), (0, 70))

    def test_daily_cap(self):
        self.exos(casino.MAX_EXOS_DAY + 5)
        with levels.db() as conn:
            self.assertEqual(casino.tours_left(conn, self.uid), casino.MAX_EXOS_DAY * casino.TOURS_PER_EXO)

    def test_bad_bets(self):
        self.exos(1)
        for bet in (-10, 0, 7, True, '10', 10.0, None, [10]):
            self.assertEqual(self.play(bet=bet).status_code, 400, bet)
        self.assertEqual(self.play(game=['fruits']).status_code, 400)
        self.assertEqual(self.c.post('/api/casino/play', json=[1]).status_code, 400)
        self.assertEqual(self.play(bet=500).status_code, 409)

    def test_points_and_main_board_do_not_move(self):
        self.exos(1)
        with mock.patch.object(casino, 'draw', return_value=({'dirs': []}, 0)):
            self.play(bet=100)
        with levels.db() as conn:
            self.assertEqual(levels.xp(conn, self.uid), 100)
            self.assertEqual(casino.jetons(conn, self.uid), 0)

    def test_board_only_shows_visible_winners(self):
        self.exos(1)
        with mock.patch.object(casino, 'draw', return_value=({'dirs': []}, 400)):
            self.play()
        with levels.db() as conn:
            self.assertNotIn(self.name, [r[1] for r in casino.boards(conn, '2000')['benefice']])
            conn.execute('UPDATE account SET leaderboard=1 WHERE id=?', (self.uid,))
            self.assertIn((self.uid, self.name, 390), [tuple(r) for r in casino.boards(conn, '2000')['benefice']])

    def test_pages(self):
        for url in ('/casino', '/casino?j=chat', '/casino?j=plinko&p=mois', '/casino?j=x&p=x', '/classement'):
            self.assertEqual(self.c.get(url).status_code, 200, url)
        self.assertNotEqual(self.app.test_client().get('/casino').status_code, 200)


if __name__ == '__main__':
    unittest.main()
