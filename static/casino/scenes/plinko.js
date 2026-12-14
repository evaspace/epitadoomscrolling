import { C } from '../engine/palette.js';
import { drawTextCentered, drawTextCenteredOutlined } from '../engine/font.js';

const ROWS = 8, PGAP = 22, RGAP = 11, CX = 102, TOP = 18;
const SLOT_Y = TOP + ROWS * RGAP, BIN_X0 = CX - 4.5 * PGAP, FLOOR = SLOT_Y + 11;
const GRAV = 620, REST = 0.5;

export const SIZE = { w: 204, h: 134 };

const binColor = (m) => (m >= 10 ? C.gold : m >= 3 ? C.orange : m >= 1.5 ? C.green : m >= 0.6 ? C.red : C.redDk);

export function createPlinko({ audio, mults }) {
  let time = 0, ball = null, flash = -1, shownAt = -9, result = null, finish = null;

  function land() {
    ball.landed = true;
    flash = result.dirs.filter((d) => d === 1).length;
    shownAt = time;
    if (mults[flash] >= 3) audio.win(mults[flash] >= 10);
    else if (mults[flash] >= 1) audio.coin();
    else audio.reelStop();
    finish();
  }

  return {
    play(res) {
      result = res;
      flash = -1;
      const prefix = [0];
      for (const d of res.dirs) prefix.push(prefix[prefix.length - 1] + d);
      ball = { x: CX, y: 8, vx: 0, vy: 0, seg: 0, prefix, trail: [], landed: false };
      audio.spin();
      return new Promise((resolve) => { finish = resolve; });
    },

    update(dt) {
      time += dt;
      if (!ball || ball.landed) return;
      const b = ball;
      b.vy += GRAV * dt;
      b.x += b.vx * dt;
      b.y += b.vy * dt;
      if (b.seg < ROWS) {
        const ry = TOP + b.seg * RGAP;
        if (b.y >= ry) {
          b.y = ry;
          b.vy = -Math.abs(b.vy) * REST;
          const tx = CX + 0.5 * b.prefix[b.seg + 1] * PGAP;
          const h = Math.max(2, (b.seg + 1 < ROWS ? ry + RGAP : FLOOR) - b.y);
          b.vx = (tx - b.x) / ((-b.vy + Math.sqrt(b.vy * b.vy + 2 * GRAV * h)) / GRAV);
          b.seg++;
          audio.bet();
        }
      } else if (b.y >= FLOOR) {
        b.x = CX + 0.5 * b.prefix[ROWS] * PGAP;
        b.y = FLOOR;
        land();
      }
      b.trail.push([b.x, b.y]);
      if (b.trail.length > 7) b.trail.shift();
    },

    render(g) {
      g.clear(C.void);
      for (let r = 0; r < ROWS; r++) for (let i = 0; i <= r; i++) g.circle(CX + (i - r / 2) * PGAP, TOP + r * RGAP, 1, C.silver);
      mults.forEach((m, i) => {
        const x = BIN_X0 + i * PGAP, on = i === flash;
        g.rect(x + 1, SLOT_Y, PGAP - 2, 22, on ? C.yellow : binColor(m));
        drawTextCentered(g, 'x', x + PGAP / 2, SLOT_Y + 3, on || m >= 1.5 ? C.void : C.white);
        drawTextCentered(g, String(m), x + PGAP / 2, SLOT_Y + 12, on || m >= 1.5 ? C.void : C.white);
      });
      if (ball) {
        ball.trail.forEach(([x, y]) => g.circle(x, y, 1, C.redDk));
        g.circle(ball.x, ball.y, 3, C.magenta);
        g.px(ball.x - 1, ball.y - 1, C.white);
      }
      if (time - shownAt < 2 && result.win > result.bet) drawTextCenteredOutlined(g, '+' + (result.win - result.bet), CX, 56, C.yellow, C.redDk, { scale: 3 });
    },
  };
}
