#!/usr/bin/env python3
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

os.environ.setdefault('DB_PATH', os.path.join(tempfile.mkdtemp(), 'test.db'))
os.environ.update(COOKIE_INSECURE='1', SECRET_KEY='test')
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import casino  # noqa: E402
import levels  # noqa: E402


class Odds(unittest.TestCase):
    def test_every_machine_gives_back_about_96_percent(self):
        for rate in [casino.slot_rtp(m) for m in casino.SLOTS.values()] + [casino.plinko_rtp()]:
            self.assertAlmostEqual(rate, 0.96, delta=0.01)

    def test_roulette_gives_back_36_out_of_37_on_every_bet(self):
        for pari in casino.TAPIS:
            self.assertAlmostEqual(casino.roulette_rtp(pari), 36 / 37, msg=pari)

    def test_roulette_pays(self):
        for n, pari, win in ((7, 'rouge', 20), (7, 'noir', 0), (7, 'n7', 360), (7, 'd1', 30), (0, 'pair', 0), (0, 'bas', 0), (0, 'n0', 360)):
            with mock.patch.object(casino.rng, 'randrange', return_value=n):
                self.assertEqual(casino.draw('roulette', 10, {pari: 10})[1], win, (n, pari))

    def test_roulette_adds_up_every_chip(self):
        with mock.patch.object(casino.rng, 'randrange', return_value=7):
            result, win = casino.draw('roulette', 80, {'n7': 10, 'rouge': 20, 'c1': 10, 'pair': 40})
        self.assertEqual((result['gagnants'], win), (['n7', 'rouge', 'c1'], 360 + 40 + 30))

    def test_line(self):
        fruits = casino.SLOTS['fruits']
        self.assertEqual(casino.line_mult(fruits, ['wild', 'wild', 'wild']), 88)
        self.assertEqual(casino.line_mult(fruits, ['seven', 'wild', 'seven']), 18)
        self.assertEqual(casino.line_mult(fruits, ['bell', 'cherry', 'bell']), 1)
        self.assertEqual(casino.line_mult(fruits, ['cherry', 'lemon', 'bell']), 0)

    def test_plinko_pays_the_bin_of_its_path(self):
        with mock.patch.object(casino.rng, 'choice', return_value=1):
            self.assertEqual(casino.draw('plinko', 100), ({'dirs': [1] * 8}, 1000))


    def test_high_levels_fill_the_gauge_faster_but_need_real_time(self):
        self.assertEqual([casino.cells(n, 600) for n in (1, 4, 5, 8, 9, 22)], [1, 1, 2, 2, 3, 3])
        self.assertEqual([casino.cells(15, s) for s in (None, 19, 20, 60, 120)], [0, 0, 1, 2, 3])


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
        self.clock(0)

    def clock(self, days, hour=12):
        real = datetime.now(ZoneInfo(levels.TZ)) + timedelta(days=days)
        patch = mock.patch.object(casino, 'now', return_value=real.replace(hour=hour))
        patch.start()
        self.addCleanup(patch.stop)

    def state(self):
        with levels.db() as conn:
            return casino.tours_state(conn, self.uid)

    def exos(self, n, secs=60, points=100, at=None, level=1):
        with levels.db() as conn:
            for _ in range(n):
                conn.execute("INSERT INTO exo_log (account_id, subject, level, exo_id, ok, secs, points, at) "
                             "VALUES (?, 's', ?, 'e', 1, ?, ?, COALESCE(?, CURRENT_TIMESTAMP))", (self.uid, level, secs, points, at))

    def play(self, game='fruits', bet=10, paris=None):
        return self.c.post('/api/casino/play', json={'game': game, 'bet': bet, 'paris': paris})

    def test_four_cells_are_not_enough(self):
        self.exos(9, at='2026-01-01 12:00:00')
        self.exos(9, secs=5)
        self.exos(4)
        self.assertEqual((self.state()['tours'], self.state()['jauge']), (0, 4))
        self.assertEqual(self.play().status_code, 409)

    def test_full_gauge_gives_one_lot(self):
        self.exos(5)
        with mock.patch.object(casino, 'draw', return_value=({'dirs': []}, 0)):
            got = [self.play().status_code for _ in range(casino.LOT + 1)]
        self.assertEqual(got, [200] * casino.LOT + [409])

    def test_two_high_exercises_are_enough(self):
        self.exos(2, secs=200, level=12)
        self.assertEqual((self.state()['tours'], self.state()['jauge']), (casino.LOT, 1))

    def test_daily_cap(self):
        self.exos(casino.GAUGE * (casino.MAX_LOTS_DAY + 2))
        self.assertEqual((self.state()['tours'], self.state()['complet']), (casino.LOT * casino.MAX_LOTS_DAY, True))

    def test_kept_for_tomorrow_and_unlocked_by_an_exercise(self):
        self.exos(casino.GAUGE * 3 + 2)
        self.clock(1)
        s = self.state()
        self.assertEqual((s['tours'], s['gardes'], s['jauge']), (0, casino.MAX_KEPT, 2))
        tomorrow = (datetime.now(ZoneInfo('UTC')) + timedelta(days=1)).strftime('%Y-%m-%d %H:%M:%S')
        self.exos(1, at=tomorrow)
        s = self.state()
        self.assertEqual((s['tours'], s['gardes'], s['jauge']), (casino.MAX_KEPT, 0, 3))

    def test_closed_at_night(self):
        self.exos(5)
        for hour, code in ((22, 200), (23, 409), (2, 409), (5, 409), (6, 200)):
            self.clock(0, hour)
            self.assertEqual(self.play().status_code, code, hour)

    def test_bad_bets(self):
        self.exos(5, points=20)
        for bet in (-10, 0, 7, True, '10', 10.0, None, [10]):
            self.assertEqual(self.play(bet=bet).status_code, 400, bet)
        for paris in (None, {}, 'rouge', ['rouge'], {'n37': 10}, {'rouge': -10}, {'rouge': 0}, {'rouge': 15}, {'rouge': 10.0},
                      {'rouge': True}, {'rouge': '10'}, {'rouge': 2000, 'noir': 10}, {'rouge': 100, 'noir': -10}):
            self.assertEqual(self.play(game='roulette', paris=paris).status_code, 400, paris)
        self.assertEqual(self.play(game='roulette', paris={'rouge': 100, 'n7': 10}).status_code, 409)
        r = self.play(game='roulette', paris={'rouge': 50, 'n7': 10})
        self.assertEqual((r.status_code, r.get_json()['bet']), (200, 60))
        self.assertEqual(self.play(game=['fruits']).status_code, 400)
        self.assertEqual(self.c.post('/api/casino/play', json=[1]).status_code, 400)
        self.assertEqual(self.play(bet=500).status_code, 409)

    def test_points_and_main_board_do_not_move(self):
        self.exos(5, points=20)
        with mock.patch.object(casino, 'draw', return_value=({'dirs': []}, 0)):
            self.play(bet=100)
        with levels.db() as conn:
            self.assertEqual(levels.xp(conn, self.uid), 100)
            self.assertEqual(casino.jetons(conn, self.uid), 0)

    def test_board_only_shows_visible_winners(self):
        self.exos(5, points=20)
        with mock.patch.object(casino, 'draw', return_value=({'dirs': []}, 400)):
            self.play()
        with levels.db() as conn:
            self.assertNotIn(self.name, [r[1] for r in casino.boards(conn, '2000')['benefice']])
            conn.execute('UPDATE account SET leaderboard=1 WHERE id=?', (self.uid,))
            self.assertIn((self.uid, self.name, 390), [tuple(r) for r in casino.boards(conn, '2000')['benefice']])

    def test_pages(self):
        for url in ('/casino', '/casino?j=chat', '/casino?j=plinko&p=mois', '/casino?j=roulette', '/casino?j=x&p=x', '/classement'):
            self.assertEqual(self.c.get(url).status_code, 200, url)
        self.assertNotEqual(self.app.test_client().get('/casino').status_code, 200)


if __name__ == '__main__':
    unittest.main()
