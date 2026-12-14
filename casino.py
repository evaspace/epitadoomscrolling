from collections import defaultdict
from datetime import datetime, timezone
from itertools import product
from math import comb
from secrets import SystemRandom
from zoneinfo import ZoneInfo

from flask import Blueprint, jsonify, render_template, request, session

import levels

bp = Blueprint('casino', __name__)
rng = SystemRandom()

BETS = (10, 50, 100, 500)
MAX_TABLE = 2000
START = '2026-12-14'
GAUGE = 5
LOT = 15
MAX_LOTS_DAY = 4
MAX_KEPT = 30
LEVEL_STEPS = (5, 9)
MIN_EXO_SECS = 20
CLOSE_HOUR, OPEN_HOUR = 23, 6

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
ROUGES = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
PARIS = {
    'rouge': ('Rouge', 2, ROUGES), 'noir': ('Noir', 2, set(range(1, 37)) - ROUGES),
    'pair': ('Pair', 2, set(range(2, 37, 2))), 'impair': ('Impair', 2, set(range(1, 37, 2))),
    'bas': ('1 à 18', 2, set(range(1, 19))), 'haut': ('19 à 36', 2, set(range(19, 37))),
    'd1': ('1 à 12', 3, set(range(1, 13))), 'd2': ('13 à 24', 3, set(range(13, 25))), 'd3': ('25 à 36', 3, set(range(25, 37))),
    'c1': ('Colonne du 1', 3, set(range(1, 37, 3))), 'c2': ('Colonne du 2', 3, set(range(2, 37, 3))),
    'c3': ('Colonne du 3', 3, set(range(3, 37, 3))),
}
NUMEROS = {f'n{n}': (str(n), 36, {n}) for n in range(37)}
TAPIS = {**PARIS, **NUMEROS}
GAMES = {**{k: {'titre': m['titre'], 'aide': m['aide']} for k, m in SLOTS.items()},
         'plinko': {'titre': 'Plinko', 'aide': 'La bille choisit, gros gains sur les bords'},
         'roulette': {'titre': 'Roulette', 'aide': 'Pose tes jetons sur le tapis, puis lance la bille'}}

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


def roulette_rtp(pari):
    _, mult, numbers = TAPIS[pari]
    return mult * len(numbers) / 37


def table_total(paris):
    if not isinstance(paris, dict) or not paris or not all(k in TAPIS for k in paris):
        return None
    if any(type(v) is not int or v < BETS[0] or v % BETS[0] for v in paris.values()):
        return None
    total = sum(paris.values())
    return total if total <= MAX_TABLE else None


def draw(game, bet, paris=None):
    if game == 'roulette':
        n = rng.randrange(37)
        won = [k for k in paris if n in TAPIS[k][2]]
        color = 'vert' if not n else 'rouge' if n in ROUGES else 'noir'
        return {'numero': n, 'couleur': color, 'gagnants': won}, sum(paris[k] * TAPIS[k][1] for k in won)
    if game == 'plinko':
        dirs = [rng.choice((-1, 1)) for _ in range(PLINKO_ROWS)]
        return {'dirs': dirs}, round(bet * PLINKO[dirs.count(1)])
    machine = SLOTS[game]
    reels = [rng.choices(list(WEIGHTS), list(WEIGHTS.values()), k=3) for _ in range(3)]
    mults = [line_mult(machine, [reels[i][row] for i, row in enumerate(line)]) for line in LINES]
    return {'reels': reels, 'lines': [i for i, m in enumerate(mults) if m]}, sum(mults) * bet // len(LINES)


def now():
    return datetime.now(ZoneInfo(levels.TZ))


def is_closed():
    return now().hour >= CLOSE_HOUR or now().hour < OPEN_HOUR


def cells(level, secs):
    if not secs or secs < MIN_EXO_SECS:
        return 0
    by_level = 1 + sum(level >= n for n in LEVEL_STEPS)
    return min(by_level, 1 + secs // 60)


def local_day(at):
    return datetime.fromisoformat(at).replace(tzinfo=timezone.utc).astimezone(ZoneInfo(levels.TZ)).date()


def tours_state(conn, uid):
    since = levels.period_start('jour', datetime.fromisoformat(START).replace(tzinfo=ZoneInfo(levels.TZ)))
    days = defaultdict(lambda: [0, 0])
    for level, secs, at in conn.execute('SELECT level, secs, at FROM exo_log WHERE account_id=? AND at >= ?', (uid, since)):
        days[local_day(at)][0] += cells(level, secs)
    for (at,) in conn.execute('SELECT at FROM casino_log WHERE account_id=? AND at >= ?', (uid, since)):
        days[local_day(at)][1] += 1
    today = now().date()
    days[today]
    stock = gauge = lots = 0
    for day in sorted(days):
        gained, played = days[day]
        stock = min(stock, MAX_KEPT)
        lots = min((gauge + gained) // GAUGE, MAX_LOTS_DAY)
        gauge = (gauge + gained) % GAUGE
        stock = max(0, stock + lots * LOT - played)
    return {'tours': stock if days[today][0] else 0, 'gardes': 0 if days[today][0] else min(stock, MAX_KEPT),
            'jauge': gauge, 'jauge_max': GAUGE, 'complet': lots >= MAX_LOTS_DAY, 'ferme': is_closed()}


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
        raw = boards(conn, levels.period_start(period, now()))
        visible = conn.execute('SELECT leaderboard FROM account WHERE id=?', (uid,)).fetchone()[0]
        state = {'jetons': jetons(conn, uid), **tours_state(conn, uid)}
    return render_template('casino.html', games=GAMES, game=game, machine=SLOTS.get(game), plinko=PLINKO, tapis=TAPIS, rouges=ROUGES, max_table=MAX_TABLE, bets=BETS,
                           lot=LOT, min_secs=MIN_EXO_SECS, max_tours=LOT * MAX_LOTS_DAY, max_gardes=MAX_KEPT,
                           steps=LEVEL_STEPS, fermeture=CLOSE_HOUR, ouverture=OPEN_HOUR,
                           boards={k: levels.ranked_board(rows, uid) for k, rows in raw.items()},
                           periods=levels.PERIODS, period=period, visible=visible, **state)


@bp.route('/api/casino/play', methods=['POST'])
@levels.login_required
def play():
    body = request.get_json(silent=True)
    body = body if isinstance(body, dict) else {}
    game, bet, uid = body.get('game'), body.get('bet'), session['uid']
    paris = body.get('paris') if game == 'roulette' else None
    if game == 'roulette':
        bet = table_total(paris)
        if bet is None:
            return jsonify(error=f'Pose entre {BETS[0]} et {MAX_TABLE} jetons sur le tapis'), 400
    elif not isinstance(game, str) or game not in GAMES or type(bet) is not int or bet not in BETS:
        return jsonify(error='mise ou machine inconnue'), 400
    if is_closed():
        return jsonify(error=f'Casino fermé de {CLOSE_HOUR} h à {OPEN_HOUR} h'), 409
    with levels.db() as conn:
        conn.execute('BEGIN IMMEDIATE')
        if not tours_state(conn, uid)['tours']:
            return jsonify(error='Plus de tour : fais un exercice pour rejouer'), 409
        if jetons(conn, uid) < bet:
            return jsonify(error='Pas assez de jetons pour cette mise'), 409
        result, win = draw(game, bet, paris)
        conn.execute('INSERT INTO casino_log (account_id, game, bet, win) VALUES (?, ?, ?, ?)', (uid, game, bet, win))
        return jsonify(**result, bet=bet, win=win, jetons=jetons(conn, uid), **tours_state(conn, uid))
