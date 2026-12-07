(() => {
  if (document.body.classList.contains('lv-exo')) return;
  const cat = () => [...document.querySelectorAll('.landing-cat-section, .bottom-cat-wrap')].find((e) => e.offsetParent);
  const post = (url, body) => fetch(url, { method: 'POST', credentials: 'same-origin',
    headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  fetch('/api/question', { credentials: 'same-origin' }).then((r) => r.ok ? r.json() : {}).then(({ question: q }) => {
    const wrap = cat();
    if (!q || !wrap) return;
    const bulb = document.createElement('button');
    bulb.type = 'button';
    bulb.className = 'amp-bulb';
    bulb.setAttribute('aria-expanded', 'false');
    bulb.setAttribute('aria-label', `Question de l'admin, ${q.points} points`);
    bulb.innerHTML = '<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z" fill="currentColor" stroke="var(--border-color)" stroke-width="1.6" stroke-linejoin="round"/></svg>';
    const box = document.createElement('form');
    box.className = 'amp-box';
    box.hidden = true;
    box.innerHTML = `<p class="amp-q"></p><label class="amp-label" for="amp-texte">Ta réponse, ${q.points} points en plus sur ton prochain exercice réussi</label>
      <textarea id="amp-texte" rows="3" maxlength="1000" required></textarea>
      <button type="submit" class="amp-send">Envoyer</button><p class="amp-note" role="status"></p>`;
    box.querySelector('.amp-q').textContent = q.texte;
    bulb.onclick = () => {
      box.hidden = !box.hidden;
      bulb.setAttribute('aria-expanded', String(!box.hidden));
      if (!box.hidden) box.querySelector('textarea').focus();
    };
    box.onsubmit = async (e) => {
      e.preventDefault();
      const r = await post('/api/question', { id: q.id, texte: box.querySelector('textarea').value });
      const d = await r.json().catch(() => ({}));
      if (!r.ok) { box.querySelector('.amp-note').textContent = d.error || 'Envoi impossible'; return; }
      box.innerHTML = '';
      const p = document.createElement('p');
      p.className = 'amp-q';
      p.textContent = `Merci. ${d.points} points t'attendent sur ton prochain exercice réussi.`;
      box.append(p);
      bulb.remove();
      setTimeout(() => box.remove(), 5000);
    };
    [bulb, box].forEach((e) => e.addEventListener('click', (ev) => ev.stopPropagation()));
    wrap.prepend(box, bulb);
  }).catch(() => {});
})();
