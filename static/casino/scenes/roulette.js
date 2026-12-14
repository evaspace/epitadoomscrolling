import { C } from '../engine/palette.js';
import { drawTextCentered, drawTextCenteredOutlined } from '../engine/font.js';
import { clamp, lerp, easeOutCubic } from '../engine/util.js';
import { Renderer } from '../engine/gfx.js';
import { smear } from '../engine/blur.js';

const RED = new Set([1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]);
const EURO = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26];
const TAU = Math.PI * 2, SLICE = TAU / EURO.length, TOP = -Math.PI / 2;
const CX = 240, CY = 236, R = 220, RIM = 196, HUB = 96, TRACK = 208, POCKET = 126;
const DUR = 5.2, LAND = 3.8, WHEEL_TURNS = 7, BALL_TURNS = 11;

export const SIZE = { w: 480, h: 472 };

const colorOf = (n) => (n === 0 ? '#0a7d46' : RED.has(n) ? C.red : C.void);
const easeOutQuart = (t) => 1 - (1 - t) ** 4;

function disc(ctx, r, color) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.arc(0, 0, r, 0, TAU);
  ctx.fill();
}

function paintWheel() {
  const canvas = document.createElement('canvas');
  canvas.width = canvas.height = RIM * 2;
  const ctx = canvas.getContext('2d'), g = new Renderer(ctx, canvas.width, canvas.height);
  ctx.translate(RIM, RIM);
  EURO.forEach((n, i) => {
    ctx.fillStyle = colorOf(n);
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.arc(0, 0, RIM, i * SLICE, (i + 1) * SLICE);
    ctx.fill();
    ctx.save();
    ctx.rotate((i + 0.5) * SLICE - TOP);
    drawTextCentered(g, String(n), 0, -RIM + 10, C.white, { scale: 2 });
    ctx.restore();
  });
  ctx.strokeStyle = C.gold;
  ctx.lineWidth = 2;
  for (let i = 0; i < EURO.length; i++) {
    ctx.beginPath();
    ctx.moveTo(Math.cos(i * SLICE) * HUB, Math.sin(i * SLICE) * HUB);
    ctx.lineTo(Math.cos(i * SLICE) * RIM, Math.sin(i * SLICE) * RIM);
    ctx.stroke();
  }
  ctx.beginPath();
  ctx.arc(0, 0, RIM - 34, 0, TAU);
  ctx.stroke();
  disc(ctx, HUB, C.goldDk);
  ctx.fillStyle = C.gold;
  for (let i = 0; i < 4; i++) {
    ctx.rotate(TAU / 4);
    ctx.fillRect(-5, 46, 10, HUB - 54);
  }
  return canvas;
}

export function createRoulette({ audio }) {
  const wheel = paintWheel();
  let t = DUR, time = 0, from = 0, to = 0, rot = 0, spin = 0, ball = null, result = null, finish = null, shownAt = -9, tickAt = 0, landed = true;
  const rotAt = (s) => lerp(from, to, easeOutQuart(clamp(s / DUR, 0, 1)));

  return {
    play(res) {
      result = res;
      const pocket = (EURO.indexOf(res.numero) + 0.5) * SLICE;
      from = rot % TAU;
      to = TOP - pocket + WHEEL_TURNS * TAU;
      while (to - from < (WHEEL_TURNS - 1) * TAU) to += TAU;
      const meet = rotAt(LAND) + pocket;
      ball = { pocket, meet, a: 0, r: TRACK, v: 0 };
      t = 0;
      landed = false;
      audio.spin();
      return new Promise((resolve) => { finish = resolve; });
    },

    update(dt) {
      time += dt;
      if (t >= DUR || !dt) { spin = 0; return; }
      t = Math.min(DUR, t + dt);
      const before = rot, ballBefore = ball.a;
      rot = rotAt(t);
      spin = (rot - before) / dt;
      if (t < LAND) {
        const k = t / LAND;
        ball.a = ball.meet + BALL_TURNS * TAU * (1 - k) ** 2;
        const fall = clamp((k - 0.72) / 0.28, 0, 1);
        ball.r = lerp(TRACK, POCKET, easeOutCubic(fall)) + Math.abs(Math.sin(fall * Math.PI * 3)) * 22 * (1 - fall);
      } else {
        ball.a = rot + ball.pocket;
        ball.r = POCKET;
        if (!landed) { landed = true; audio.reelStop(); }
      }
      ball.v = (ball.a - ballBefore) / dt;
      if (time > tickAt) {
        audio.bet();
        tickAt = time + clamp(1.6 / Math.abs(spin || 1), 0.05, 0.4);
      }
      if (t === DUR) {
        spin = ball.v = 0;
        shownAt = time;
        if (result.win > result.bet) audio.win(result.win >= result.bet * 8);
        finish();
      }
    },

    render(g) {
      const ctx = g.ctx;
      g.clear(C.void);
      ctx.save();
      ctx.translate(CX, CY);
      disc(ctx, R, C.gold);
      disc(ctx, R - 5, '#5a2a14');
      smear(ctx, spin / 45, 0.02, (d) => {
        ctx.save();
        ctx.rotate(rot + d);
        ctx.drawImage(wheel, -RIM, -RIM);
        ctx.restore();
      });
      if (ball) {
        const trail = clamp(Math.abs(ball.v) / 30, 0, 0.9) * Math.sign(ball.v);
        for (let i = 8; i >= 0; i--) {
          if (i && !trail) continue;
          const a = ball.a - trail * (i / 8);
          ctx.globalAlpha = i ? 0.35 * (1 - i / 9) : 1;
          ctx.fillStyle = C.white;
          ctx.beginPath();
          ctx.arc(Math.cos(a) * ball.r, Math.sin(a) * ball.r, 9, 0, TAU);
          ctx.fill();
        }
        ctx.globalAlpha = 1;
      }
      ctx.restore();
      ctx.fillStyle = C.white;
      ctx.beginPath();
      ctx.moveTo(CX - 12, 2);
      ctx.lineTo(CX + 12, 2);
      ctx.lineTo(CX, 24);
      ctx.fill();
      if (!result || t < DUR) return;
      ctx.save();
      ctx.translate(CX, CY);
      disc(ctx, 62, colorOf(result.numero));
      ctx.restore();
      drawTextCentered(g, String(result.numero), CX, CY - 24, C.white, { scale: 7 });
      if (time - shownAt < 2 && result.win > result.bet) drawTextCenteredOutlined(g, '+' + (result.win - result.bet), CX, CY + 84, C.yellow, C.redDk, { scale: 6 });
    },
  };
}
