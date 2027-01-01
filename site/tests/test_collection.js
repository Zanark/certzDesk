/* Run with node --test site\tests\test_collection.js. No DOM packages or network. */
"use strict";
const {test} = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const {validate, parse, serialize, validId, KEY, LEGACY_KEY} = require("../collection.js");
const AZ = "microsoft-azure-fundamentals", GOOGLE = "google-cloud-architect";
const json = earned => JSON.stringify({schema_version:2, earned});

test("strict version 2 credential-ID backups reject directories, legacy versions and malformed input", () => {
  assert.deepEqual(Array.from(parse(serialize(new Set([AZ, GOOGLE])))), [GOOGLE, AZ]);
  for (const bad of [null, [], {schema_version:1,earned:[]}, {schema_version:2,earned:["Azure/AZ900"]},
    {schema_version:2,earned:[AZ,AZ]}, {schema_version:2,earned:[AZ],demo:true},
    {schema_version:2,earned:Array.from({length:2001}, (_,i) => "credential-"+i)}]) {
    assert.throws(() => validate(bad));
  }
  for (const id of ["../secret", "Azure\\AZ900", "https://example.org", "Azure/AZ900", "__proto__"]) {
    assert.equal(validId(id), false);
  }
  assert.throws(() => parse(" ".repeat(100001)));
});

function harness(initial = null, options = {}) {
  const listeners = {}, windowListeners = {}, nodes = [];
  function node(attrs = {}, children = []) {
    const classes = new Set((attrs.class || "").split(" "));
    const result = {
      attrs, children, hidden:false, textContent:"", checked:false, disabled:true, value:"", open:false,
      className:"", offsetWidth:100, files:[],
      classList: {contains:c => classes.has(c), toggle(c,on) {on ? classes.add(c) : classes.delete(c);},
        add:c => classes.add(c), remove:c => classes.delete(c)},
      getAttribute:name => attrs[name] ?? null,
      setAttribute(name,value) {attrs[name]=value;},
      matches(selector) {
        return selector.split(",").some(part => {
          part = part.trim();
          if (part.startsWith(".")) return classes.has(part.slice(1));
          const match = /^\[([^=\]]+)(?:="([^"]*)")?\]$/.exec(part);
          return match && Object.hasOwn(attrs, match[1]) &&
            (match[2] === undefined || attrs[match[1]] === match[2]);
        });
      },
      querySelectorAll(selector) {return children.filter(child => child.matches(selector));},
      querySelector(selector) {return this.querySelectorAll(selector)[0] || null;},
      closest(selector) {return this.matches(selector) ? this : null;},
      addEventListener() {}, scrollIntoView() {}, focus() {}, prepend(child) {nodes.push(child);},
    };
    nodes.push(result);
    return result;
  }
  const azure = node({"data-pin-id":AZ,"data-pin-directory":"Azure/AZ900"}, [node({class:"pin-state"})]);
  const google = node({"data-pin-id":GOOGLE,"data-pin-directory":"GoogleCloud/Architect"}, [node({class:"pin-state"})]);
  const azToggle = node({"data-award-toggle":AZ}), gToggle = node({"data-award-toggle":GOOGLE});
  const warning = node({"data-collection-warning":""}), demo = node({"data-collection-demo":""});
  const lock = node({"data-collection-lock":""}), total = node({"data-collection-total":""});
  const status = node({"data-collection-status":""});
  const summary = node({}), count = node({"data-case-count":""}), completion = node({class:"case-completion"});
  const box = node({"data-case-provider":"Azure"}, [azure,count,completion]);
  box.querySelector = s => s === "summary" ? summary : box.querySelectorAll(s)[0] || null;
  const main = node(options.study ? {class:"collection-main","data-collection-mode":"study"} : {class:"collection-main"});
  if (options.study) node({class:"collection-tools"});
  const document = {readyState:options.loading ? "loading" : "complete", body:main,
    querySelectorAll:selector => nodes.filter(n => n.matches(selector)),
    querySelector:selector => selector === "main" ? main : nodes.find(n => n.matches(selector)) || null,
    createElement:() => node({}),
    addEventListener(name,fn) {
      const previous = listeners[name];
      listeners[name] = previous ? async event => {await previous(event); return fn(event);} : fn;
    }};
  const shared = options.shared || {stored:initial,legacy:options.legacy ?? null};
  let blocked = options.blocked || false;
  let reads = 0, writes = 0, confirms = 0, confirmation = true;
  const exports = [], revoked = [], blobs = [];
  document.createElement = () => {
    const link = node({});
    link.click = () => exports.push(link.download);
    link.remove = () => {};
    return link;
  };
  main.append = () => {};
  const window = {document, CertzCollectionCatalogue:Object.hasOwn(options,"catalogue") ? options.catalogue : [AZ,GOOGLE],
    CertzCollectionStartingEarned:options.starting,
    navigator:options.unsupported ? {} : {locks:options.locks || {
      request:async (name,settings,fn) => fn({name,mode:"exclusive"})}},
    AbortController,
    localStorage: {
      getItem(key) {
        reads++;
        if (blocked) throw Error("blocked");
        if (options.verifyFailure && writes && key === KEY) return "{unverified";
        return key === LEGACY_KEY ? shared.legacy ?? null : shared.stored;
      },
      setItem(key,value) {if (blocked) throw Error("blocked"); assert.equal(key,KEY); shared.stored=value; writes++;}},
    addEventListener(name,fn) {windowListeners[name]=fn;},
    confirm() {confirms++;return confirmation;}, setTimeout(fn,delay) {if (delay===1000) fn();return 1;},clearTimeout() {},
    Blob:function(parts) {blobs.push(parts.join(""));},
    URL:{createObjectURL:() => "blob:local-test", revokeObjectURL:value => revoked.push(value)}};
  if (options.lockGetterThrows) {
    Object.defineProperty(window.navigator,"locks",{get() {throw Error("capability denied");}});
  }
  vm.runInNewContext(fs.readFileSync(path.join(__dirname,"../collection.js"),"utf8"), {window});
  return {window,listeners,windowListeners,azure,google,azToggle,gToggle,warning,demo,lock,total,status,main,box,count,
    node,exports,revoked,blobs,get stored() {return shared.stored;},get reads() {return reads;},get writes() {return writes;},get confirms() {return confirms;},
    get legacy() {return shared.legacy;},confirm(value) {confirmation=value;},block(value) {blocked=value;},external(value) {shared.stored=value;}};
}

