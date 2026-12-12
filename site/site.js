/* Filtering is progressive enhancement: the complete library is in the HTML. */
(function (root) {
  "use strict";
  function matches(card, filters) {
    const words = (filters.q || "").trim().toLowerCase().split(/\s+/).filter(Boolean);
    return words.every(word => card.search.includes(word)) &&
      ["provider", "kind", "cost"].every(key => !filters[key] || filters[key] === card[key]);
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { matches };
  if (!root.document) return;
  const doc = root.document;
  const theme = doc.querySelector(".theme-toggle");
  const preferred = root.matchMedia("(prefers-color-scheme: dark)");
  let saved = null;
  try { saved = root.localStorage.getItem("certzdesk-theme"); } catch (_) { /* Optional. */ }
  function applyTheme(dark) {
    doc.documentElement.dataset.theme = dark ? "dark" : "light";
    theme.setAttribute("aria-pressed", String(dark));
    theme.setAttribute("aria-label", dark ? "Switch to light theme" : "Switch to dark theme");
  }
  if (theme) {
    applyTheme(saved === "dark" || (saved !== "light" && preferred.matches));
    theme.hidden = false;
    theme.addEventListener("click", function () {
      saved = doc.documentElement.dataset.theme === "dark" ? "light" : "dark";
      applyTheme(saved === "dark");
      try { root.localStorage.setItem("certzdesk-theme", saved); } catch (_) { /* Optional. */ }
    });
    preferred.addEventListener("change", event => {
      if (saved !== "light" && saved !== "dark") applyTheme(event.matches);
    });
  }
  const form = doc.querySelector(".filters");
  if (!form) return;
  const cards = Array.from(doc.querySelectorAll("[data-card]"));
  const status = doc.querySelector(".results");
  const empty = doc.querySelector(".empty");
  const parameters = new URLSearchParams(root.location.search);
  ["q", "provider", "kind", "cost"].forEach(key => {
    const control = form.elements.namedItem(key);
    if (parameters.has(key)) control.value = parameters.get(key);
  });
  function update() {
    const filters = Object.fromEntries(new FormData(form));
    let visible = 0;
    cards.forEach(card => {
      const show = matches(card.dataset, filters);
      card.hidden = !show;
      if (show) visible += 1;
    });
    status.textContent = `${visible} of ${cards.length} credentials shown`;
    empty.hidden = visible !== 0;
    const url = new URL(root.location.href);
    ["q", "provider", "kind", "cost"].forEach(key => {
      if (filters[key]) url.searchParams.set(key, filters[key]);
      else url.searchParams.delete(key);
    });
    try { root.history.replaceState(null, "", url); } catch (_) { /* file:// still filters. */ }
  }
  form.hidden = false;
  form.addEventListener("input", update);
  form.addEventListener("change", update);
  form.addEventListener("submit", event => { event.preventDefault(); update(); });
  form.addEventListener("reset", () => root.setTimeout(update, 0));
  update();
})(typeof window !== "undefined" ? window : globalThis);
