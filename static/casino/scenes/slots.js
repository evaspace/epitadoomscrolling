import { C } from '../engine/palette.js';
import { drawTextCenteredOutlined } from '../engine/font.js';
import { clamp, lerp, easeOutCubic, easeOutBack, pick, randRange } from '../engine/util.js';
import { Renderer } from '../engine/gfx.js';
import { smear } from '../engine/blur.js';
import { drawSymbol } from './slots-art.js';

const SYMS = ['cherry', 'lemon', 'bell', 'bar', 'seven', 'diamond', 'wild'];
const LINES = [[0, 0, 0], [1, 1, 1], [2, 2, 2], [0, 1, 2], [2, 1, 0]];
const REELS = 3, ROWS = 3, CELL = 34, RW = 36, GAP = 3, STRIP = 24;
const SPEED = 42, RAMP = 0.18, FIRST_STOP = 0.9, NEXT_STOP = 0.45, BRAKE = 0.8, BRAKE_CELLS = 8;
const START_X = 15, REEL_TOP = 16;
const TOTAL_W = REELS * RW + (REELS - 1) * GAP, WINDOW_H = ROWS * CELL;
const CAB = { x: START_X - 9, y: REEL_TOP - 9, w: TOTAL_W + 18, h: WINDOW_H + 18 };

export const SIZE = { w: 144, h: 134 };

export function createSlots({ audio, cat }) {
  const reels = Array.from({ length: REELS }, () => ({
    strip: Array.from({ length: STRIP }, () => pick(SYMS)), offset: 0, v: 0, state: 'idle',
  }));
  let time = 0, result = null, shown = false, shownAt = 0, coins = [], finish = null, tickAt = 0;
  const at = (reel, i) => reel.strip[((i % STRIP) + STRIP) % STRIP];

  const tiles = Object.fromEntries(SYMS.map((id) => {
    const canvas = document.createElement('canvas');
    canvas.width = RW;
    canvas.height = CELL;
    const ctx = canvas.getContext('2d'), t = new Renderer(ctx, RW, CELL);
    ctx.imageSmoothingEnabled = false;
    t.clear(C.bg0);
    if (id === 'wild' && cat) ctx.drawImage(cat, 2, 1, 32, 32);
    else drawSymbol(t, id, 2, 1, 2);
    return [id, canvas];
  }));
  const brake = (k) => 1 + 2 * (k - 1) ** 3 + (k - 1) ** 2;

  function show() {
    shown = true;
    shownAt = time;
    if (result.win > result.bet) {
      audio.win(result.win >= result.bet * 8);
      for (const k of result.lines) LINES[k].forEach((row, i) => {
        for (let n = 0; n < 6 && coins.length < 60; n++) coins.push({
          x: START_X + i * (RW + GAP) + RW / 2 + randRange(-6, 6), y: REEL_TOP + row * CELL + CELL / 2,
          vx: randRange(-55, 55), vy: randRange(-160, -60), life: randRange(0.8, 1.5),
        });
      });
    }
    finish();
  }

  return {
    play(res) {
      result = res;
      shown = false;
      coins = [];
      audio.spin();
      reels.forEach((r, i) => Object.assign(r, { state: 'spin', t: 0, stopAt: time + FIRST_STOP + i * NEXT_STOP }));
      return new Promise((resolve) => { finish = resolve; });
    },

    update(dt) {
      time += dt;
      reels.forEach((r, i) => {
        const before = r.offset;
        if (r.state === 'spin') {
          r.t += dt;
          r.v = SPEED * clamp(r.t / RAMP, 0.15, 1);
          r.offset += r.v * dt;
          if (time < r.stopAt) return;
          const to = Math.ceil(r.offset) + BRAKE_CELLS;
          result.reels[i].forEach((s, row) => { r.strip[(((row - to) % STRIP) + STRIP) % STRIP] = s; });
          Object.assign(r, { state: 'stop', from: r.offset, to, t: 0 });
        } else if (r.state === 'stop') {
          r.t += dt;
          const k = clamp(r.t / BRAKE, 0, 1);
          r.offset = lerp(r.from, r.to, brake(k));
          r.v = dt ? (r.offset - before) / dt : 0;
          if (!r.locked && r.offset >= r.to) { r.locked = true; audio.reelStop(); }
          if (k < 1) return;
          r.offset = r.to;
          r.v = 0;
          r.locked = false;
          r.state = 'idle';
          if (i === REELS - 1) show();
        }
      });
      if (time > tickAt && reels.some((r) => r.state === 'spin')) {
        audio.bet();
        tickAt = time + 0.07;
      }
      for (const p of coins) {
        p.vy += 320 * dt;
        p.x += p.vx * dt;
        p.y += p.vy * dt;
        p.life -= dt;
      }
      coins = coins.filter((p) => p.life > 0);
    },

    render(g) {
      g.clear(C.void);
      g.rect(CAB.x, CAB.y, CAB.w, CAB.h, C.bg2);
      g.rectLine(CAB.x, CAB.y, CAB.w, CAB.h, C.gold, 2);
      const lit = reels.some((r) => r.state !== 'idle') ? Math.floor(time * 10) : 0;
      for (let x = CAB.x + 6, n = 0; x < CAB.x + CAB.w - 4; x += 9, n++) g.circle(x, CAB.y - 1, 1, (n + lit) & 1 ? C.gold : C.white);
      g.rect(START_X - 2, REEL_TOP - 2, TOTAL_W + 4, WINDOW_H + 4, C.void);
      reels.forEach((r, i) => {
        const x = START_X + i * (RW + GAP), base = Math.floor(r.offset), frac = r.offset - base;
        g.rect(x, REEL_TOP, RW, WINDOW_H, C.bg0);
        g.clip(x, REEL_TOP, RW, WINDOW_H);
        smear(g.ctx, Math.abs(r.v) > 4 ? r.v * CELL / 50 : 0, 2, (d) => {
          for (let row = -2; row <= ROWS; row++) g.ctx.drawImage(tiles[at(r, row - base)], x, Math.round(REEL_TOP + (row + frac) * CELL + d));
        });
        g.unclip();
      });
      if (!shown || result.win <= result.bet) return;
      for (const k of result.lines) {
        const pts = LINES[k].map((row, i) => [START_X + i * (RW + GAP) + RW / 2, REEL_TOP + row * CELL + CELL / 2]);
        for (let i = 0; i < 2; i++) for (const d of [0, 1]) g.line(pts[i][0], pts[i][1] + d, pts[i + 1][0], pts[i + 1][1] + d, C.red);
      }
      for (const p of coins) {
        g.circle(p.x, p.y, 2, C.gold);
        g.px(p.x - 1, p.y - 1, C.yellow);
      }
      const t = time - shownAt;
      if (t < 2) drawTextCenteredOutlined(g, '+' + Math.floor(lerp(0, result.win - result.bet, easeOutCubic(clamp(t / 0.7, 0, 1)))),
        SIZE.w / 2, 60, C.yellow, C.redDk, { scale: Math.max(1, Math.round(1 + easeOutBack(clamp(t / 0.4, 0, 1)))) });
    },
  };
}
