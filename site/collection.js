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
  const study = Boolean(doc.querySelector('[data-collection-mode="study"]'));
  const casePin = study ? "[data-course-pin]" : "[data-pin-id]";
  const pinId = slot => study ? slot.dataset.coursePin : slot.dataset.pinId;
  let earned = new Set(), demo = false, storageBroken = false, trustedState = false, ready = false;
  let catalogueReady = false, knownIds = new Set(), startingEarned = new Set();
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
    const starting = root.CertzCollectionStartingEarned === undefined ? [] : root.CertzCollectionStartingEarned;
    if (!Array.isArray(starting) || starting.length > MAX_PINS ||
        !starting.every(id => validId(id) && knownIds.has(id)) ||
        new Set(starting).size !== starting.length) {
      warn("Starting collection is invalid. Recording, import and clearing are disabled; saved records have not been changed.");
      return false;
    }
    startingEarned = new Set(starting);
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
          updated = current === null ? new Set(startingEarned) : parseKnown(current);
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
      earned = raw === null ? new Set(startingEarned) : parseKnown(raw);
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
      Array.from(box.querySelectorAll(casePin)).forEach(slot => {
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
  function initCabinet() {
    const showroom = doc.querySelector("[data-cabinet-showroom]");
    if (!showroom || !root.CSS || !root.CSS.supports("transform-style", "preserve-3d")) return;
    const find = name => showroom.querySelector("[data-cabinet-" + name + "]");
    const provider = find("provider"), model = find("case"), pins = find("pins");
    const inspector = find("inspector"), stage = find("stage"), turn = find("turn"), tilt = find("tilt");
    const recordedOnly = find("earned");
    const orbit = showroom.querySelector(".cabinet-orbit"), roll = find("roll"), zoom = find("zoom");
    const inspection = find("inspection"), spin = find("spin"), rotation = find("rotation");
    const motion = root.matchMedia("(prefers-reduced-motion: reduce)");
    const boxes = all("[data-case-provider]");
    if (!boxes.length) return;
    const openingLabels = {"slide-left": ["Slide cover left", "Replace cover"],
      slide: ["Slide glass", "Close glass"], lift: ["Lift canopy", "Lower canopy"],
      pivot: ["Swing glass", "Close glass"], split: ["Open doors", "Close doors"]};
    function lidLabel() {
      const labels = openingLabels[currentBox().dataset.caseOpening] || ["Open lid", "Close lid"];
      find("lid").textContent = labels[showroom.classList.contains("cabinet-closed") ? 0 : 1];
      pins.inert = currentBox().dataset.caseOpening === "slide-left" &&
        showroom.classList.contains("cabinet-closed");
    }
    let page = 0, selectedId = null, dragging = null, badgeDragging = null;
    let orientation = [0, 0, 0, 1], pan = [0, 0];
    const pointers = new Map();
    const unit = vector => {
      const length = Math.hypot(...vector);
      return vector.map(value => value / length);
    };
    const multiply = (a, b) => unit([
      a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1],
      a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0],
      a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3],
      a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]
    ]);
    function axisAngle(axis, degrees) {
      const half = degrees * Math.PI / 360, result = [0, 0, 0, Math.cos(half)];
      result[axis] = Math.sin(half);
      return result;
    }
    function paintCamera(sync = false) {
      const [x, y, z, w] = orientation, sine = Math.hypot(x, y, z);
      model.style.setProperty("--cabinet-rotation", sine < 1e-8 ? "rotateX(0deg)" :
        `rotate3d(${x / sine},${y / sine},${z / sine},${2 * Math.atan2(sine, w)}rad)`);
      const open = !showroom.classList.contains("cabinet-closed");
      if (!stage.clientWidth || !orbit.offsetHeight) return;
      const book = ["book", "book-right"].includes(currentBox().dataset.caseOpening);
      const sliding = open && currentBox().dataset.caseOpening === "slide-left";
      const beside = sliding && root.innerWidth > 600;
      const fit = Math.min(1, stage.clientHeight * (open && !sliding ? .30 : .78) / orbit.offsetHeight,
        stage.clientWidth * (beside ? .40 : sliding ? .90 : open ? (book ? .40 : .60) : .90) / orbit.offsetWidth);
      const scale = fit * Number(zoom.value) / 100;
      const offset = beside ? orbit.offsetWidth * .56 * scale : 0;
      orbit.style.transform = `translate3d(${pan[0] + offset}px,${pan[1]}px,0) scale(${scale})`;
      if (sync) {
        const m13 = 2 * (x * z + y * w);
        const pitch = Math.abs(m13) < .9999999 ?
          Math.atan2(2 * (x * w - y * z), 1 - 2 * (x * x + y * y)) :
          Math.atan2(2 * (y * z + x * w), 1 - 2 * (x * x + z * z));
        tilt.value = String(pitch * 180 / Math.PI);
        turn.value = String(Math.asin(Math.max(-1, Math.min(1, m13))) * 180 / Math.PI);
        roll.value = String(Math.abs(m13) < .9999999 ?
          Math.atan2(2 * (z * w - x * y), 1 - 2 * (y * y + z * z)) * 180 / Math.PI : 0);
      }
    }
    function ballPoint(point) {
      const bounds = stage.getBoundingClientRect(), radius = Math.min(bounds.width, bounds.height) * .44;
      const x = (point.x - bounds.x - bounds.width / 2 - pan[0]) / radius;
      const y = (point.y - bounds.y - bounds.height / 2 - pan[1]) / radius;
      return unit([x, y, Math.sqrt(Math.max(0, 1 - x * x - y * y))]);
    }
    function rotateBetween(a, b) {
      const dot = a.reduce((sum, value, index) => sum + value * b[index], 0);
      const cross = (u, v) => [u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
      const delta = dot < -.999999 ? [...unit(cross(a, Math.abs(a[0]) < .9 ? [1, 0, 0] : [0, 1, 0])), 0] :
        unit([...cross(a, b), 1 + dot]);
      orientation = multiply(delta, orientation);
      paintCamera(true);
    }
    function stopInspection(restoreFocus = false) {
      inspection.hidden = true;
      spin.replaceChildren();
      showroom.classList.remove("cabinet-inspecting");
      badgeDragging = null;
      if (restoreFocus) {
        const button = Array.from(pins.querySelectorAll("button")).find(n => n.dataset.cabinetPin === selectedId);
        if (button) button.focus({preventScroll: true});
      }
    }
    function manualRotation(value, pitch) {
      inspection.dataset.manual = "true";
      rotation.value = String(Math.max(-180, Math.min(180, value)));
      spin.style.setProperty("--badge-y", rotation.value + "deg");
      if (pitch !== undefined) spin.style.setProperty("--badge-x", pitch + "deg");
      find("auto").textContent = "Auto turn";
      find("auto").setAttribute("aria-pressed", "true");
    }
    function liftBadge(slot) {
      const box = currentBox();
      const code = slot.querySelector(".pin-code").textContent;
      renderMetalBadge(spin, slot.querySelector(".pin-art"), code, box.dataset.caseProvider, box.dataset.studyMetal);
      find("inspection-name").textContent = code;
      delete inspection.dataset.manual;
      inspection.dataset.paused = String(motion.matches);
      find("auto").textContent = motion.matches ? "Start turn" : "Pause turn";
      find("auto").setAttribute("aria-pressed", String(motion.matches));
      rotation.value = "-18";
      spin.style.removeProperty("--badge-x");
      spin.style.setProperty("--badge-y", "-18deg");
      inspection.hidden = false;
      showroom.classList.add("cabinet-inspecting");
      const button = Array.from(pins.querySelectorAll("button")).find(n => n.dataset.cabinetPin === selectedId);
      const origin = button && button.getBoundingClientRect(), target = presentation.getBoundingClientRect();
      const lift = find("lift");
      lift.style.setProperty("--badge-from-x", origin ? origin.x + origin.width / 2 - target.x - target.width / 2 + "px" : "0px");
      lift.style.setProperty("--badge-from-y", origin ? origin.y + origin.height / 2 - target.y - target.height / 2 + "px" : "0px");
      lift.style.setProperty("--badge-from-scale", origin ? String(Math.min(1, origin.width / lift.offsetWidth)) : ".2");
      find("return").focus({preventScroll: true});
    }
    find("return").addEventListener("click", () => stopInspection(true));
    find("front").addEventListener("click", () => manualRotation(0, -9));
    find("back").addEventListener("click", () => manualRotation(180, 23));
    find("side").addEventListener("click", () => manualRotation(180, 83));
    rotation.addEventListener("input", () => manualRotation(Number(rotation.value)));
    find("auto").addEventListener("click", () => {
      const paused = inspection.dataset.manual !== "true" && inspection.dataset.paused !== "true";
      delete inspection.dataset.manual;
      spin.style.removeProperty("--badge-x");
      inspection.dataset.paused = String(paused);
      find("auto").textContent = paused ? "Resume turn" : "Pause turn";
      find("auto").setAttribute("aria-pressed", String(paused));
    });
    motion.addEventListener("change", () => {
      if (!inspection.hidden && motion.matches) {
        inspection.dataset.paused = "true";
        find("auto").textContent = "Start turn";
        find("auto").setAttribute("aria-pressed", "true");
      }
    });
    doc.addEventListener("keydown", event => {
      if (event.key === "Escape" && !inspection.hidden) stopInspection(true);
    });
    const presentation = find("presentation");
    presentation.addEventListener("pointerdown", event => {
      if (event.button !== 0) return;
      const matrix = new root.DOMMatrixReadOnly(getComputedStyle(spin).transform);
      const angle = Math.atan2(matrix.m31, matrix.m11) * 180 / Math.PI;
      badgeDragging = {id: event.pointerId, x: event.clientX, angle};
      manualRotation(angle, Math.atan2(matrix.m23, matrix.m22) * 180 / Math.PI);
      presentation.setPointerCapture(event.pointerId);
    });
    presentation.addEventListener("pointermove", event => {
      if (badgeDragging && event.pointerId === badgeDragging.id)
        manualRotation(badgeDragging.angle + (event.clientX - badgeDragging.x) * .7);
    });
    for (const event of ["pointerup", "pointercancel", "lostpointercapture"])
      presentation.addEventListener(event, () => { badgeDragging = null; });
    function currentBox() {
      return boxes.find(box => box.dataset.caseProvider === provider.value);
    }
    function camera() {
      orientation = multiply(multiply(axisAngle(0, Number(tilt.value)), axisAngle(1, Number(turn.value))),
        axisAngle(2, Number(roll.value)));
      paintCamera();
    }
    function inspect(id, lift = false) {
      const box = currentBox();
      const slot = box && Array.from(box.querySelectorAll(casePin)).find(node => pinId(node) === id);
      if (!slot) return;
      selectedId = id;
      inspector.replaceChildren();
      const heading = doc.createElement("h2"), link = slot.querySelector(".pin-title").cloneNode(true);
      heading.append(link);
      const state = doc.createElement("p");
      state.className = "cabinet-inspector-state";
      state.textContent = study ? "Original study badge · not an award" :
        earned.has(id) ? "Recorded · self-reported" : "Catalogue preview · not earned";
      const source = slot.querySelector(".pin-provenance").cloneNode(true);
      source.removeAttribute("class");
      const provenance = doc.createElement("details"), sourceSummary = doc.createElement("summary");
      sourceSummary.textContent = "Artwork source";
      provenance.append(sourceSummary, source);
      const actions = doc.createElement("div");
      actions.className = "cabinet-inspector-actions";
      if (study) {
        const details = link.cloneNode();
        details.textContent = "Course details";
        actions.append(details, slot.querySelector(".pin-study-source").cloneNode(true));
      } else {
        const roadmap = doc.createElement("a");
        roadmap.href = link.getAttribute("href").replace(/README\.html$/, "ROADMAP.html");
        roadmap.textContent = "View recommended roadmap";
        const manage = doc.createElement("button");
        manage.type = "button";
        manage.textContent = "Manage this achievement";
        manage.addEventListener("click", () => {
          stopInspection();
          box.open = true;
          slot.querySelector(".pin-inspector").open = true;
          slot.scrollIntoView({block: "center", behavior: "auto"});
          slot.querySelector(".pin-trigger").focus({preventScroll: true});
        });
        actions.append(roadmap, manage);
      }
      inspector.append(heading, state, actions, provenance);
      inspector.hidden = false;
      if (lift) liftBadge(slot);
      pins.querySelectorAll("button").forEach(button => button.setAttribute("aria-pressed",
        String(button.dataset.cabinetPin === id)));
    }
    function fitPins(box, count) {
      const columns = Number(box.dataset.caseColumns), rows = Number(box.dataset.caseRows);
      const dense = find("single-view").checked &&
        (count > columns * rows || pins.clientHeight < rows * 44);
      const aspect = pins.clientHeight ? pins.clientWidth / pins.clientHeight : columns / rows;
      const fittedColumns = dense ? Math.max(columns, Math.ceil(Math.sqrt(count * aspect))) : columns;
      const fittedRows = dense ? Math.max(rows, Math.ceil(count / fittedColumns)) : rows;
      pins.style.setProperty("--cabinet-columns", fittedColumns);
      pins.style.setProperty("--cabinet-rows", fittedRows);
      pins.classList.toggle("cabinet-pins-dense", dense);
    }
    function draw() {
      const box = currentBox();
      if (!box) return;
      const profile = Array.from(box.classList).find(name => name.startsWith("case-") && name !== "case-shell");
      model.className = "cabinet-case " + (profile || "case-custom");
      model.dataset.badgeProvider = box.dataset.caseProvider;
      if (study) model.dataset.studyMetal = box.dataset.studyMetal;
      const form = box.dataset.caseForm;
      const columns = Number(box.dataset.caseColumns), rows = Number(box.dataset.caseRows);
      const pageSize = columns * rows;
      showroom.dataset.cabinetForm = form;
      showroom.dataset.cabinetOpening = box.dataset.caseOpening;
      find("lid").hidden = box.dataset.caseOpening === "fixed";
      lidLabel();
      const mark = find("glass-mark"), logo = box.querySelector(".case-plaque-logo img");
      mark.replaceChildren();
      if (logo) {
        const printed = logo.cloneNode();
        printed.alt = "";
        printed.loading = "eager";
        mark.append(printed);
      } else mark.textContent = provider.value;
      const allPins = Array.from(box.querySelectorAll(casePin));
      // Preview never changes the collection or represents these pins as earned.
      const shown = recordedOnly?.checked ? allPins.filter(slot => earned.has(pinId(slot))) : allPins;
      const singleView = find("single-view").checked;
      fitPins(box, shown.length);
      const pages = singleView ? 1 : Math.max(1, Math.ceil(shown.length / pageSize));
      page = Math.max(0, Math.min(page, pages - 1));
      const tray = singleView ? shown : shown.slice(page * pageSize, (page + 1) * pageSize);
      pins.replaceChildren();
      for (const [index, slot] of tray.entries()) {
        const id = pinId(slot);
        const button = doc.createElement("button");
        button.type = "button";
        button.className = "cabinet-pin";
        button.dataset.cabinetPin = id;
        button.setAttribute("aria-label", slot.querySelector(".pin-trigger").getAttribute("aria-label"));
        button.setAttribute("aria-pressed", String(selectedId === id));
        button.classList.toggle("cabinet-pin-earned", !study && earned.has(id));
        const image = slot.querySelector(".pin-art");
        if (image) {
          const art = image.cloneNode();
          const surface = doc.createElement("span");
          surface.className = "cabinet-badge-surface";
          surface.style.setProperty("--badge-mask", "url(" + JSON.stringify(image.src) + ")");
          surface.style.setProperty("--badge-shimmer-delay", -index * .8 + "s");
          art.className = "cabinet-badge-art";
          art.loading = "eager";
          surface.append(art);
          button.append(surface);
        }
        const code = doc.createElement("span");
        code.className = "cabinet-pin-code";
        code.textContent = slot.querySelector(".pin-code").textContent;
        const record = doc.createElement("span");
        record.className = "cabinet-pin-record";
        record.textContent = earned.has(id) ? "Recorded" : "Preview · not earned";
        const disclosure = slot.querySelector(".artwork-fallback-label,.artwork-reference-label");
        if (disclosure) {
          button.title = disclosure.textContent;
          button.setAttribute("aria-description", disclosure.textContent);
          const note = doc.createElement("span");
          note.className = "cabinet-artwork-note";
          note.textContent = disclosure.classList.contains("artwork-fallback-label") ? "STUDY artwork" : "Shared reference";
          button.append(note);
        }
        button.append(code);
        if (!study) button.append(record);
        button.addEventListener("click", () => inspect(id, true));
        pins.append(button);
      }
      if (!tray.length) {
        const empty = doc.createElement("p");
        empty.className = "cabinet-empty";
        empty.textContent = "No recorded badges yet.";
        pins.append(empty);
      }
      find("engraving").textContent = provider.value.toUpperCase();
      find("material").textContent = box.dataset.caseDesign;
      find("swatch").style.backgroundColor = getComputedStyle(model).getPropertyValue("--cabinet-velvet");
      find("page").textContent = singleView ? shown.length + (shown.length === 1 ? " badge" : " badges") :
        shown.length ? (page + 1) + " / " + pages : "0 badges";
      find("previous").hidden = singleView;
      find("next").hidden = singleView;
      find("previous").disabled = page === 0;
      find("next").disabled = page >= pages - 1;
      find("preview-note").textContent = study ? "Study badges · not awards." : recordedOnly.checked ?
        "Recorded on this browser · not issuer-verified." :
        "Catalogue preview · not earned.";
      if (selectedId && tray.some(slot => pinId(slot) === selectedId)) inspect(selectedId);
      else { stopInspection(); inspector.hidden = true; selectedId = null; }
    }
    const initialBox = study ? boxes.find(box => "#course-case-" + box.dataset.studyMetal === root.location.hash) :
      boxes.find(box => Array.from(box.querySelectorAll(casePin)).some(slot => earned.has(pinId(slot))));
    provider.value = (initialBox || boxes[0]).dataset.caseProvider;
    function resetCamera() {
      turn.value = "-12";
      tilt.value = "24";
      roll.value = "0";
      zoom.value = "100";
      pan = [0, 0];
      camera();
    }
    provider.addEventListener("change", () => {
      cancelCoverDrag();
      page = 0; selectedId = null;
      showroom.classList.add("cabinet-closed");
      find("lid").setAttribute("aria-pressed", "true");
      resetCamera();
      draw();
      paintCamera();
    });
    recordedOnly?.addEventListener("change", () => { page = 0; draw(); });
    find("single-view").addEventListener("change", () => { page = 0; draw(); });
    find("previous").addEventListener("click", () => { page--; draw(); });
    find("next").addEventListener("click", () => { page++; draw(); });
    function setLid(closed) {
      showroom.classList.toggle("cabinet-closed", closed);
      find("lid").setAttribute("aria-pressed", String(closed));
      lidLabel();
      paintCamera();
    }
    find("lid").addEventListener("click", () => setLid(!showroom.classList.contains("cabinet-closed")));
    if (study) {
      boxes.forEach(box => {
        const button = box.querySelector("[data-study-showroom]");
        button.hidden = false;
        button.addEventListener("click", () => {
          if (provider.value !== box.dataset.caseProvider) {
            provider.value = box.dataset.caseProvider;
            provider.dispatchEvent(new root.Event("change"));
          }
          setLid(false);
          showroom.scrollIntoView({block: "start"});
          stage.focus({preventScroll: true});
        });
      });
    }
    const cover = find("gpu-cover"), lid = cover.parentElement;
    let coverDrag = null;
    function cancelCoverDrag() {
      if (!coverDrag) return;
      const pointer = coverDrag.id;
      coverDrag = null;
      showroom.classList.remove("cabinet-cover-dragging");
      lid.style.removeProperty("--cabinet-cover-x");
      if (cover.hasPointerCapture(pointer)) cover.releasePointerCapture(pointer);
    }
    cover.addEventListener("pointerdown", event => {
      if (event.button !== 0 || coverDrag || currentBox().dataset.caseOpening !== "slide-left") return;
      event.stopPropagation();
      event.preventDefault();
      coverDrag = {id: event.pointerId, x: event.clientX, width: cover.getBoundingClientRect().width,
        closed: showroom.classList.contains("cabinet-closed")};
      showroom.classList.add("cabinet-cover-dragging");
      cover.setPointerCapture(event.pointerId);
    });
    cover.addEventListener("pointermove", event => {
      if (!coverDrag || coverDrag.id !== event.pointerId) return;
      const shift = (event.clientX - coverDrag.x) / coverDrag.width * 100;
      const position = Math.max(-112, Math.min(0, (coverDrag.closed ? 0 : -112) + shift));
      lid.style.setProperty("--cabinet-cover-x", position + "%");
    });
    function releaseCover(event) {
      if (!coverDrag || coverDrag.id !== event.pointerId) return;
      const original = coverDrag;
      coverDrag = null;
      showroom.classList.remove("cabinet-cover-dragging");
      lid.style.removeProperty("--cabinet-cover-x");
      const distance = event.clientX - original.x, threshold = Math.max(24, original.width * .18);
      const cancelled = event.type !== "pointerup";
      setLid(cancelled ? original.closed : original.closed ? distance > -threshold : distance > threshold);
    }
    for (const event of ["pointerup", "pointercancel", "lostpointercapture"]) {
      cover.addEventListener(event, releaseCover);
    }
    for (const input of [turn, tilt, roll]) input.addEventListener("input", camera);
    zoom.addEventListener("input", () => paintCamera());
    find("reset").addEventListener("click", resetCamera);
    function startGesture() {
      const points = Array.from(pointers.values());
      dragging = points.length > 1 ? {points, pan: [...pan], zoom: Number(zoom.value)} :
        {point: points[0], pan: [...pan]};
    }
    stage.addEventListener("pointerdown", event => {
      if (![0, 2].includes(event.button) || event.target.closest("button,a,[data-cabinet-inspection]")) return;
      pointers.set(event.pointerId, {x: event.clientX, y: event.clientY, pan: event.button === 2 || event.shiftKey});
      startGesture();
      stage.setPointerCapture(event.pointerId);
      stage.classList.add("cabinet-dragging");
    });
    stage.addEventListener("pointermove", event => {
      if (!dragging || !pointers.has(event.pointerId)) return;
      pointers.set(event.pointerId, {...pointers.get(event.pointerId), x: event.clientX, y: event.clientY});
      const points = Array.from(pointers.values());
      if (points.length > 1 && dragging.points) {
        const [a, b] = points, [first, second] = dragging.points;
        const distance = Math.hypot(second.x - first.x, second.y - first.y);
        zoom.value = String(dragging.zoom * Math.hypot(b.x - a.x, b.y - a.y) / Math.max(1, distance));
        pan = [dragging.pan[0] + (a.x + b.x - first.x - second.x) / 2,
          dragging.pan[1] + (a.y + b.y - first.y - second.y) / 2];
        paintCamera();
      } else if (points[0].pan) {
        pan = [dragging.pan[0] + points[0].x - dragging.point.x,
          dragging.pan[1] + points[0].y - dragging.point.y];
        paintCamera();
      } else {
        rotateBetween(ballPoint(dragging.point), ballPoint(points[0]));
        dragging.point = points[0];
      }
    });
    function release(event) {
      pointers.delete(event.pointerId);
      if (pointers.size) startGesture();
      else { dragging = null; stage.classList.remove("cabinet-dragging"); }
    }
    stage.addEventListener("pointerup", release);
    stage.addEventListener("pointercancel", release);
    stage.addEventListener("lostpointercapture", release);
    stage.addEventListener("contextmenu", event => {
      if (!event.target.closest("button,a,[data-cabinet-inspection]")) event.preventDefault();
    });
    stage.addEventListener("wheel", event => {
      if (event.target.closest("[data-cabinet-inspection]")) return;
      event.preventDefault();
      zoom.value = String(Number(zoom.value) * Math.exp(-event.deltaY * .001));
      paintCamera();
    }, {passive: false});
    stage.addEventListener("keydown", event => {
      if (event.target !== stage) return;
      const direction = {ArrowLeft: -1, ArrowRight: 1, ArrowUp: -1, ArrowDown: 1}[event.key];
      if (direction) {
        const horizontal = event.key === "ArrowLeft" || event.key === "ArrowRight";
        if (event.altKey) pan[horizontal ? 0 : 1] += direction * 16;
        else orientation = multiply(axisAngle(event.shiftKey ? 2 : horizontal ? 1 : 0, direction * 15), orientation);
        paintCamera(true);
      } else if (event.key === "Home") resetCamera();
      else if (["+", "=", "-"].includes(event.key)) {
        zoom.value = String(Number(zoom.value) + (event.key === "-" ? -10 : 10));
        paintCamera();
      } else return;
      event.preventDefault();
    });
    new root.ResizeObserver(() => {
      fitPins(currentBox(), pins.querySelectorAll(".cabinet-pin").length);
      paintCamera();
    }).observe(stage);
    if (!study) {
      const observer = new root.MutationObserver(draw);
      boxes.forEach(box => box.querySelectorAll(casePin).forEach(slot =>
        observer.observe(slot, {attributes: true, attributeFilter: ["class"]})));
    }
    showroom.hidden = false;
    resetCamera();
    draw();
    paintCamera();
  }
  // Only the selected pin needs closed solids. Reuse it between inspections.
  let inspectionPin;
  function makeInspectionPin() {
    const assembly = doc.createElement("span");
    assembly.className = "badge-fastener";
    assembly.setAttribute("aria-hidden", "true");
    const unit = value => value.toFixed(3) + "cqmin";
    const steel = ["#b7c9d0", "#fffef3", "#9eb0b8", "#384954", "#7b8c95", "#d3dfe2",
      "#899ca8", "#415361", "#85949a", "#bac9cd", "#364653", "#617885"];

    // Extrude a clockwise outline along local Z. Each edge gets a perpendicular
    // wall, so a turn exposes solid sides rather than stacked copies of a face.
    function solid(name, outline, length, x, y, z, rotation = "") {
      const part = doc.createElement("span");
      part.className = "pin-part pin-" + name;
      const radius = Math.max(...outline.flat().map(Math.abs));
      const percent = value => (50 + 50 * value / radius).toFixed(2) + "%";
      part.style.width = unit(2 * radius);
      part.style.transform = `translate(-50%,-50%) translate3d(${unit(x)},${unit(y)},${unit(z)}) ${rotation}`;
      part.style.setProperty("--half-length", unit(length / 2));
      part.style.setProperty("--outline", "polygon(" + outline.map(
        ([a, b]) => `${percent(a)} ${percent(b)}`).join(",") + ")");
      outline.forEach(([a, b], index) => {
        const [c, d] = outline[(index + 1) % outline.length];
        const dx = c - a, dy = d - b, width = Math.hypot(dx, dy);
        const wall = doc.createElement("i");
        wall.style.width = unit(width + .12);
        wall.style.transform = `translate(-50%,-50%) translate(${unit((a + c) / 2)},${unit((b + d) / 2)}) ` +
          `rotateZ(${Math.atan2(dy, dx)}rad) rotateX(90deg)`;
        const light = (.8 * dx - .5 * dy) / width;
        wall.style.backgroundColor = name === "needle" ? steel[index] :
          name === "barrel" ? steel[(steel.length - index) % steel.length] :
          `hsl(202 13% ${Math.round(47 + 27 * light)}%)`;
        part.append(wall);
      });
      assembly.append(part);
    }
    function circle(radius, start) {
      return steel.map((_, i) => {
        const angle = start + (i - .5) * 2 * Math.PI / steel.length;
        return [radius * Math.cos(angle), radius * Math.sin(angle)];
      });
    }
    const height = 9.6;
    solid("hinge", [[-2.5,-4.8],[2.5,-4.8],[2.5,4.8],[-2.5,4.8]], height, -20, 0, height / 2);
    solid("barrel", circle(3.3, -Math.PI / 2), 12, -20, 0, height, "rotateX(-90deg)");
    solid("needle", circle(1.2, Math.PI), 37, -1.5, 0, height, "rotateY(90deg)");
    solid("socket", [[-2,-1.8],[2,-1.8],[2,1.8],[-2,1.8]], 6.4, 17.5, 4.25, 3.2);

    // The low end meets the socket; the other end curls up over the tapered tip.
    const steps = 15;
    const arc = radius => Array.from({length: steps + 1}, (_, i) => {
      const angle = (-143 + 249 * i / steps) * Math.PI / 180;
      return [radius * Math.cos(angle), radius * Math.sin(angle)];
    });
    solid("catch", [...arc(7), ...arc(3.7).reverse()], 3.1, 18.7, 0, 9.1, "rotateX(-34deg)");
    return assembly;
  }
  function renderMetalBadge(spin, art, identifier, provider, studyMetal) {
    spin.replaceChildren();
    spin.dataset.badgeProvider = provider;
    if (studyMetal) spin.dataset.studyMetal = studyMetal;
    else delete spin.dataset.studyMetal;
    spin.style.setProperty("--badge-mask", art ? "url(" + JSON.stringify(art.src) + ")" : "none");
    const compact = spin.classList.contains("library-badge-spin");
    const halfDepth = compact ? 2 : 4;
    for (let depth = -halfDepth; depth <= halfDepth; depth += compact ? 2 : 1) {
      const edge = doc.createElement("span");
      edge.className = "badge-edge";
      edge.style.transform = "translateZ(" + depth + "px)";
      edge.setAttribute("aria-hidden", "true");
      spin.append(edge);
    }
    for (let step = 1; step <= (compact ? 2 : 3); step++) {
      const bevel = doc.createElement("span");
      bevel.className = "badge-bevel";
      bevel.style.transform = "translateZ(" + (halfDepth + step) + "px) scale(" + (1 - step * .01) + ")";
      bevel.setAttribute("aria-hidden", "true");
      spin.append(bevel);
    }
    const front = doc.createElement("div"), back = doc.createElement("div");
    front.className = "badge-face badge-front";
    back.className = "badge-face badge-back";
    back.setAttribute("role", "img");
    back.setAttribute("aria-label", "Illustrative " + provider + "-tinted brushed-metal reverse with a raised hinged pin and open hook, not issuer artwork");
    if (art) {
      const image = art.cloneNode();
      image.className = "badge-face-art";
      image.loading = "eager";
      front.append(image);
    } else front.textContent = "Artwork unavailable";
    const stamp = doc.createElement("span");
    stamp.className = "badge-back-code";
    const maxLetters = compact ? 12 : 15;
    const mark = [identifier, provider, "certzDesk"].find(text => text && text.length <= maxLetters);
    stamp.textContent = mark;
    stamp.style.setProperty("--letters", mark.length);
    back.append(stamp);
    spin.append(front, back);
    if (spin.hasAttribute("data-cabinet-spin")) {
      // Only the cast shadow is clipped by the die. The hardware must bridge cut-outs.
      const shadow = doc.createElement("span");
      shadow.className = "pin-shadow";
      back.append(shadow);
      inspectionPin ??= makeInspectionPin();
      spin.append(inspectionPin);
    } else {
      const fitting = doc.createElement("span");
      fitting.className = "badge-fastener pin-preview";
      fitting.setAttribute("aria-hidden", "true");
      const needle = doc.createElement("span");
      needle.className = "pin-needle";
      fitting.append(needle);
      spin.append(fitting);
    }
  }
  const spinControls = new Map();
  const spinVisibility = root.IntersectionObserver ? new root.IntersectionObserver(entries => {
    entries.forEach(entry => {
      const control = spinControls.get(entry.target);
      if (!control || control.visible === entry.isIntersecting) return;
      control.visible = entry.isIntersecting;
      control.sync();
    });
  }) : null;
  function attachSpinMomentum(button, spin, showModel) {
    let excess = 0, frame = 0, previous = 0;
    const control = {visible: !spinVisibility, sync};
    function enabled() {
      return control.visible && !doc.hidden && doc.documentElement.classList.contains("motion-on");
    }
    function reset() {
      root.cancelAnimationFrame(frame);
      frame = 0;
      excess = 0;
      spin.getAnimations().forEach(animation => animation.updatePlaybackRate(1));
    }
    function sync(immediate = false) {
      if (showModel) showModel(control.visible && !doc.hidden, immediate);
      const active = enabled();
      button.disabled = !active;
      if (spin.isConnected) {
        spin.style.animationPlayState = active ? "" : "paused";
        spin.style.setProperty("--badge-play-state", active ? "running" : "paused");
      }
      if (!active && frame) reset();
    }
    function advance(now) {
      if (!enabled() || !spin.isConnected) { reset(); return; }
      excess *= Math.exp(-(now - previous) / 1800);
      previous = now;
      if (excess < .01) { reset(); return; }
      spin.getAnimations().forEach(animation => animation.updatePlaybackRate(1 + excess));
      frame = root.requestAnimationFrame(advance);
    }
    button.addEventListener("click", () => {
      if (!enabled()) return;
      if (!spin.isConnected && showModel) sync(true);
      if (!spin.getAnimations().length) return;
      excess += 3;
      spin.getAnimations().forEach(animation => animation.updatePlaybackRate(1 + excess));
      if (!frame) {
        previous = root.performance.now();
        frame = root.requestAnimationFrame(advance);
      }
    });
    spinControls.set(button, control);
    button.setAttribute("data-spin-badge", "");
    button.title = "Click to spin faster";
    sync();
    if (spinVisibility) spinVisibility.observe(button);
  }
  function initLibraryBadges() {
    if (!spinVisibility) return;
    const stages = all(".credential-card .sticker-stage");
    if (!stages.length) return;
    const waiting = new Set();
    let settle = 0;
    function resumePreviews() {
      settle = 0;
      for (const button of waiting) spinControls.get(button).sync();
      waiting.clear();
    }
    // Keep the original image while passing through a row. A click never waits.
    root.addEventListener("scroll", () => {
      root.clearTimeout(settle);
      settle = root.setTimeout(resumePreviews, 150);
    }, {passive: true});
    stages.forEach(stage => {
      const art = stage.querySelector("img");
      if (!art || stage.tagName !== "A") return;
      const card = stage.closest(".credential-card");
      const spin = doc.createElement("span");
      spin.className = "badge-spin library-badge-spin";
      function showModel(visible, immediate) {
        if (visible && !spin.isConnected && settle && !immediate) {
          waiting.add(button);
          return;
        }
        if (!visible || immediate) waiting.delete(button);
        if (visible === spin.isConnected) return;
        if (visible) {
          renderMetalBadge(spin, art, card.dataset.code, card.dataset.provider, card.dataset.studyMetal);
          spin.querySelector("img").classList.add("credential-sticker");
          art.replaceWith(spin);
        } else {
          spin.replaceWith(art);
          spin.replaceChildren();
        }
      }
      const button = doc.createElement("button");
      button.type = "button";
      button.className = stage.className;
      button.setAttribute("aria-label", "Spin badge: " + card.dataset.title);
      button.append(...stage.childNodes);
      stage.replaceWith(button);
      attachSpinMomentum(button, spin, showModel);
    });
  }
  function initCourseBadges() {
    const grid = doc.querySelector(".fde-grid");
    if (!grid || !spinVisibility) return;
    // A stationary course link needs only its original image until a flip is requested.
    function flip(event) {
      const stage = event.target.closest(".course-sticker");
      if (!stage || spinControls.has(stage) || !stage.matches(":hover,:focus-visible") ||
          !doc.documentElement.classList.contains("motion-on")) return;
      const card = stage.closest(".fde-card"), art = stage.querySelector("img");
      const spin = doc.createElement("span");
      spin.className = "badge-spin library-badge-spin";
      renderMetalBadge(spin, art, card.dataset.code, card.dataset.provider, card.dataset.studyMetal);
      art.replaceWith(spin);
      function release() {
        spinVisibility.unobserve(stage);
        spinControls.delete(stage);
        spin.replaceWith(art);
      }
      spinControls.set(stage, {visible: true, sync() {
        if (!this.visible || doc.hidden || !doc.documentElement.classList.contains("motion-on")) release();
      }});
      spinVisibility.observe(stage);
      spin.addEventListener("transitionend", e => {
        if (e.target === spin && !stage.matches(":hover,:focus-visible")) release();
      });
    }
    grid.addEventListener("pointerover", flip);
    grid.addEventListener("focusin", flip);
  }
  function initReaderBadges() {
    all("[data-reader-badge]").forEach(figure => {
      const stage = figure.querySelector(".reader-badge-stage");
      const art = stage.querySelector("img");
      if (!art) return;
      const spin = doc.createElement("div");
      spin.className = "badge-spin reader-badge-spin";
      renderMetalBadge(spin, art, figure.dataset.badgeCode, figure.dataset.provider);
      stage.querySelectorAll(".artwork-fallback-label,.artwork-reference-label").forEach(
        label => figure.querySelector("figcaption").append(label));
      const button = doc.createElement("button");
      button.type = "button";
      button.className = stage.className;
      button.setAttribute("aria-label", "Spin badge: " + figure.dataset.badgeCode);
      button.append(spin);
      stage.replaceWith(button);
      attachSpinMomentum(button, spin);
    });
  }
  function init() {
    const hasRecords = !study && Boolean(doc.querySelector("[data-award-toggle], [data-collection-action]"));
    if (hasRecords) {
      if (hydrateCatalogue()) load();
      ready = true;
      render(false);
    }
    initCabinet();
    initLibraryBadges();
    initCourseBadges();
    initReaderBadges();
    if (spinControls.size || doc.querySelector(".fde-grid")) {
      const syncSpins = () => spinControls.forEach(control => control.sync());
      new root.MutationObserver(syncSpins).observe(doc.documentElement, {attributes: true, attributeFilter: ["class"]});
      doc.addEventListener("visibilitychange", syncSpins);
    }
    doc.addEventListener("input", event => { if (event.target.matches("[data-collection-search]")) filter(); });
    if (study) doc.querySelector(".collection-tools").hidden = false;
    if (hasRecords && !locksAvailable) warnLock("Web Locks cross-tab protection is unavailable in this browser or context. Recording, import and clearing are disabled rather than risking lost updates. Existing valid records can still be exported.");
    doc.addEventListener("change", async event => {
      const input = event.target;
      if (input.matches("[data-collection-filter]")) filter();
      if (!hasRecords) return;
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
    if (!hasRecords) return;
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
