/* Latent Space portfolio runtime
 * - Neural network background (Canvas 2D)
 * - Text scramble effect on hero subtitle
 * - Magnetic interaction on .magnet
 * - Lenis smooth scroll + GSAP ScrollTrigger reveals
 * - Experience row expand/collapse
 */
(function () {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* === Neural background === */
  if (!reduce) {
    const canvas = document.getElementById('neural-bg');
    if (canvas) {
      const ctx = canvas.getContext('2d');
      let w = 0, h = 0, dpr = window.devicePixelRatio || 1;
      const nodes = [];
      const mouse = { x: -1000, y: -1000 };
      const NODE_COUNT = Math.min(70, Math.floor(window.innerWidth / 24));
      const LINK_DIST = 140;

      function resize() {
        w = canvas.clientWidth = window.innerWidth;
        h = canvas.clientHeight = window.innerHeight;
        canvas.width = w * dpr;
        canvas.height = h * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }

      function initNodes() {
        nodes.length = 0;
        for (let i = 0; i < NODE_COUNT; i++) {
          nodes.push({
            x: Math.random() * w,
            y: Math.random() * h,
            vx: (Math.random() - 0.5) * 0.25,
            vy: (Math.random() - 0.5) * 0.25,
            r: Math.random() * 1.4 + 0.6,
          });
        }
      }

      function step() {
        ctx.clearRect(0, 0, w, h);

        // update + draw nodes
        for (const n of nodes) {
          n.x += n.vx;
          n.y += n.vy;
          if (n.x < 0 || n.x > w) n.vx *= -1;
          if (n.y < 0 || n.y > h) n.vy *= -1;

          // attract toward mouse a little
          const dx = mouse.x - n.x;
          const dy = mouse.y - n.y;
          const dist = Math.hypot(dx, dy);
          if (dist < 200) {
            const pull = (200 - dist) / 200 * 0.04;
            n.x += dx / dist * pull;
            n.y += dy / dist * pull;
          }

          ctx.beginPath();
          ctx.fillStyle = 'rgba(34, 211, 238, 0.55)';
          ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
          ctx.fill();
        }

        // links
        for (let i = 0; i < nodes.length; i++) {
          for (let j = i + 1; j < nodes.length; j++) {
            const a = nodes[i], b = nodes[j];
            const dx = a.x - b.x, dy = a.y - b.y;
            const d = Math.hypot(dx, dy);
            if (d < LINK_DIST) {
              const alpha = (1 - d / LINK_DIST) * 0.4;
              ctx.strokeStyle = `rgba(34, 211, 238, ${alpha})`;
              ctx.lineWidth = 0.5;
              ctx.beginPath();
              ctx.moveTo(a.x, a.y);
              ctx.lineTo(b.x, b.y);
              ctx.stroke();
            }
          }
          // mouse-link
          const a = nodes[i];
          const dx = a.x - mouse.x, dy = a.y - mouse.y;
          const d = Math.hypot(dx, dy);
          if (d < 200) {
            const alpha = (1 - d / 200) * 0.6;
            ctx.strokeStyle = `rgba(255, 77, 46, ${alpha})`;
            ctx.lineWidth = 0.6;
            ctx.beginPath();
            ctx.moveTo(a.x, a.y);
            ctx.lineTo(mouse.x, mouse.y);
            ctx.stroke();
          }
        }

        requestAnimationFrame(step);
      }

      window.addEventListener('resize', () => { resize(); initNodes(); });
      window.addEventListener('mousemove', (e) => { mouse.x = e.clientX; mouse.y = e.clientY; });
      window.addEventListener('mouseout', () => { mouse.x = -1000; mouse.y = -1000; });

      resize();
      initNodes();
      step();
    }
  }

  /* === Text scramble === */
  class Scrambler {
    constructor(el) {
      this.el = el;
      this.chars = '!<>-_\\/[]{}—=+*^?#________';
      this.queue = [];
      this.frame = 0;
      this.frameRequest = null;
      this.resolve = null;
    }
    setText(newText) {
      const oldText = this.el.innerText;
      const length = Math.max(oldText.length, newText.length);
      const promise = new Promise((res) => (this.resolve = res));
      this.queue = [];
      for (let i = 0; i < length; i++) {
        const from = oldText[i] || '';
        const to = newText[i] || '';
        const start = Math.floor(Math.random() * 40);
        const end = start + Math.floor(Math.random() * 40);
        this.queue.push({ from, to, start, end });
      }
      cancelAnimationFrame(this.frameRequest);
      this.frame = 0;
      this.update();
      return promise;
    }
    update() {
      let output = '';
      let complete = 0;
      for (let i = 0, n = this.queue.length; i < n; i++) {
        let { from, to, start, end, char } = this.queue[i];
        if (this.frame >= end) {
          complete++;
          output += to;
        } else if (this.frame >= start) {
          if (!char || Math.random() < 0.28) {
            char = this.chars[Math.floor(Math.random() * this.chars.length)];
            this.queue[i].char = char;
          }
          output += `<span class="dud" style="color:var(--accent-warm)">${char}</span>`;
        } else {
          output += from;
        }
      }
      this.el.innerHTML = output;
      if (complete === this.queue.length) {
        this.resolve && this.resolve();
      } else {
        this.frameRequest = requestAnimationFrame(() => this.update());
        this.frame++;
      }
    }
  }

  const scrambleEl = document.querySelector('[data-scramble]');
  if (scrambleEl && !reduce) {
    const phrases = JSON.parse(scrambleEl.getAttribute('data-scramble'));
    const s = new Scrambler(scrambleEl);
    let i = 0;
    const tick = () => {
      s.setText(phrases[i]).then(() => {
        setTimeout(() => {
          i = (i + 1) % phrases.length;
          tick();
        }, 2800);
      });
    };
    setTimeout(tick, 600);
  } else if (scrambleEl) {
    // reduced motion: just set first phrase static
    const phrases = JSON.parse(scrambleEl.getAttribute('data-scramble'));
    scrambleEl.textContent = phrases[0];
  }

  /* === Magnetic buttons === */
  if (!reduce) {
    document.querySelectorAll('.magnet').forEach((el) => {
      el.addEventListener('mousemove', (e) => {
        const rect = el.getBoundingClientRect();
        const x = e.clientX - rect.left - rect.width / 2;
        const y = e.clientY - rect.top - rect.height / 2;
        el.style.transform = `translate(${x * 0.18}px, ${y * 0.25}px)`;
      });
      el.addEventListener('mouseleave', () => {
        el.style.transform = '';
      });
    });
  }

  /* === Experience expand/collapse === */
  document.querySelectorAll('.timeline-row').forEach((row) => {
    const btn = row.querySelector('.expand-toggle');
    if (!btn) return;
    btn.addEventListener('click', () => {
      const expanded = row.getAttribute('data-expanded') === 'true';
      row.setAttribute('data-expanded', expanded ? 'false' : 'true');
      btn.textContent = expanded ? '+ Expand' : '− Collapse';
    });
  });

  /* === Smooth scroll (Lenis) + reveal (vanilla IntersectionObserver) === */
  if (window.Lenis && !reduce) {
    const lenis = new window.Lenis({
      lerp: 0.08,
      smoothWheel: true,
    });
    function raf(time) {
      lenis.raf(time);
      requestAnimationFrame(raf);
    }
    requestAnimationFrame(raf);

    // Connect to GSAP ScrollTrigger if available
    if (window.gsap && window.ScrollTrigger) {
      lenis.on('scroll', window.ScrollTrigger.update);
      window.gsap.ticker.add((time) => { lenis.raf(time * 1000); });
      window.gsap.ticker.lagSmoothing(0);
    }
  }

  // Stagger index for groups
  document.querySelectorAll('.stagger').forEach((g) => {
    Array.from(g.children).forEach((child, i) => child.style.setProperty('--i', i));
  });

  // IntersectionObserver reveal (vanilla, always-on fallback)
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add('is-visible');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.reveal, .stagger').forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll('.reveal, .stagger').forEach((el) => el.classList.add('is-visible'));
  }
})();
