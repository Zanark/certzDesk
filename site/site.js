/* The complete library and native disclosures remain usable without this file. */
(function (root) {
  "use strict";
  function normalise(value) {
    return String(value || "").toLowerCase().replace(/[^a-z0-9]/g, "");
  }
  function matches(card, filters, exactCode = false) {
    const source = String(card.search || "").toLowerCase();
    const compact = normalise(source);
    const words = String(filters.q || "").trim().toLowerCase().split(/\s+/).filter(Boolean);
    return (exactCode ? normalise(card.code) === normalise(filters.q) :
      words.every(word => source.includes(word) ||
      (normalise(word).length > 0 && compact.includes(normalise(word))))) &&
      ["provider", "kind", "cost", "status"].every(key => !filters[key] || filters[key] === card[key]);
  }
  function score(card, query) {
    const q = normalise(query);
    if (!q) return 0;
    if (normalise(card.code) === q) return 100;
    if (normalise(card.title) === q) return 80;
    return normalise(card.title).includes(q) ? 50 : 0;
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { matches, normalise, score };
  if (!root.document) return;
  const doc = root.document;
  const html = doc.documentElement;
  const warnings = new Map();
  function renderWarnings() {
    const status = doc.getElementById("preference-status");
    if (status) {
      status.textContent = Array.from(warnings.values()).join(" ");
      status.hidden = warnings.size === 0;
    }
  }
  function warn(key, text, error) {
    warnings.set(key, text);
    renderWarnings();
    if (error) root.console.warn(text, error);
  }
  function readPreference(key, allowed) {
    try {
      const value = root.localStorage.getItem(key);
      if (value !== null && !allowed.includes(value)) {
        warn(key, "A saved display preference is invalid; it has not been overwritten. Choose a setting to replace it.");
        return null;
      }
      return value;
    } catch (error) {
      warn(key, "Display preferences could not be read. Current-page controls still work; they may not survive navigation.", error);
      return null;
    }
  }
  function savePreference(key, value) {
    try {
      root.localStorage.setItem(key, value);
      warnings.delete(key);
      renderWarnings();
    } catch (error) {
      warn(key, "This display setting could not be saved. It applies only to the current page.", error);
    }
  }
  const theme = doc.querySelector(".theme-toggle");
  const preferred = root.matchMedia("(prefers-color-scheme: dark)");
  let saved = readPreference("certzdesk-theme", ["light", "dark"]);
  function applyTheme(dark) {
    html.dataset.theme = dark ? "dark" : "light";
    if (theme) {
      theme.setAttribute("aria-pressed", String(dark));
      theme.setAttribute("aria-label", dark ? "Switch to light theme" : "Switch to dark theme");
    }
  }
  applyTheme(saved === "dark" || (saved !== "light" && preferred.matches));
  if (theme) {
    theme.hidden = false;
    theme.addEventListener("click", function () {
      saved = html.dataset.theme === "dark" ? "light" : "dark";
      applyTheme(saved === "dark");
      savePreference("certzdesk-theme", saved);
    });
    preferred.addEventListener("change", event => {
      if (saved !== "light" && saved !== "dark") applyTheme(event.matches);
    });
  }
  const motion = doc.querySelector(".motion-toggle");
  const reduced = root.matchMedia("(prefers-reduced-motion: reduce)");
  let motionPaused = readPreference("certzdesk-motion", ["on", "paused"]) === "paused";
  function applyMotion() {
    const off = motionPaused || reduced.matches;
    html.classList.toggle("motion-on", !off);
    html.classList.toggle("motion-paused", off);
    html.classList.toggle("decorative-paused", doc.hidden);
    html.dataset.motion = off ? "off" : "on";
    if (motion) {
      motion.disabled = reduced.matches;
      motion.setAttribute("aria-pressed", String(off));
      const label = reduced.matches ? "Reduced motion follows your system setting" :
        off ? "Enable decorative motion" : "Pause decorative motion";
      motion.setAttribute("aria-label", label);
      motion.title = label;
      motion.firstElementChild.textContent = off ? "▷" : "Ⅱ";
    }
  }
  if (motion) {
    motion.hidden = false;
    motion.addEventListener("click", () => {
      motionPaused = !motionPaused;
      savePreference("certzdesk-motion", motionPaused ? "paused" : "on");
      applyMotion();
    });
  }
  reduced.addEventListener("change", applyMotion);
  doc.addEventListener("visibilitychange", applyMotion);
  applyMotion();

  function reveal(target) {
    let node = target.parentElement;
    while (node) {
      if (node.tagName === "DETAILS") node.open = true;
      node = node.parentElement;
    }
  }
  function hashTarget(hash) {
    if (!hash || hash === "#") return null;
    try { return doc.getElementById(decodeURIComponent(hash.slice(1))); }
    catch (error) {
      if (!(error instanceof URIError)) throw error;
      warn("anchor", "This section link has an invalid identifier.", error);
      return null;
    }
  }
  function revealHash() {
    const target = hashTarget(root.location.hash);
    if (target) {
      reveal(target);
      root.requestAnimationFrame(() => target.scrollIntoView({ block: "start" }));
    }
  }
  doc.addEventListener("click", event => {
    const link = event.target.closest("a[href]");
    if (!link || !link.getAttribute("href").startsWith("#")) return;
    const target = hashTarget(link.getAttribute("href"));
    if (target) {
      reveal(target);
      target.setAttribute("tabindex", "-1");
      target.focus({ preventScroll: true });
    }
  });
  root.addEventListener("hashchange", revealHash);
  revealHash();
  const lessonButtons = Array.from(doc.querySelectorAll("[data-expand-lessons]"));
  const lessons = Array.from(doc.querySelectorAll(".lesson"));
  function updateLessonButtons() {
    const allOpen = lessons.length > 0 && lessons.every(lesson => lesson.open);
    lessonButtons.forEach(button => {
      button.textContent = allOpen ? "Collapse all notes" : "Expand all notes";
      button.setAttribute("aria-expanded", String(allOpen));
    });
  }
  lessonButtons.forEach(button => {
    button.hidden = false;
    button.addEventListener("click", () => {
      const open = !lessons.every(lesson => lesson.open);
      lessons.forEach(lesson => { lesson.open = open; });
      updateLessonButtons();
    });
  });
  doc.addEventListener("toggle", event => {
    if (event.target.classList.contains("lesson")) updateLessonButtons();
  }, true);
  let printState = [];
  root.addEventListener("beforeprint", () => {
    printState = lessons.map(lesson => lesson.open);
    lessons.forEach(lesson => { lesson.open = true; });
  });
  root.addEventListener("afterprint", () => {
    lessons.forEach((lesson, index) => { lesson.open = printState[index]; });
  });
  if (root.IntersectionObserver) {
    const observer = new root.IntersectionObserver(changes => {
      changes.forEach(change => { change.target.dataset.inView = String(change.isIntersecting); });
    }, { threshold: .12 });
    doc.querySelectorAll(".flow-node").forEach(node => observer.observe(node));
  }
  doc.querySelectorAll("[data-trace-route]").forEach(button => {
    button.hidden = false;
    button.addEventListener("click", () => {
      const flow = button.closest(".roadmap-flow");
      flow.classList.remove("tracing");
      root.requestAnimationFrame(() => {
        flow.classList.add("tracing");
        const first = flow.querySelector(".flow-start, .flow-node");
        if (first) first.scrollIntoView({ behavior: reduced.matches || motionPaused ? "auto" : "smooth", block: "center" });
      });
    });
  });
  doc.querySelectorAll(".context-help").forEach(help => {
    doc.addEventListener("click", event => { if (!help.contains(event.target)) help.open = false; });
    help.addEventListener("keydown", event => {
      if (event.key === "Escape" && help.open) {
        help.open = false;
        help.querySelector("summary").focus();
        event.stopPropagation();
      }
    });
  });

  const form = doc.querySelector(".filters");
  if (!form) return;
  const cards = Array.from(doc.querySelectorAll("[data-card]"));
  const originalIndex = new Map(cards.map((card, index) => [card, index]));
  const grid = cards.length ? cards[0].parentElement : doc.querySelector(".card-grid");
  const status = doc.querySelector(".results");
  const empty = doc.querySelector(".empty");
  const more = doc.querySelector(".load-more");
  const keys = ["q", "provider", "kind", "cost", "status", "sort"];
  let limit = 12;
  let filtered = [];
  let lastFilters = null;
  let lastLimit = 0;
  function readURL() {
    const parameters = new URLSearchParams(root.location.search);
    keys.forEach(key => {
      const control = form.elements.namedItem(key);
      if (control) {
        const requested = parameters.get(key) || "";
        control.value = requested;
        if (requested && control.value !== requested) {
          warn("filter-" + key, "An unavailable filter was removed from this link. Choose a current option in Filters.");
        }
      }
    });
  }
  readURL();
  function update(resetLimit = true, replaceURL = true) {
    const filters = Object.fromEntries(new FormData(form));
    const signature = JSON.stringify(keys.map(key => filters[key] || ""));
    if (resetLimit && signature !== lastFilters) limit = 12;
    if (signature === lastFilters && limit === lastLimit) return;
    lastFilters = signature;
    lastLimit = limit;
    const exactCode = Boolean(normalise(filters.q)) &&
      cards.some(card => (card.dataset.exam || /\d/.test(card.dataset.code)) &&
        normalise(card.dataset.code) === normalise(filters.q));
    filtered = cards.filter(card => matches(card.dataset, filters, exactCode));
    filtered.sort((a, b) => {
      if (filters.sort === "name") return a.dataset.title.localeCompare(b.dataset.title);
      if (filters.sort === "provider") return a.dataset.provider.localeCompare(b.dataset.provider) ||
        a.dataset.title.localeCompare(b.dataset.title);
      return score(b.dataset, filters.q) - score(a.dataset, filters.q) ||
        originalIndex.get(a) - originalIndex.get(b);
    });
    cards.forEach(card => { card.hidden = true; });
    filtered.forEach((card, index) => {
      grid.appendChild(card);
      card.hidden = index >= limit;
    });
    const shown = Math.min(limit, filtered.length);
    status.textContent = `${filtered.length} of ${cards.length} credentials matched · showing ${shown}`;
    empty.hidden = filtered.length !== 0;
    if (more) {
      more.hidden = shown >= filtered.length;
      more.textContent = `Show ${Math.min(12, filtered.length - shown)} more credentials ↓`;
    }
    doc.querySelectorAll("[data-provider-shortcut]").forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.providerShortcut === (filters.provider || "")));
    });
    if (replaceURL) {
      const url = new URL(root.location.href);
      keys.forEach(key => {
        if (filters[key]) url.searchParams.set(key, filters[key]);
        else url.searchParams.delete(key);
      });
      try { root.history.replaceState(null, "", url); }
      catch (error) { warn("filter-url", "Filtering works, but this browser could not update the shareable URL.", error); }
    }
  }
  form.hidden = false;
  form.addEventListener("input", () => update());
  form.addEventListener("change", () => update());
  form.addEventListener("submit", event => { event.preventDefault(); update(); });
  form.addEventListener("reset", () => root.setTimeout(() => { limit = 12; update(false); }, 0));
  doc.querySelectorAll("[data-provider-shortcut]").forEach(button => {
    button.addEventListener("click", () => {
      form.elements.namedItem("provider").value = button.dataset.providerShortcut;
      update();
    });
  });
  if (more) more.addEventListener("click", () => {
    const previous = limit;
    limit += 12;
    update(false);
    const next = filtered[previous] && filtered[previous].querySelector("a");
    if (next) next.focus({ preventScroll: true });
  });
  root.addEventListener("popstate", () => { readURL(); update(true, false); });
  doc.addEventListener("keydown", event => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      form.elements.namedItem("q").focus();
    }
  });
  update();
})(typeof window !== "undefined" ? window : globalThis);
