/* 3D Resume — cursor tracking → CSS custom properties for tilt & spotlight */
(function () {
  // Respect reduced motion: do nothing.
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const root = document.documentElement;
  let rafId = null;
  let mx = window.innerWidth / 2;
  let my = window.innerHeight / 2;

  function apply() {
    const xPct = (mx / window.innerWidth) * 100;
    const yPct = (my / window.innerHeight) * 100;
    root.style.setProperty('--cursor-x', xPct.toFixed(2) + '%');
    root.style.setProperty('--cursor-y', yPct.toFixed(2) + '%');

    // Normalized -1..1 for tilt
    const nx = (mx / window.innerWidth - 0.5) * 2;
    const ny = (my / window.innerHeight - 0.5) * 2;
    root.style.setProperty('--tilt-x', nx.toFixed(3));
    root.style.setProperty('--tilt-y', ny.toFixed(3));
    rafId = null;
  }

  function onMove(e) {
    mx = e.clientX;
    my = e.clientY;
    if (!rafId) rafId = requestAnimationFrame(apply);
  }

  window.addEventListener('mousemove', onMove, { passive: true });

  // Stagger animation delays for chips
  document.querySelectorAll('.skills-cloud').forEach(cloud => {
    Array.from(cloud.children).forEach((chip, i) => {
      chip.style.setProperty('--i', String(i));
    });
  });
})();