test("study cases do not initialize achievement storage even with a stray award control", () => {
  const h = harness(json([AZ]), {study:true});
  assert.equal(h.reads,0);
  assert.equal(h.writes,0);
  assert.equal(h.azToggle.disabled,true);
  assert.equal(h.listeners.click,undefined);
  assert.equal(h.stored,json([AZ]));
});

test("empty default; explicit credential awards synchronize duplicate cards without touching other awards", async () => {
  const h = harness();
  assert.equal(h.azToggle.disabled,false);
  assert.equal(h.azToggle.checked,false);
  assert.equal(h.writes,0);
  const duplicate = h.node({"data-award-toggle":AZ});
  h.azToggle.checked = true;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.writes,1);
  assert.equal(duplicate.checked,true);
  assert.equal(h.gToggle.checked,false);
  assert.equal(h.azure.classList.contains("pin-earned"),true);
  assert.deepEqual(JSON.parse(h.stored), {schema_version:2,earned:[AZ]});
});

test("owner starting pair is read-only until a real change, and absent-storage changes preserve the other IDs", async () => {
  const ai = "microsoft-azure-ai-fundamentals";
  const options = {catalogue:[AZ,ai,GOOGLE], starting:[AZ,ai]};
  const h = harness(null, options);
  assert.equal(h.azToggle.checked,true);
  assert.equal(h.gToggle.checked,false);
  assert.equal(h.writes,0);
  await h.listeners.click({target:h.node({"data-collection-action":"export"})});
  assert.deepEqual(JSON.parse(h.blobs[0]).earned,[ai,AZ]);
  h.gToggle.checked = true;
  await h.listeners.change({target:h.gToggle});
  assert.deepEqual(JSON.parse(h.stored).earned,[GOOGLE,ai,AZ]);
  const remove = harness(null,options);
  remove.azToggle.checked = false;
  await remove.listeners.change({target:remove.azToggle});
  assert.deepEqual(JSON.parse(remove.stored).earned,[ai]);
});

