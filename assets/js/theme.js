/* Theme toggle: respects prefers-color-scheme, user override persisted */
(function () {
  const KEY = "theme";
  const root = document.documentElement;

  function apply(theme) {
    if (theme === "light" || theme === "dark") {
      root.setAttribute("data-theme", theme);
    } else {
      root.removeAttribute("data-theme");
    }
  }

  // Initial: stored override → otherwise let prefers-color-scheme via CSS handle it
  const stored = localStorage.getItem(KEY);
  if (stored) apply(stored);

  // Toggle button(s)
  document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const current = root.getAttribute("data-theme")
        || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
      const next = current === "dark" ? "light" : "dark";
      apply(next);
      localStorage.setItem(KEY, next);
    });
  });
})();
