/* Browser-local self-reports, never issuer verification. No network or accounts. */
(function (root) {
  "use strict";
  const KEY = "certzdesk.collection.v2", LEGACY_KEY = "certzdesk.collection.v1", MAX_BYTES = 100000, MAX_PINS = 2000;
  const LOCK = KEY + ".mutation";
  const validId = value => typeof value === "string" && value.length <= 240 &&
    /^[A-Za-z0-9][A-Za-z0-9._-]*$/.test(value);
  function validate(value) {
    if (!value || typeof value !== "object" || Array.isArray(value) ||
        Object.keys(value).sort().join(",") !== "earned,schema_version" ||
        value.schema_version !== 2 || !Array.isArray(value.earned) ||
        value.earned.length > MAX_PINS || !value.earned.every(validId) ||
        new Set(value.earned).size !== value.earned.length) {
      throw new Error("Unsupported or invalid collection JSON.");
    }
    return new Set(value.earned);
  }
  function parse(text) {
    if (typeof text !== "string" || text.length > MAX_BYTES) throw new Error("Collection file is too large.");
    return validate(JSON.parse(text));
  }
  function serialize(earned) {
    return JSON.stringify({schema_version: 2, earned: Array.from(earned).sort()}, null, 2);
  }
  if (typeof module !== "undefined" && module.exports) module.exports = {validate, parse, serialize, validId, KEY, LEGACY_KEY};
  if (!root || !root.document) return;
  const doc = root.document;
  let earned = new Set(), demo = false, storageBroken = false, trustedState = false, ready = false;
  let catalogueReady = false, knownIds = new Set();
  let savedRaw = null, baselineKnown = false;
  let tourActive = false;
  let saving = false, locksBroken = false;
  let lockWarning = "";
  let locksAvailable = false;
  try {
    locksAvailable = !!(root.navigator && root.navigator.locks &&
      typeof root.navigator.locks.request === "function" && root.AbortController);
  } catch (_) { /* A denied browser capability must leave a readable, read-only collection. */ }
  let lastComplete = new Set(), memoryWarning = "";
  const all = selector => Array.from(doc.querySelectorAll(selector));
  function warn(message) {
    memoryWarning = message;
    let node = doc.querySelector("[data-collection-warning]");
    if (!node) {
      node = doc.createElement("p");
      node.className = "collection-warning";
      node.setAttribute("data-collection-warning", "");
      node.setAttribute("role", "alert");
      (doc.querySelector("main") || doc.body).prepend(node);
    }
    node.hidden = false;
    node.textContent = message;
  }
  function status(message) {
    all("[data-collection-status]").forEach(node => { node.textContent = message; });
  }
  function warnLock(message) {
    lockWarning = message;
    warn(message);
  }
  function clearWarning() {
    all("[data-collection-warning]").forEach(node => { node.hidden = true; });
    memoryWarning = "";
  }
  function hydrateCatalogue() {
    const catalogue = root.CertzCollectionCatalogue;
    if (!Array.isArray(catalogue) || catalogue.length === 0 || catalogue.length > MAX_PINS ||
        !catalogue.every(validId) || new Set(catalogue).size !== catalogue.length) {
      warn("Achievement catalogue is missing or invalid. Recording, import and clearing are disabled; saved records have not been changed. Reload this page after its catalogue script is available.");
      return false;
    }
    knownIds = new Set(catalogue);
    catalogueReady = true;
    return true;
  }
  function parseKnown(text) {
    const result = parse(text);
    if (Array.from(result).some(id => !knownIds.has(id))) {
      throw new Error("Collection contains identifiers outside the reviewed catalogue.");
    }
    return result;
  }
  async function save(next, deltaId = null) {
    if (tourActive || demo) {
      warn("Tutorial is read-only. No achievement was changed or saved. Exit the tutorial before editing your real collection.");
      return false;
    }
    if (!catalogueReady) {
      warn("Achievement catalogue is unavailable. Nothing was saved.");
      return false;
    }
    if (!locksAvailable || locksBroken || saving) {
      warn("Cross-tab save protection is unavailable, blocked, or already busy. Nothing was saved. Recording, import and clearing require working Web Locks; safe export remains available.");
      render(false);
      return false;
    }
    const expectedRaw = savedRaw, expectedKnown = baselineKnown;
    const expectedMember = deltaId === null ? null : earned.has(deltaId);
    const desiredMember = deltaId === null ? null : next.has(deltaId);
    const controller = new root.AbortController();
    const timeout = root.setTimeout(() => controller.abort(), 5000);
    let stage = "lock", wrote = false, saved = false;
    saving = true;
    render(false);
    status("Saving on this browser…");
    try {
      saved = await root.navigator.locks.request(LOCK, {mode: "exclusive", signal: controller.signal}, lock => {
        if (!lock || lock.mode !== "exclusive") throw new Error("Exclusive cross-tab lock was not granted.");
        if (tourActive || demo) {
          warn("Tutorial is read-only. No achievement was changed or saved. Exit the tutorial before editing your real collection.");
          return false;
        }
        stage = "read";
        const current = root.localStorage.getItem(KEY);
        let updated;
        if (deltaId !== null) {
          if (!knownIds.has(deltaId) || !validId(deltaId)) throw new Error("Invalid achievement identifier.");
          if (current === null && root.localStorage.getItem(LEGACY_KEY) !== null) throw new Error("Ambiguous legacy records.");
          updated = current === null ? new Set() : parseKnown(current);
          if (updated.has(deltaId) !== expectedMember) {
            load();
            warn("This credential changed in another page. Latest records were reloaded; your change was NOT saved. Review the current checkbox before retrying.");
            return false;
          }
          if (desiredMember) updated.add(deltaId); else updated.delete(deltaId);
        } else {
          // The captured raw snapshot is the replacement's revision token.
          if (expectedKnown && current !== expectedRaw) {
            load();
            warn("Collection changed in another page. Your replacement was NOT saved. Review the latest records and confirm import or clearing again.");
            return false;
          }
          updated = new Set(next);
        }
        const serialized = serialize(updated);
        parseKnown(serialized);
        stage = "write";
        root.localStorage.setItem(KEY, serialized);
        wrote = true;
        if (root.localStorage.getItem(KEY) !== serialized) throw new Error("Storage read-back verification failed.");
        savedRaw = serialized;
        baselineKnown = true;
        storageBroken = false;
        trustedState = true;
        earned = updated;
        if (memoryWarning) clearWarning();
        return true;
      });
      return saved;
    } catch (_) {
      if (stage === "lock") {
        locksBroken = true;
        warnLock("Exclusive cross-tab save protection was denied or timed out. Nothing was saved. Recording, import and clearing are disabled; safe export remains available. Reload to retry Web Locks.");
      } else {
        storageBroken = true;
        warn(wrote ?
          "The storage write could not be verified. It may have reached browser storage, but no success was reported. Reload to verify records before editing again." :
          "Browser storage is blocked, full, or invalid. This change was NOT saved. Export your last valid records or import a valid backup to recover.");
      }
      return false;
    } finally {
      root.clearTimeout(timeout);
      saving = false;
      if (!saved) status("");
      render(saved && deltaId !== null);
    }
  }
  function load() {
    baselineKnown = false;
    let legacy = false;
    try {
      const raw = root.localStorage.getItem(KEY);
      savedRaw = raw;
      baselineKnown = true;
      if (raw === null && root.localStorage.getItem(LEGACY_KEY) !== null) {
        legacy = true;
        throw new Error("Ambiguous directory-based collection.");
      }
      earned = raw === null ? new Set() : parseKnown(raw);
      storageBroken = false;
      trustedState = true;
      if (memoryWarning) clearWarning();
    } catch (_) {
      earned = new Set();
      storageBroken = true;
      trustedState = false;
      warn(legacy ?
        "Legacy directory-based collection detected. No achievements were migrated: shared guides cannot identify the credential earned. Original records are retained. Import a version 2 credential-ID backup or explicitly clear and re-record your individual achievements." :
        "Saved collection is corrupt, contains unknown achievement identifiers, or browser storage is unavailable. No achievements were loaded. Import a valid version 2 backup or explicitly clear local achievements to recover.");
    }
  }
  function render(celebrate) {
    const slots = all("[data-pin-id]");
    slots.forEach(slot => {
      const active = demo ? slot.getAttribute("data-pin-directory").startsWith("Azure/") :
        earned.has(slot.getAttribute("data-pin-id"));
      slot.classList.toggle("pin-earned", active);
      const state = slot.querySelector(".pin-state");
      if (state) state.textContent = demo && active ? "Tutorial demo — not earned" : active ? "Self-reported achievement" : "Empty slot";
      const mark = slot.querySelector(".pin-mark");
      if (mark) mark.textContent = demo && active ? "DEMO" : active ? "✓" : "○";
    });
    all("[data-award-toggle]").forEach(input => {
      const id = input.getAttribute("data-award-toggle");
      input.checked = earned.has(id);
      input.disabled = !catalogueReady || storageBroken || !knownIds.has(id) || tourActive || demo ||
        saving || !locksAvailable || locksBroken;
    });
    all("[data-collection-import]").forEach(input => {
      input.disabled = !catalogueReady || tourActive || demo || saving || !locksAvailable || locksBroken;
    });
    all("[data-collection-action]").forEach(button => {
      if (button.getAttribute("data-collection-action") === "clear") {
        button.disabled = !catalogueReady || tourActive || demo || saving || !locksAvailable || locksBroken;
      }
    });
    const complete = new Set();
    all("[data-case-provider]").forEach(box => {
      const pins = Array.from(box.querySelectorAll("[data-pin-id]"));
      const count = pins.filter(pin => pin.classList.contains("pin-earned")).length;
      const provider = box.getAttribute("data-case-provider");
      const label = box.querySelector("[data-case-count]");
      if (label) label.textContent = count + " / " + pins.length;
      const full = count === pins.length && count > 0;
      if (full) complete.add(provider);
      box.classList.toggle("case-complete", full);
      const message = box.querySelector(".case-completion");
      if (message) message.textContent = full ? (demo ? "Tutorial case complete — not earned" : "Case complete. A collection of milestones, recorded by you.") : "";
      if (celebrate && full && !lastComplete.has(provider)) {
        box.classList.remove("case-celebrate");
        void box.offsetWidth;
        box.classList.add("case-celebrate");
      }
    });
    lastComplete = complete;
    all("[data-collection-demo]").forEach(node => { node.hidden = !demo; });
    all("[data-collection-lock]").forEach(node => { node.hidden = !tourActive && !demo; });
    all(".collection-main").forEach(node => { node.classList.toggle("collection-demo-active", demo); });
    if (!demo && !tourActive && memoryWarning.startsWith("Tutorial is read-only")) {
      if (storageBroken) warn("Recording remains disabled until browser storage is recovered. Import a valid version 2 credential-ID backup or explicitly clear the active collection.");
      else clearWarning();
    }
    if (lockWarning) warn(lockWarning);
    const count = slots.filter(slot => slot.classList.contains("pin-earned")).length;
    all("[data-collection-total]").forEach(node => {
      node.textContent = demo ? "Tutorial demo — not earned" : count + " / " + slots.length + " pins recorded";
    });
  }
  function filter() {
    const search = doc.querySelector("[data-collection-search]");
    const select = doc.querySelector("[data-collection-filter]");
    const query = search ? search.value.trim().toLowerCase() : "";
    const provider = select ? select.value : "";
    let visible = 0;
    all("[data-case-provider]").forEach(box => {
      let matches = 0;
      Array.from(box.querySelectorAll("[data-pin-id]")).forEach(slot => {
        const found = (!provider || provider === box.getAttribute("data-case-provider")) &&
          (box.getAttribute("data-case-provider") + " " + slot.textContent).toLowerCase().includes(query);
        slot.hidden = !found;
        if (found) matches++;
      });
      box.hidden = !matches;
      if (matches && query) box.open = true;
      visible += matches;
    });
    all("[data-collection-empty]").forEach(node => { node.hidden = visible !== 0; });
  }
  function showCase(provider) {
    const box = all("[data-case-provider]").find(node =>
      node.getAttribute("data-case-provider").toLowerCase() === String(provider).toLowerCase());
    if (!box) return false;
    const search = doc.querySelector("[data-collection-search]"), select = doc.querySelector("[data-collection-filter]");
    if (search) search.value = "";
    if (select) select.value = "";
    filter();
    box.open = true;
    box.scrollIntoView({block: "center", behavior: "auto"});
    const summary = box.querySelector("summary");
    if (summary) summary.focus({preventScroll: true});
    return true;
  }
  function setDemo(provider) {
    // Only the Azure tour has a demo. It never writes state or changes toggles.
    demo = provider !== null && String(provider).toLowerCase() === "azure";
    if (ready) render(false);
    if (demo) showCase("Azure");
    return demo;
  }
  function setTourActive(active) {
    tourActive = active === true;
    if (ready) render(false);
    return tourActive;
  }
  root.CertzCollection = {setDemo, showCase, setTourActive};
  function init() {
    if (hydrateCatalogue()) load();
    ready = true;
    render(false);
    if (!locksAvailable) warnLock("Web Locks cross-tab protection is unavailable in this browser or context. Recording, import and clearing are disabled rather than risking lost updates. Existing valid records can still be exported.");
    doc.addEventListener("change", async event => {
      const input = event.target;
      if (input.matches('[data-award-toggle]')) {
        if (tourActive || demo) {
          warn("Tutorial is read-only. No achievement was changed or saved. Exit the tutorial before editing your real collection.");
          render(false);
          return;
        }
        const id = input.getAttribute("data-award-toggle");
        if (!catalogueReady || !validId(id) || !knownIds.has(id)) { warn("Invalid or unavailable achievement catalogue identifier; nothing was saved."); render(false); return; }
        if (storageBroken) {
          warn("Storage needs recovery before recording achievements. Export a backup, then import or explicitly clear local achievements.");
          render(false);
          return;
        }
        const next = new Set(earned);
        if (input.checked) next.add(id); else next.delete(id);
        if (next.size > MAX_PINS) { warn("Collection limit reached. Nothing was saved."); render(false); return; }
        const saved = await save(next, id);
        render(saved);
        if (saved) status("Saved on this browser — self-reported, not issuer-verified.");
      }
      if (input.matches("[data-collection-filter]")) filter();
      if (input.matches("[data-collection-import]")) {
        const file = input.files && input.files[0];
        if (!file) return;
        if (tourActive || demo) {
          warn("Tutorial is read-only. Import is disabled and no records were changed.");
          input.value = "";
          render(false);
          return;
        }
        try {
          if (!catalogueReady) throw new Error("Catalogue unavailable.");
          if (file.size > MAX_BYTES) throw new Error("Collection file is too large.");
          const next = parseKnown(await file.text());
          if (tourActive || demo) {
            warn("Tutorial is read-only. Import is disabled and no records were changed.");
            render(false);
            return;
          }
          if (!root.confirm("Replace your local achievements with this file's " + next.size + " self-reported records?")) return;
          if (await save(next)) { render(false); status("Imported and saved locally. These records are self-reported, not verified."); }
        } catch (_) {
          warn("Import failed: use version 2 JSON under 100 KB with unique reviewed credential IDs. Version 1 directory-based backups are ambiguous and cannot be migrated. Nothing was changed.");
        } finally { input.value = ""; }
      }
    });
    doc.addEventListener("input", event => { if (event.target.matches("[data-collection-search]")) filter(); });
    doc.addEventListener("click", async event => {
      const button = event.target.closest("[data-collection-action]");
      if (!button) return;
      const action = button.getAttribute("data-collection-action");
      if (action === "exit-demo") { setDemo(null); status("Real collection restored."); }
      if (action === "clear" && (tourActive || demo)) {
        warn("Tutorial is read-only. Clearing is disabled and no records were changed.");
        render(false);
        return;
      }
      if (action === "clear" && root.confirm("Clear the active collection on this browser? Export a backup first. This cannot be undone. Legacy directory-based records, if present, are retained unchanged for manual recovery.")) {
        if (await save(new Set())) { render(false); status("Active collection cleared. Any legacy directory records were retained unchanged."); }
      }
      if (action === "export") {
        try {
          if (catalogueReady && baselineKnown) {
            try {
              if (root.localStorage.getItem(KEY) !== savedRaw) { load(); render(false); }
            } catch (_) {
              warn("Browser storage cannot be refreshed. Export uses your last valid in-memory records, not unsaved changes.");
            }
          }
          if (!trustedState) { warn("Storage could not be read reliably. Export is disabled to avoid creating an empty or misleading backup. Recover from a valid backup first."); return; }
          const url = root.URL.createObjectURL(new root.Blob([serialize(earned)], {type: "application/json"}));
          const link = doc.createElement("a");
          link.href = url; link.download = "certzdesk-collection-v2.json";
          doc.body.append(link); link.click(); link.remove();
          root.setTimeout(() => root.URL.revokeObjectURL(url), 1000);
          status("JSON export requested. Check your browser's downloads.");
        } catch (_) { warn("Export could not start in this browser. Your saved collection has not changed."); }
      }
    });
    root.addEventListener("storage", event => {
      if (catalogueReady && (event.key === KEY || event.key === LEGACY_KEY || event.key === null)) { load(); render(false); }
    });
    root.addEventListener("pagehide", () => { demo = false; tourActive = false; render(false); });
    root.addEventListener("pageshow", event => {
      if (catalogueReady && event.persisted) { demo = false; load(); render(false); }
    });
    doc.addEventListener("keydown", event => { if (event.key === "Escape" && demo) setDemo(null); });
    doc.addEventListener("click", event => { if (demo && event.target.closest("a[href]")) setDemo(null); });
    doc.addEventListener("certz:tour-cancel", () => setDemo(null));
    doc.addEventListener("certz:tour-end", () => setDemo(null));
    all("[data-case-provider]").forEach(box => {
      box.addEventListener("animationend", event => {
        if (event.animationName === "case-gleam") box.classList.remove("case-celebrate");
      });
    });
  }
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", init, {once: true});
  else init();
})(typeof window !== "undefined" ? window : null);
