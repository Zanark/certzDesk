/* A nonmodal coach: the highlighted real controls stay keyboard/touch accessible. */
(function (root) {
  "use strict";
  function parseStep(value, length) {
    if (typeof value !== "string" || !/^\d{1,2}$/.test(value)) return null;
    const number = Number(value);
    return number < length ? number : null;
  }
  if (typeof module !== "undefined" && module.exports) module.exports = { parseStep };
  if (!root.document) return;
  const doc = root.document;
  function initialise() {
    const dialog = doc.querySelector(".guided-tour");
    if (!dialog || typeof dialog.show !== "function") return;
    const base = new URL((doc.body.dataset.root || "") + "index.html", root.location.href);
    const home = new URL("./", base);
    const example = doc.body.dataset.tourExample;
    const steps = [
      { page: "index.html", selector: '[data-tour="welcome"]', title: "A desk, not a wall of text.",
        copy: "Explore a credential, follow its visual roadmap, then record what you actually earn. Secondary explanations stay in expandable notes. Nothing here automatically enrols you or declares a credential earned." },
      { page: "index.html", selector: 'input[name="q"]', try: 'input[name="q"]', title: "Find the exact credential.",
        copy: "Try AZ900, AZ-900 or AZ 900: punctuation should not get in your way. Search also understands provider names, topics and roles. Ctrl/Cmd K returns to this box." },
      { page: "index.html", selector: ".filter-disclosure", open: true, try: 'select[name="provider"]', title: "Make the shelf smaller.",
        copy: "Use the visible Credential type selector to separate professional certifications from Applied Skills, badges and certificates. Combine it with provider, cost and status here. Every match stays visible; Reset restores the full shelf. Explore credential opens an overview; View recommended roadmap opens our suggested learning order." },
      { page: "free.html", selector: ".library-help>summary", title: "FREE gets its own shelf.",
        copy: "These routes have standing-free assessment and issuance under their dated evidence. Free lessons with paid awards, conditional waivers and cloud-runtime charges are different. This library information button also explains what FREE includes. Read it or a card's conditions before choosing." },
      { page: example, selector: ".flow-node", try: ".flow-node a", title: "Start at the top. Follow the arrows.",
        copy: "This is a real published roadmap, not a sample drawing. A linked step opens its actual lesson. The numbers are guide reading order, not exam prerequisites. Trace the route adds a short directional animation; the pause control stops decorative motion." },
      { page: example, selector: ".lesson>summary", try: ".lesson>summary", title: "One lesson at a time.",
        copy: "Open a lesson when you need it; every original explanation remains inside. After each section, close the notes and recall one idea. After a break, rebuild your last example first. Expand all notes is available for continuous reading." },
      { page: example, selector: "#flow-recall", title: "Forgot something? Repair that bit.",
        copy: "The recall checkpoint is deliberately not an exam-readiness score. If an explanation fails, return to that particular concept and try a smaller example. You do not have to restart the whole credential or collect every cloud's certification." },
      { page: "collection.html", selector: '[data-case-provider="Azure"]', demo: true, title: "Preview the Azure collection.",
        copy: "Every Azure achievement is selected in memory for this tutorial only. Cleared badge artwork fills its matching recess; unresolved artwork stays labelled rather than invented. The metal-and-velvet case cannot add, replace or verify a real achievement." },
      { page: "collection.html", selector: "[data-collection-help]", open: true, title: "Starting records are not verification.",
        copy: "The Azure preview has now gone. A new browser starts with the site owner's self-reported AZ-900 and AI-901; existing or cleared records stay yours. Clear that starting set if it is not your record, then tick Achieved only for credentials you earned. Tutorial mode locks achievement changes, imports and clears." },
      { page: "collection.html", selector: "[data-collection-backup]", open: true, title: "Keep a portable backup.",
        copy: "Records stay in this browser on this site; another browser or clearing site data will not retain them. Export JSON regularly. Imports are validated and require confirmation. Real storage failures and concurrent-tab conflicts remain visible." },
      { page: "index.html", selector: ".theme-toggle", try: ".theme-toggle", title: "Make this desk comfortable.",
        copy: "Sun and moon switch the blue glass between light and dark. The neighbouring motion control pauses decoration; system reduced motion takes precedence. Solid high-contrast fallbacks are available when transparency is unsupported or reduced." },
      { page: "index.html", selector: ".start-route", title: "One useful route is enough.",
        copy: "Start with a genuine skill gap, not an obligation to fill every case. Find a credential, check its conditions, follow its map, and keep revising. This tutorial is always available from the question-mark button." },
    ];
    const panel = dialog.querySelector(".tour-panel");
    const spotlight = dialog.querySelector(".tour-spotlight");
    const title = dialog.querySelector("#tour-title");
    const copy = dialog.querySelector("#tour-copy");
    const counter = dialog.querySelector("#tour-position");
    const back = dialog.querySelector("[data-tour-back]");
    const next = dialog.querySelector("[data-tour-next]");
    const tryButton = dialog.querySelector("[data-tour-try]");
    let index = 0;
    let target = null;
    let trigger = null;
    let frame = null;
    let temporaryDetails = [];
    function collection() { return root.CertzCollection; }
    function resetStep() {
      if (collection()) collection().setDemo(null);
      if (target) target.classList.remove("tour-highlight");
      target = null;
      temporaryDetails.forEach(([details, wasOpen]) => { details.open = wasOpen; });
      temporaryDetails = [];
    }
    function expose(element) {
      let node = element;
      while (node) {
        if (node.tagName === "DETAILS" && !node.open) {
          temporaryDetails.push([node, false]);
          node.open = true;
        }
        node = node.parentElement;
      }
    }
    function position() {
      frame = null;
      if (!dialog.open) return;
      const width = doc.documentElement.clientWidth;
      const height = root.visualViewport ? root.visualViewport.height : root.innerHeight;
      const focused = doc.activeElement;
      const anchor = target && focused && target.contains(focused) &&
        focused.matches("input,select,button,a,summary") ? focused : target;
      const box = anchor ? anchor.getBoundingClientRect() : null;
      panel.style.maxHeight = Math.max(100, height - 24) + "px";
      const panelWidth = panel.getBoundingClientRect().width;
      let left = Math.max(12, width - panelWidth - 20);
      let top = Math.max(12, height - panel.offsetHeight - 16);
      if (box) {
        const x = Math.max(8, box.left - 5);
        const y = Math.max(8, box.top - 5);
        const right = Math.min(width - 8, box.right + 5);
        const visibleBottom = Math.min(height - 8, box.bottom + 5);
        const bottom = Math.min(visibleBottom, y + height * .38);
        spotlight.hidden = right <= x || bottom <= y;
        spotlight.style.left = x + "px";
        spotlight.style.top = y + "px";
        spotlight.style.width = Math.max(0, right - x) + "px";
        spotlight.style.height = Math.max(0, visibleBottom - y) + "px";
        if (width > 900 && box.right + panelWidth + 32 < width) {
          left = box.right + 20;
          top = Math.max(12, Math.min(box.top, height - panel.offsetHeight - 16));
        } else if (bottom + panel.offsetHeight + 28 < height) top = bottom + 16;
        else if (box.top > panel.offsetHeight + 28) top = box.top - panel.offsetHeight - 16;
        else {
          const below = height - bottom - 28;
          const above = box.top - 28;
          if (below >= above) {
            panel.style.maxHeight = Math.max(100, below) + "px";
            top = bottom + 16;
          } else {
            panel.style.maxHeight = Math.max(100, above) + "px";
            top = 12;
          }
        }
      } else spotlight.hidden = true;
      top = Math.max(12, Math.min(top, height - panel.offsetHeight - 12));
      panel.style.left = left + "px";
      panel.style.top = top + "px";
    }
    function schedulePosition() {
      if (dialog.open && frame === null) frame = root.requestAnimationFrame(position);
    }
    function clearParameter() {
      const url = new URL(root.location.href);
      url.searchParams.delete("tour");
      root.history.replaceState(null, "", url);
    }
    function close(refocus = true, changeURL = true) {
      resetStep();
      if (collection()) collection().setTourActive(false);
      delete doc.body.dataset.tourActive;
      if (dialog.open) dialog.close();
      if (frame !== null) root.cancelAnimationFrame(frame);
      frame = null;
      if (changeURL) clearParameter();
      if (refocus) {
        const destination = trigger && trigger.isConnected ? trigger : doc.querySelector("[data-tour-open]");
        if (destination) destination.focus({ preventScroll: true });
      }
    }
    function showStep(number) {
      const step = steps[number];
      const destination = new URL(step.page, home);
      if (destination.origin !== root.location.origin || !destination.pathname.startsWith(home.pathname)) {
        throw new Error("Tutorial destination must stay inside this publication.");
      }
      if (destination.pathname !== root.location.pathname) {
        resetStep();
        destination.searchParams.set("tour", String(number));
        if (number === 4) destination.hash = "visual-roadmap";
        root.location.assign(destination.href);
        return;
      }
      resetStep();
      index = number;
      doc.body.dataset.tourActive = "true";
      if (collection()) collection().setTourActive(true);
      if (step.demo) {
        if (!collection()) throw new Error("Collection controls are unavailable for the tutorial preview.");
        collection().showCase("Azure");
        collection().setDemo("Azure");
      }
      target = doc.querySelector(step.selector);
      if (!target) throw new Error("Tutorial target is unavailable: " + step.selector);
      if (step.open) expose(target);
      else if (target.closest("details")) expose(target.parentElement);
      target.classList.add("tour-highlight");
      title.textContent = step.title;
      title.tabIndex = -1;
      copy.textContent = step.copy;
      counter.textContent = `${String(number + 1).padStart(2, "0")} / ${steps.length} · GUIDED TOUR`;
      dialog.querySelector(".tour-demo-note").hidden = !step.demo;
      back.disabled = number === 0;
      next.textContent = number === steps.length - 1 ? "Finish ✓" : "Next →";
      tryButton.hidden = !step.try;
      if (!dialog.open) dialog.show();
      const url = new URL(root.location.href);
      url.searchParams.set("tour", String(number));
      root.history.replaceState(null, "", url);
      target.scrollIntoView({ block: "start", behavior: "auto" });
      title.focus({ preventScroll: true });
      root.requestAnimationFrame(position);
    }
    function fail(error) {
      close(false);
      const status = doc.getElementById("preference-status");
      if (status) {
        status.hidden = false;
        status.textContent = "The tutorial could not open this step. Its demo was cleared and your real achievements were not changed. " + error.message;
      }
      root.console.error("Guided tutorial failed", error);
    }
    function go(number) {
      try {
        if (number >= steps.length) close();
        else showStep(Math.max(0, number));
      } catch (error) { fail(error); }
    }
    doc.querySelectorAll("[data-tour-open]").forEach(button => {
      button.hidden = false;
      button.addEventListener("click", () => {
        const help = button.closest(".context-help");
        trigger = help ? help.querySelector("summary") : button;
        if (help) {
          help.open = false;
          const panel = button.closest("[popover]");
          if (panel && panel.matches(":popover-open")) panel.hidePopover();
        }
        go(0);
      });
    });
    dialog.querySelectorAll("[data-tour-close]").forEach(button => button.addEventListener("click", () => close()));
    next.addEventListener("click", () => go(index + 1));
    back.addEventListener("click", () => go(index - 1));
    tryButton.addEventListener("click", () => {
      const control = doc.querySelector(steps[index].try);
      if (control && !control.disabled) {
        control.scrollIntoView({ block: "start", behavior: "auto" });
        control.focus({ preventScroll: true });
        schedulePosition();
      }
    });
    doc.addEventListener("keydown", event => {
      if (event.key === "Escape" && dialog.open && !event.defaultPrevented) {
        event.preventDefault();
        close();
      }
    });
    root.addEventListener("pagehide", () => close(false, false));
    root.addEventListener("scroll", schedulePosition, { passive: true });
    root.addEventListener("resize", schedulePosition, { passive: true });
    if (root.visualViewport) root.visualViewport.addEventListener("resize", schedulePosition, { passive: true });
    function fromURL() {
      const value = new URLSearchParams(root.location.search).get("tour");
      if (value === null) {
        if (dialog.open) close(false, false);
        return;
      }
      const parsed = parseStep(value, steps.length);
      if (parsed === null) fail(new Error("This tutorial link has an invalid step number."));
      else go(parsed);
    }
    root.addEventListener("popstate", fromURL);
    fromURL();
  }
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", initialise, { once: true });
  else initialise();
})(typeof window !== "undefined" ? window : globalThis);