test("starting pair never overwrites existing, explicitly empty, corrupt or legacy records", async () => {
  const ai = "microsoft-azure-ai-fundamentals";
  const options = {catalogue:[AZ,ai,GOOGLE], starting:[AZ,ai]};
  for (const raw of [json([]),json([GOOGLE]),"{broken"]) {
    const h = harness(raw,options);
    assert.equal(h.azToggle.checked,false);
    assert.equal(h.gToggle.checked,raw === json([GOOGLE]));
    assert.equal(h.stored,raw);
    assert.equal(h.writes,0);
  }
  const legacy = harness(null,{...options,legacy:'{"schema_version":1,"earned":["Azure/AZ900"]}'});
  assert.equal(legacy.azToggle.checked,false);
  assert.equal(legacy.azToggle.disabled,true);
  assert.equal(legacy.writes,0);
  const cleared = harness(null,options);
  await cleared.listeners.click({target:cleared.node({"data-collection-action":"clear"})});
  assert.deepEqual(JSON.parse(cleared.stored).earned,[]);
  cleared.windowListeners.pageshow({persisted:true});
  assert.equal(cleared.azToggle.checked,false);
});

test("unknown, duplicate or malformed starting IDs disable writes without replacing real records", () => {
  for (const starting of [["not-reviewed"],[AZ,AZ],null,{}]) {
    const h = harness(json([GOOGLE]),{starting});
    assert.equal(h.azToggle.disabled,true);
    assert.match(h.warning.textContent,/Starting collection is invalid/);
    assert.equal(h.stored,json([GOOGLE]));
    assert.equal(h.writes,0);
  }
});

test("shared-guide predecessor and successor are independent achievements", async () => {
  const ids = ["az204-retired","ai200-current","ai102-retired","ai103-current"];
  const h = harness(null,{catalogue:[AZ,GOOGLE,...ids]});
  const toggles = ids.map(id => h.node({"data-award-toggle":id}));
  const pins = ids.map((id,i) => h.node({"data-pin-id":id,"data-pin-directory":i<2 ? "Azure/AZ204" : "Azure/AI102"}));
  for (const index of [0,2]) {
    toggles[index].checked = true;
    await h.listeners.change({target:toggles[index]});
  }
  assert.deepEqual(JSON.parse(h.stored).earned,["ai102-retired","az204-retired"]);
  assert.deepEqual(pins.map(pin => pin.classList.contains("pin-earned")),[true,false,true,false]);
  assert.deepEqual(toggles.map(toggle => toggle.checked),[true,false,true,false]);
});

test("all sixteen Azure tutorial pins survive initial pageshow without persistence or checkbox changes", () => {
  const extra = Array.from({length:15},(_,i) => "azure-demo-"+i);
  const h = harness(json([GOOGLE]),{loading:true,catalogue:[AZ,GOOGLE,...extra]});
  const pins = extra.map((id,i) => h.node({"data-pin-id":id,"data-pin-directory":"Azure/Guide"+i}));
  const toggles = extra.map(id => h.node({"data-award-toggle":id}));
  h.box.children.push(...pins);
  h.listeners.DOMContentLoaded();
  h.window.CertzCollection.setTourActive(true);
  h.window.CertzCollection.setDemo("Azure");
  h.windowListeners.pageshow({persisted:false});
  assert.equal([h.azure,...pins].every(pin => pin.classList.contains("pin-earned")),true);
  assert.equal(h.count.textContent,"16 / 16");
  assert.equal(h.google.classList.contains("pin-earned"),false);
  assert.equal([h.azToggle,...toggles].every(toggle => !toggle.checked && toggle.disabled),true);
  assert.equal(h.gToggle.checked,true);
  assert.equal(h.demo.hidden,false);
  assert.equal(h.writes,0);
  assert.equal(h.main.classList.contains("collection-demo-active"),true);
  h.windowListeners.storage({key:KEY});
  assert.equal([h.azure,...pins].every(pin => pin.classList.contains("pin-earned")),true);
  assert.equal(h.count.textContent,"16 / 16");
});

