/* Progressive filtering; resources and sources remain readable without JavaScript. */
(function (root) {
  "use strict";
  function matches(resource, filters) {
    const words = String(filters.q || "").trim().toLowerCase().split(/\s+/).filter(Boolean);
    return words.every(word => String(resource.search || "").includes(word)) &&
      ["track", "category", "provider", "learning", "credential", "type", "access", "level"]
        .every(key => !filters[key] || filters[key] === resource[key]);
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { matches };
  if (!root.document) return;
  const form = root.document.getElementById("fde-filters");
  if (!form) return;
  const cards = Array.from(root.document.querySelectorAll("[data-fde-card]"));
  const result = root.document.getElementById("fde-results");
  const empty = root.document.getElementById("fde-empty");
  const track = form.elements.namedItem("track");
  const initialTrack = new URLSearchParams(root.location.search).get("track");
  if (track && Array.from(track.options).some(option => option.value === initialTrack)) track.value = initialTrack;
  function update() {
    const filters = Object.fromEntries(new root.FormData(form));
    let visible = 0;
    cards.forEach(card => {
      card.hidden = !matches(card.dataset, filters);
      if (!card.hidden) visible += 1;
    });
    result.textContent = `${visible} of ${cards.length} resources. Learning and credential costs are separate.`;
    empty.hidden = visible !== 0;
  }
  form.addEventListener("input", update);
  form.addEventListener("change", update);
  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("reset", () => root.setTimeout(update, 0));
  root.document.addEventListener("click", event => {
    const link = event.target.closest("a[href^='#']");
    const target = link && root.document.getElementById(link.getAttribute("href").slice(1));
    if (target && target.matches("[data-fde-card]") && target.hidden) {
      form.reset();
      update();
    }
  }, true);
  form.hidden = false;
  update();
})(typeof window !== "undefined" ? window : globalThis);
