// The same rule as site/facts.py: the bitrate goes down with the pixels, times 0.74, plus the sound.
document.querySelectorAll('[data-calc]').forEach(form => {
  const audio = +form.dataset.audio, slider = +form.dataset.slider, limits = JSON.parse(form.dataset.limits), out = form.querySelector('[data-out]');
  const size = mb => mb >= 1000 ? (mb / 1000).toFixed(mb >= 10000 ? 0 : 1) + ' GB' : mb < 10 ? mb.toFixed(1) + ' MB' : Math.round(mb) + ' MB';
  const clamp = (v, max) => Math.min(max, Math.max(0, Math.floor(+v) || 0));
  const update = () => {
    const [height, perMinute] = form.source.value.split(',').map(Number), minutes = clamp(form.min.value, 600) + clamp(form.sec.value, 59) / 60;
    form.querySelector('[data-now]').textContent = size(perMinute * minutes);
    const presets = [['High', 'same resolution', height], ['Full HD', '1080p, in Advanced', 1080], ['Medium', '720p', 720], ['Low', '480p', 480]].filter(p => p[0] !== 'Full HD' || height > 1080);
    out.innerHTML = presets.map(([name, note, target]) => {
      const each = (perMinute - audio) * (target / height) ** 2 * slider + audio, mb = each * minutes, fits = mb > 0 ? limits.filter(l => mb <= l[1]).map(l => l[0]) : [];
      return `<div class="calc-row"><div class="calc-name"><strong>${name}</strong><span>${note}</span></div><div class="calc-bar"><i style="width:${Math.max(2, each / perMinute * 100).toFixed(0)}%"></i></div>`
        + `<div class="calc-size"><strong>${size(mb)}</strong><span>${Math.round((1 - each / perMinute) * 100)}% smaller</span></div><div class="calc-fits">${fits.length ? 'Fits ' + fits.join(', ') : ''}</div></div>`;
    }).join('');
  };
  form.addEventListener('input', update);
  form.addEventListener('submit', e => e.preventDefault());
  update();
});