test("demo exit/Escape/pagehide restore real pins and remove stale read-only labels", async () => {
  const h = harness(json([GOOGLE]));
  h.window.CertzCollection.setDemo("Azure");
  h.azToggle.checked = true;
  await h.listeners.change({target:h.azToggle});
  assert.match(h.warning.textContent,/read-only/);
  h.listeners.keydown({key:"Escape"});
  assert.equal(h.warning.hidden,true);
  assert.equal(h.lock.hidden,true);
  assert.equal(h.demo.hidden,true);
  assert.equal(h.azure.classList.contains("pin-earned"),false);
  assert.equal(h.google.classList.contains("pin-earned"),true);
  assert.equal(h.azToggle.disabled,false);
  assert.doesNotMatch(h.status.textContent,/read-only/);
  h.window.CertzCollection.setTourActive(true);
  h.window.CertzCollection.setDemo("Azure");
  h.window.CertzCollection.setDemo(null);
  assert.equal(h.lock.hidden,false);
  assert.equal(h.azToggle.disabled,true);
  h.window.CertzCollection.setTourActive(false);
  assert.equal(h.lock.hidden,true);
  assert.equal(h.azToggle.disabled,false);
  h.window.CertzCollection.setDemo("Azure");
  h.windowListeners.pagehide();
  assert.equal(h.demo.hidden,true);
  assert.equal(h.lock.hidden,true);
  assert.equal(h.writes,0);
});

test("legacy directory data is visibly rejected, retained, and never awarded to successors", async () => {
  const legacy = '{"schema_version":1,"earned":["Azure/AZ204","Azure/AI102"]}';
  const h = harness(null,{legacy});
  assert.equal(h.azToggle.disabled,true);
  assert.match(h.warning.textContent,/Legacy directory-based.*No achievements were migrated/);
  assert.equal(h.writes,0);
  const input = h.node({"data-collection-import":""});
  input.files = [{size:legacy.length,text:async () => legacy}];
  await h.listeners.change({target:input});
  assert.equal(h.confirms,0);
  assert.equal(h.writes,0);
  assert.match(h.warning.textContent,/cannot be migrated/);
  await h.listeners.click({target:h.node({"data-collection-action":"clear"})});
  assert.deepEqual(JSON.parse(h.stored),{schema_version:2,earned:[]});
  assert.equal(h.legacy,legacy);
  assert.equal(h.azToggle.disabled,false);
});

test("blocked/corrupt state warns; failed writes roll back; clear/import require confirmation", async () => {
  for (const h of [harness("{broken"),harness(null,{blocked:true})]) {
    assert.equal(h.warning.hidden,false);
    h.azToggle.checked = true;
    await h.listeners.change({target:h.azToggle});
    assert.equal(h.azToggle.checked,false);
    assert.equal(h.writes,0);
    const clear = h.node({"data-collection-action":"clear"});
    h.confirm(false);
    await h.listeners.click({target:clear});
    assert.equal(h.writes,0);
    h.confirm(true);h.block(false);
    await h.listeners.click({target:clear});
    assert.equal(h.writes,1);
    assert.equal(h.warning.hidden,true);
  }
  const h = harness();
  h.block(true);h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.azToggle.checked,false);
  assert.match(h.warning.textContent,/NOT saved/);
  await h.listeners.click({target:h.node({"data-collection-action":"export"})});
  assert.deepEqual(JSON.parse(h.blobs[0]).earned,[]);
  h.block(false);
  const input = h.node({"data-collection-import":""});
  input.files = [{size:70,text:async () => json([GOOGLE])}];
  h.confirm(false);await h.listeners.change({target:input});
  assert.equal(h.writes,0);
  h.confirm(true);await h.listeners.change({target:input});
  assert.equal(h.writes,1);
  assert.equal(h.gToggle.checked,true);
});

test("safe export uses real IDs during demo and releases object URLs", async () => {
  const h = harness(json([GOOGLE]));
  h.window.CertzCollection.setDemo("Azure");
  await h.listeners.click({target:h.node({"data-collection-action":"export"})});
  assert.deepEqual(h.exports,["certzdesk-collection-v2.json"]);
  assert.deepEqual(h.revoked,["blob:local-test"]);
  assert.deepEqual(JSON.parse(h.blobs[0]),{schema_version:2,earned:[GOOGLE]});
  assert.equal(h.writes,0);
});

