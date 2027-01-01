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
  let visibleTrack;
  function updateTrack() {
    if (!track || visibleTrack === track.value) return;
    visibleTrack = track.value;
    const included = cards.filter(card => !visibleTrack || card.dataset.track === visibleTrack);
    for (const key of ["category", "provider"]) {
      const select = form.elements.namedItem(key);
      const choices = new Set(included.map(card => card.dataset[key]));
      for (const option of select.options) option.hidden = Boolean(option.value) && !choices.has(option.value);
      if (!choices.has(select.value)) select.value = "";
    }
  }
  function update() {
    updateTrack();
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
  function revealCourse(hash) {
    const target = root.document.getElementById(hash.slice(1));
    if (target && target.matches("[data-fde-card]") && target.hidden) {
      form.reset();
      if (track) track.value = target.dataset.track;
      update();
    }
  }
  root.document.addEventListener("click", event => {
    const link = event.target.closest("a[href^='#']");
    if (link) revealCourse(link.getAttribute("href"));
  }, true);
  root.addEventListener("hashchange", () => revealCourse(root.location.hash));
  form.hidden = false;
  update();
  revealCourse(root.location.hash);
})(typeof window !== "undefined" ? window : globalThis);
