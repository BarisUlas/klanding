// The two animations start when they come into view, and rest when nobody sees them.
document.querySelectorAll('.phone-top, .race').forEach(box => {
  if (!box.getAnimations || !('IntersectionObserver' in window)) return;
  const all = () => box.getAnimations({ subtree: true });
  let seen = false;
  new IntersectionObserver(([entry]) => {
    const now = entry.intersectionRatio >= .5;
    if (now === seen && entry.isIntersecting) return;
    seen = now;
    all().forEach(a => { if (now) { a.currentTime = 0; a.play(); } else a.pause(); });
  }, { threshold: [0, .5] }).observe(box);
});