test("global catalogue admits off-page credentials but rejects missing/invalid/unknown IDs", async () => {
  for (const catalogue of [null,[],[AZ,AZ],["Azure/AZ900"]]) {
    const h = harness(null,{catalogue});
    assert.equal(h.azToggle.disabled,true);
    assert.match(h.warning.textContent,/catalogue.*missing or invalid/);
  }
  const h = harness(json(["aws-architect"]),{catalogue:[AZ,GOOGLE,"aws-architect"]});
  h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  assert.deepEqual(JSON.parse(h.stored).earned,["aws-architect",AZ]);
  const unknown = harness(json(["not-reviewed"]));
  assert.equal(unknown.azToggle.disabled,true);
  assert.match(unknown.warning.textContent,/unknown achievement/);
});

test("stale independent deltas merge; same-credential conflicts reject; exports and persisted pageshow refresh", async () => {
  const h = harness();
  h.external(json([GOOGLE]));
  h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.writes,1);
  assert.equal(h.gToggle.checked,true);
  assert.deepEqual(JSON.parse(h.stored).earned,[GOOGLE,AZ]);
  h.external(json([GOOGLE]));
  h.azToggle.checked=false;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.writes,1);
  assert.match(h.warning.textContent,/credential changed in another page.*NOT saved/);
  h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.writes,2);
  h.external(json([]));
  await h.listeners.click({target:h.node({"data-collection-action":"export"})});
  assert.deepEqual(JSON.parse(h.blobs[0]).earned,[]);
  h.window.CertzCollection.setDemo("Azure");
  h.external(json([GOOGLE]));
  h.windowListeners.pageshow({persisted:true});
  assert.equal(h.demo.hidden,true);
  assert.equal(h.gToggle.checked,true);
  h.external("{corrupt");h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.writes,2);
  assert.match(h.warning.textContent,/blocked, full, or invalid/);
});

test("tour and demo independently lock mutations through hydration/storage; safe export remains usable", async () => {
  const early = harness(null,{loading:true});
  early.window.CertzCollection.setTourActive(true);
  early.listeners.DOMContentLoaded();
  assert.equal(early.azToggle.disabled,true);
  early.window.CertzCollection.setTourActive(false);
  assert.equal(early.azToggle.disabled,false);
  const h = harness();
  const input = h.node({"data-collection-import":""});
  input.files=[{size:70,text:async () => json([GOOGLE])}];
  const clear=h.node({"data-collection-action":"clear"});
  h.window.CertzCollection.setTourActive(true);
  h.window.CertzCollection.setDemo("Azure");
  h.window.CertzCollection.setDemo(null);
  h.windowListeners.storage({key:KEY});
  assert.equal(h.azToggle.disabled,true);
  assert.equal(input.disabled,true);
  assert.equal(clear.disabled,true);
  h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  await h.listeners.change({target:input});
  await h.listeners.click({target:clear});
  assert.equal(h.writes,0);
  assert.equal(h.confirms,0);
  await h.listeners.click({target:h.node({"data-collection-action":"export"})});
  assert.equal(h.exports.length,1);
  h.window.CertzCollection.setTourActive(false);
  h.window.CertzCollection.setDemo("Azure");
  assert.equal(h.azToggle.disabled,true);
  h.window.CertzCollection.setDemo(null);
  assert.equal(h.azToggle.disabled,false);
});

test("a demo beginning during asynchronous import cannot be cleared or persisted by that import", async () => {
  const h = harness();
  let release;
  const input = h.node({"data-collection-import":""});
  input.files=[{size:70,text:() => new Promise(resolve => {release=resolve;})}];
  const importing = h.listeners.change({target:input});
  h.window.CertzCollection.setDemo("Azure");
  release(json([GOOGLE]));
  await importing;
  assert.equal(h.writes,0);
  assert.equal(h.confirms,0);
  assert.equal(h.demo.hidden,false);
  assert.equal(h.azure.classList.contains("pin-earned"),true);
  assert.match(h.warning.textContent,/read-only/);
  const corrupt = harness("{broken");
  corrupt.window.CertzCollection.setDemo("Azure");
  corrupt.azToggle.checked=true;
  await corrupt.listeners.change({target:corrupt.azToggle});
  corrupt.window.CertzCollection.setDemo(null);
  assert.equal(corrupt.azToggle.disabled,true);
  assert.equal(corrupt.warning.hidden,false);
  assert.match(corrupt.warning.textContent,/storage is recovered/);
});

