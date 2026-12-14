import { Renderer } from './engine/gfx.js';
import { createAudio } from './engine/audio.js';
import { createSlots, SIZE as SLOTS_SIZE } from './scenes/slots.js';
import { createPlinko, SIZE as PLINKO_SIZE } from './scenes/plinko.js';

const $ = (id) => document.getElementById(id);
const root = $('casino'), canvas = $('cs-screen'), go = $('cs-go'), out = $('cs-result'), sound = $('cs-son');
const bets = [...document.querySelectorAll('input[name="mise"]')];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const game = root.dataset.game;
const state = { jetons: +root.dataset.jetons, tours: +root.dataset.tours, complet: root.dataset.complet === '1', ferme: root.dataset.ferme === '1', gardes: +root.dataset.gardes };
let busy = false;

const real = createAudio();
const audio = Object.fromEntries(['spin', 'reelStop', 'coin', 'bet', 'win'].map((k) => [k, (...a) => { if (sound.checked) real[k](...a); }]));
sound.checked = localStorage.getItem('casino-son') === '1';
sound.onchange = () => localStorage.setItem('casino-son', sound.checked ? '1' : '0');

async function loadCat() {
  const img = new Image();
  img.src = '/static/cat-32.png';
  try { await img.decode(); return img; } catch { return null; }
}

const size = game === 'plinko' ? PLINKO_SIZE : SLOTS_SIZE;
canvas.width = size.w;
canvas.height = size.h;
const ctx = canvas.getContext('2d');
ctx.imageSmoothingEnabled = false;
const g = new Renderer(ctx, size.w, size.h);
const scene = game === 'plinko'
  ? createPlinko({ audio, mults: JSON.parse(root.dataset.plinko) })
  : createSlots({ audio, cat: game === 'chat' ? await loadCat() : null });

function refresh() {
  $('cs-jetons').textContent = state.jetons;
  $('cs-tours').textContent = state.tours;
  for (const b of bets) b.disabled = busy || +b.value > state.jetons;
  const chosen = bets.find((b) => b.checked);
  if (!busy && chosen.disabled) (bets.filter((b) => !b.disabled).pop() || bets[0]).checked = true;
  const stop = !busy && (state.ferme || !state.tours || bets.every((b) => b.disabled));
  go.hidden = stop;
  go.disabled = busy;
  $('cs-exo').hidden = !stop || state.ferme || (state.complet && !state.tours);
  if (!stop) return;
  const why = state.ferme ? root.dataset.heures
    : state.gardes ? `${state.gardes} tours gardés : un exercice les débloque.`
      : state.complet && !state.tours ? 'Maximum du jour atteint, retour demain.' : '';
  out.textContent = [out.textContent, why].filter(Boolean).join(' ');
}

async function play() {
  if (busy || go.hidden) return;
  busy = true;
  const bet = +bets.find((b) => b.checked).value;
  out.textContent = '';
  refresh();
  let data;
  try {
    const res = await fetch('/api/casino/play', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ game, bet }),
    });
    data = await res.json();
    if (!res.ok) throw new Error(data.error);
  } catch (e) {
    out.textContent = data?.error || 'Erreur réseau, réessaie.';
    busy = false;
    refresh();
    return;
  }
  $('cs-jetons').textContent = state.jetons - bet;
  $('cs-tours').textContent = data.tours;
  const done = scene.play(data);
  if (calm) for (let i = 0; i < 400; i++) scene.update(1 / 60);
  await done;
  Object.assign(state, data);
  const net = data.win - bet;
  out.textContent = net > 0 ? `Gagné : ${net} jetons` : net ? `Perdu : ${-net} jetons` : 'Mise rendue';
  busy = false;
  refresh();
}

go.onclick = play;
refresh();

let last = performance.now();
requestAnimationFrame(function frame(now) {
  scene.update(Math.min(0.05, Math.max(0, now - last) / 1000));
  last = now;
  scene.render(g);
  requestAnimationFrame(frame);
});
