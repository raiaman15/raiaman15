/* IntersectionObserver-driven reveal for .reveal / .stagger / .section-title */
(function () {
  if (!("IntersectionObserver" in window)) {
    // Fallback: just show everything
    document.querySelectorAll(".reveal, .stagger, .section-title").forEach((el) => {
      el.classList.add("is-visible");
    });
    return;
  }

  // Honor reduced-motion: still mark visible, but CSS strips the transition.
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15, rootMargin: "0px 0px -10% 0px" }
  );

  // Set --i index for stagger groups
  document.querySelectorAll(".stagger").forEach((group) => {
    Array.from(group.children).forEach((child, i) => {
      child.style.setProperty("--i", String(i));
    });
  });

  document.querySelectorAll(".reveal, .stagger, .section-title").forEach((el) => {
    observer.observe(el);
  });
})();