test("simultaneous independent contexts serialize fresh credential deltas without lost updates", async () => {
  const shared={stored:null,legacy:null};
  let tail=Promise.resolve();
  const locks={request(name,settings,fn) {
    assert.equal(settings.mode,"exclusive");
    const operation=tail.then(()=>fn({mode:"exclusive",name}));
    tail=operation.catch(()=>{});
    return operation;
  }};
  const a=harness(null,{shared,locks}),b=harness(null,{shared,locks});
  a.azToggle.checked=true;b.gToggle.checked=true;
  const first=a.listeners.change({target:a.azToggle});
  const second=b.listeners.change({target:b.gToggle});
  assert.doesNotMatch(a.status.textContent,/Saved on/);
  assert.doesNotMatch(b.status.textContent,/Saved on/);
  await Promise.all([first,second]);
  assert.deepEqual(JSON.parse(shared.stored),{schema_version:2,earned:[GOOGLE,AZ]});
  assert.equal(a.writes+b.writes,2);
  assert.match(a.status.textContent,/Saved on this browser/);
  assert.match(b.status.textContent,/Saved on this browser/);
});

test("protected replacements validate snapshot revision and a queued mutation rechecks tutorial lock", async () => {
  let grant;
  const locks={request:(name,settings,fn)=>new Promise(resolve=>{
    grant=()=>resolve(fn({mode:"exclusive",name}));
  })};
  const h=harness(null,{locks});
  const clearing=h.listeners.click({target:h.node({"data-collection-action":"clear"})});
  h.external(json([GOOGLE]));
  grant();await clearing;
  assert.equal(h.writes,0);
  assert.deepEqual(JSON.parse(h.stored).earned,[GOOGLE]);
  assert.match(h.warning.textContent,/replacement was NOT saved/);
  h.azToggle.checked=true;
  const pending=h.listeners.change({target:h.azToggle});
  h.window.CertzCollection.setDemo("Azure");
  grant();await pending;
  assert.equal(h.writes,0);
  assert.match(h.warning.textContent,/Tutorial is read-only/);
  assert.equal(h.demo.hidden,false);
});

test("absent/denied exclusive locks disable mutation without fallback, while safe export remains available", async () => {
  const unsupported=harness(json([GOOGLE]),{unsupported:true});
  assert.equal(unsupported.azToggle.disabled,true);
  assert.match(unsupported.warning.textContent,/Web Locks.*unavailable/);
  await unsupported.listeners.click({target:unsupported.node({"data-collection-action":"export"})});
  assert.deepEqual(JSON.parse(unsupported.blobs[0]).earned,[GOOGLE]);
  const getterDenied=harness(null,{lockGetterThrows:true});
  assert.equal(getterDenied.azToggle.disabled,true);
  assert.match(getterDenied.warning.textContent,/Web Locks.*unavailable/);
  for (const locks of [
    {request:async()=>{throw Error("denied");}},
    {request:async(name,settings,fn)=>fn({mode:"shared",name})},
  ]) {
    const h=harness(null,{locks});
    h.azToggle.checked=true;
    await h.listeners.change({target:h.azToggle});
    assert.equal(h.writes,0);
    assert.equal(h.azToggle.disabled,true);
    assert.match(h.warning.textContent,/protection was denied or timed out/);
    assert.doesNotMatch(h.status.textContent,/Saved on/);
    h.windowListeners.storage({key:KEY});
    assert.equal(h.warning.hidden,false);
    assert.match(h.warning.textContent,/protection was denied or timed out/);
    assert.equal(h.azToggle.disabled,true);
  }
});

test("failed read-back never announces success or falsely claims a completed write was unchanged", async () => {
  const h=harness(null,{verifyFailure:true});
  h.azToggle.checked=true;
  await h.listeners.change({target:h.azToggle});
  assert.equal(h.writes,1);
  assert.deepEqual(JSON.parse(h.stored).earned,[AZ]);
  assert.match(h.warning.textContent,/write could not be verified.*may have reached/);
  assert.doesNotMatch(h.status.textContent,/Saved on/);
  assert.equal(h.azToggle.disabled,true);
});
