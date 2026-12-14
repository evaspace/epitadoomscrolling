from datetime import datetime
from itertools import product
from math import comb
from secrets import SystemRandom
from zoneinfo import ZoneInfo

from flask import Blueprint, jsonify, render_template, request, session

import levels

bp = Blueprint('casino', __name__)
rng = SystemRandom()

BETS = (10, 50, 100, 500)
TOURS_PER_EXO = 3
MIN_EXO_SECS = 20
MAX_EXOS_DAY = 20

WEIGHTS = {'cherry': 5, 'lemon': 5, 'bell': 4, 'bar': 3, 'seven': 2, 'diamond': 2, 'wild': 1}
LINES = ((0, 0, 0), (1, 1, 1), (2, 2, 2), (0, 1, 2), (2, 1, 0))
SLOTS = {
    'fruits': {'titre': 'Fruits', 'aide': 'Petits gains, souvent',
               'trois': {'cherry': 3, 'lemon': 4, 'bell': 6, 'bar': 10, 'seven': 18, 'diamond': 26, 'wild': 88},
               'deux': {'bell': 1, 'bar': 2, 'seven': 3, 'diamond': 5}},
    'chat': {'titre': 'Chat', 'aide': 'Gros gains, rarement',
             'trois': {'cherry': 6, 'lemon': 6, 'bell': 12, 'bar': 25, 'seven': 60, 'diamond': 80, 'wild': 1000},
             'deux': {}},
}
PLINKO_ROWS = 8
PLINKO = (10, 3, 1.5, 0.6, 0.4, 0.6, 1.5, 3, 10)
GAMES = {**{k: {'titre': m['titre'], 'aide': m['aide']} for k, m in SLOTS.items()},
         'plinko': {'titre': 'Plinko', 'aide': 'La bille choisit, gros gains sur les bords'}}

SCHEMA = '''
    CREATE TABLE IF NOT EXISTS casino_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        account_id INTEGER NOT NULL,
        game TEXT NOT NULL,
        bet INTEGER NOT NULL,
        win INTEGER NOT NULL,
        at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(account_id) REFERENCES account(id)
    );
    CREATE INDEX IF NOT EXISTS idx_casino_log ON casino_log(account_id, at);
'''


def init_casino_db():
    with levels.db() as conn:
        conn.executescript(SCHEMA)


def line_mult(machine, symbols):
    wilds = symbols.count('wild')
    if wilds == 3:
        return machine['trois']['wild']
    best = 0
    for s in set(symbols) - {'wild'}:
        n = symbols.count(s) + wilds
        best = max(best, machine['trois'][s] if n == 3 else machine['deux'].get(s, 0) if n == 2 else 0)
    return best


def slot_rtp(machine):
    total = sum(WEIGHTS.values())
    return sum(line_mult(machine, s) * WEIGHTS[s[0]] * WEIGHTS[s[1]] * WEIGHTS[s[2]]
               for s in product(WEIGHTS, repeat=3)) / total ** 3


def plinko_rtp():
    return sum(m * comb(PLINKO_ROWS, i) for i, m in enumerate(PLINKO)) / 2 ** PLINKO_ROWS


def draw(game, bet):
    if game == 'plinko':
        dirs = [rng.choice((-1, 1)) for _ in range(PLINKO_ROWS)]
        return {'dirs': dirs}, round(bet * PLINKO[dirs.count(1)])
    machine = SLOTS[game]
    reels = [rng.choices(list(WEIGHTS), list(WEIGHTS.values()), k=3) for _ in range(3)]
    mults = [line_mult(machine, [reels[i][row] for i, row in enumerate(line)]) for line in LINES]
    return {'reels': reels, 'lines': [i for i, m in enumerate(mults) if m]}, sum(mults) * bet // len(LINES)


def today_start():
    return levels.period_start('jour', datetime.now(ZoneInfo(levels.TZ)))


def tours_left(conn, uid):
    since = today_start()
    exos = conn.execute('SELECT COUNT(*) FROM exo_log WHERE account_id=? AND at >= ? AND secs >= ?',
                        (uid, since, MIN_EXO_SECS)).fetchone()[0]
    played = conn.execute('SELECT COUNT(*) FROM casino_log WHERE account_id=? AND at >= ?', (uid, since)).fetchone()[0]
    return max(0, min(exos, MAX_EXOS_DAY) * TOURS_PER_EXO - played)


def day_full(conn, uid):
    return conn.execute('SELECT COUNT(*) FROM casino_log WHERE account_id=? AND at >= ?',
                        (uid, today_start())).fetchone()[0] >= MAX_EXOS_DAY * TOURS_PER_EXO


def jetons(conn, uid):
    net = conn.execute('SELECT COALESCE(SUM(win - bet), 0) FROM casino_log WHERE account_id=?', (uid,)).fetchone()[0]
    return max(0, levels.xp(conn, uid) + net)


def boards(conn, since):
    q = ('SELECT a.id, a.username, {v} AS v FROM casino_log l JOIN account a ON a.id = l.account_id '
         'WHERE a.leaderboard = 1 AND a.board_ban = 0 AND l.at >= ? GROUP BY a.id HAVING v > 0 ORDER BY v DESC, a.username')
    return {'benefice': conn.execute(q.format(v='SUM(l.win - l.bet)'), (since,)).fetchall(),
            'gain': conn.execute(q.format(v='MAX(l.win)'), (since,)).fetchall()}


@bp.route('/casino')
@levels.login_required
def casino_page():
    game = request.args.get('j') if request.args.get('j') in GAMES else 'fruits'
    period = request.args.get('p') if request.args.get('p') in levels.PERIODS else 'semaine'
    uid = session['uid']
    with levels.db() as conn:
        raw = boards(conn, levels.period_start(period, datetime.now(ZoneInfo(levels.TZ))))
        visible = conn.execute('SELECT leaderboard FROM account WHERE id=?', (uid,)).fetchone()[0]
        state = {'jetons': jetons(conn, uid), 'tours': tours_left(conn, uid), 'complet': day_full(conn, uid)}
    return render_template('casino.html', games=GAMES, game=game, machine=SLOTS.get(game), plinko=PLINKO, bets=BETS,
                           tours_exo=TOURS_PER_EXO, min_secs=MIN_EXO_SECS, max_exos=MAX_EXOS_DAY,
                           boards={k: levels.ranked_board(rows, uid) for k, rows in raw.items()},
                           periods=levels.PERIODS, period=period, visible=visible, **state)


@bp.route('/api/casino/play', methods=['POST'])
@levels.login_required
def play():
    body = request.get_json(silent=True)
    body = body if isinstance(body, dict) else {}
    game, bet, uid = body.get('game'), body.get('bet'), session['uid']
    if not isinstance(game, str) or game not in GAMES or type(bet) is not int or bet not in BETS:
        return jsonify(error='mise ou machine inconnue'), 400
    with levels.db() as conn:
        conn.execute('BEGIN IMMEDIATE')
        if not tours_left(conn, uid):
            return jsonify(error='Plus de tour : fais un exercice pour rejouer'), 409
        if jetons(conn, uid) < bet:
            return jsonify(error='Pas assez de jetons pour cette mise'), 409
        result, win = draw(game, bet)
        conn.execute('INSERT INTO casino_log (account_id, game, bet, win) VALUES (?, ?, ?, ?)', (uid, game, bet, win))
        return jsonify(**result, bet=bet, win=win, jetons=jetons(conn, uid), tours=tours_left(conn, uid),
                       complet=day_full(conn, uid))
