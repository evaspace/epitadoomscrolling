import { C } from '../engine/palette.js';
import { drawTextCenteredOutlined } from '../engine/font.js';
import { clamp, lerp, easeOutCubic, easeOutBack, pick, randRange } from '../engine/util.js';
import { drawSymbol } from './slots-art.js';

const SYMS = ['cherry', 'lemon', 'bell', 'bar', 'seven', 'diamond', 'wild'];
const LINES = [[0, 0, 0], [1, 1, 1], [2, 2, 2], [0, 1, 2], [2, 1, 0]];
const REELS = 3, ROWS = 3, CELL = 34, RW = 36, GAP = 3, STRIP = 24;
const START_X = 15, REEL_TOP = 16;
const TOTAL_W = REELS * RW + (REELS - 1) * GAP, WINDOW_H = ROWS * CELL;
const CAB = { x: START_X - 9, y: REEL_TOP - 9, w: TOTAL_W + 18, h: WINDOW_H + 18 };

export const SIZE = { w: 144, h: 134 };

export function createSlots({ audio, cat }) {
  const reels = Array.from({ length: REELS }, () => ({
    strip: Array.from({ length: STRIP }, () => pick(SYMS)), offset: 0, state: 'idle',
  }));
  let time = 0, result = null, shown = false, shownAt = 0, coins = [], finish = null;
  const at = (reel, i) => reel.strip[((i % STRIP) + STRIP) % STRIP];

  function symbol(g, id, x, y) {
    if (id === 'wild' && cat) g.ctx.drawImage(cat, x, y, 32, 32);
    else drawSymbol(g, id, x, y, 2);
  }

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
      reels.forEach((r, i) => Object.assign(r, { state: 'spin', vel: 16 + i * 1.5, stopAt: time + 0.55 + i * 0.32 }));
      return new Promise((resolve) => { finish = resolve; });
    },

    update(dt) {
      time += dt;
      reels.forEach((r, i) => {
        if (r.state === 'spin') {
          r.offset += r.vel * dt;
          if (time < r.stopAt) return;
          const to = Math.ceil(r.offset) + 8 + i * 2;
          result.reels[i].forEach((s, row) => { r.strip[(to + row) % STRIP] = s; });
          Object.assign(r, { state: 'stop', from: r.offset, to, t: 0, dur: 0.55 + i * 0.2 });
        } else if (r.state === 'stop') {
          r.t += dt;
          const k = clamp(r.t / r.dur, 0, 1);
          r.offset = lerp(r.from, r.to, easeOutCubic(k));
          if (k < 1) return;
          r.offset = r.to;
          r.state = 'idle';
          audio.reelStop();
          if (i === REELS - 1) show();
        }
      });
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
      const lit = reels.some((r) => r.state !== 'idle') ? Math.floor(time * 6) : 0;
      for (let x = CAB.x + 6, n = 0; x < CAB.x + CAB.w - 4; x += 9, n++) g.circle(x, CAB.y - 1, 1, (n + lit) & 1 ? C.gold : C.white);
      g.rect(START_X - 2, REEL_TOP - 2, TOTAL_W + 4, WINDOW_H + 4, C.void);
      reels.forEach((r, i) => {
        const x = START_X + i * (RW + GAP), base = Math.floor(r.offset), frac = r.offset - base;
        g.rect(x, REEL_TOP, RW, WINDOW_H, C.bg0);
        g.clip(x, REEL_TOP, RW, WINDOW_H);
        for (let row = 0; row <= ROWS; row++) symbol(g, at(r, base + row), x + 2, Math.round(REEL_TOP + (row - frac) * CELL) + 1);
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
