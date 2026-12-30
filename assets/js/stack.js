/* Turns the layer links into tabs: picking a layer opens the stack at that plate
   and shows its proof. Without this script the links jump to the panels, which
   then all show. */
(function () {
  const list = document.querySelector("[data-layers]");
  const stack = document.querySelector("[data-stack]");
  if (!list || !stack) return;

  const tabs = Array.from(list.querySelectorAll("[data-tab]"));
  const panels = Array.from(document.querySelectorAll("[data-panel]"));

  function open(id, follow) {
    const index = tabs.findIndex((tab) => tab.dataset.tab === id);
    if (index < 0) return;
    stack.dataset.open = index;
    stack.style.setProperty("--open", index);
    tabs.forEach((tab, i) => {
      tab.setAttribute("aria-selected", String(i === index));
      tab.tabIndex = i === index ? 0 : -1;
    });
    panels.forEach((panel) => panel.classList.toggle("is-open", panel.dataset.panel === id));
    if (follow) document.getElementById(id).scrollIntoView({ block: "nearest" });
  }

  list.setAttribute("role", "tablist");
  list.setAttribute("aria-orientation", "vertical");
  tabs.forEach((tab) => {
    tab.setAttribute("role", "tab");
    tab.setAttribute("aria-controls", tab.dataset.tab);
    tab.addEventListener("click", (event) => {
      event.preventDefault();
      open(tab.dataset.tab, true);
    });
  });
  panels.forEach((panel) => {
    panel.setAttribute("role", "tabpanel");
    panel.setAttribute("aria-labelledby", "tab-" + panel.dataset.panel);
    panel.tabIndex = 0;
  });

  list.addEventListener("keydown", (event) => {
    const step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[event.key];
    const from = tabs.indexOf(document.activeElement);
    let to;
    if (step) to = (from + step + tabs.length) % tabs.length;
    else if (event.key === "Home") to = 0;
    else if (event.key === "End") to = tabs.length - 1;
    else return;
    event.preventDefault();
    tabs[to].focus({ preventScroll: true });
    open(tabs[to].dataset.tab, true);
  });

  stack.addEventListener("click", (event) => {
    const plate = event.target.closest("[data-plate]");
    if (plate) open(plate.dataset.plate, true);
  });

  const asked = location.hash.slice(1);
  open(tabs.some((tab) => tab.dataset.tab === asked) ? asked : panels.find((p) => p.classList.contains("is-open")).dataset.panel);
})();
