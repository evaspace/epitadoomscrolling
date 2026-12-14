export function smear(ctx, distance, step, draw) {
  const n = Math.max(1, Math.min(24, Math.ceil(Math.abs(distance) / step)));
  for (let k = 0; k < n; k++) {
    ctx.globalAlpha = 1 / (k + 1);
    draw(n > 1 ? distance * (k / (n - 1) - 0.5) : 0);
  }
  ctx.globalAlpha = 1;
}
