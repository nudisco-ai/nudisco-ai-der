'use strict';

// Run the reviewed, checked-in inline script. These are deliberately small DOM
// and observer doubles, not a browser or a sandbox for arbitrary source.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '../examples/interactive-history/index.html'), 'utf8');
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi)];
assert.equal(scripts.length, 1);
assert.equal(scripts[0][1].trim(), '');
const markup = html.replace(scripts[0][0], '');
const ids = [...markup.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
assert.equal(new Set(ids).size, ids.length, 'static IDs must be unique');

class Events {
  constructor() { this.listeners = new Map(); }
  addEventListener(type, callback) {
    if (!this.listeners.has(type)) this.listeners.set(type, []);
    this.listeners.get(type).push(callback);
  }
  fire(type, target = this) {
    for (const callback of this.listeners.get(type) || []) callback({type, target, currentTarget:this});
  }
}

function fixture({observer = true} = {}) {
  const document = new Events();
  const window = new Events();
  document.hidden = false;
  document.activeElement = null;
  window.innerHeight = 800;
  window.scrollY = 0;
  let selection = null, focusCalls = 0;
  const frames = new Map(); let nextFrame = 0;
  const observers = [];
  window.getSelection = () => selection;
  window.requestAnimationFrame = callback => { const id = ++nextFrame; frames.set(id, callback); return id; };
  window.cancelAnimationFrame = id => frames.delete(id);
  window.scrollTo = window.scrollBy = () => assert.fail('ordinary history code must not request scrolling');
  window.location = Object.freeze({hash:''});
  window.history = Object.freeze({pushState:() => assert.fail('unexpected navigation'), replaceState:() => assert.fail('unexpected navigation')});

  class Element extends Events {
    constructor(tag = 'div') {
      super(); this.tagName = tag.toUpperCase(); this.children = []; this.parentElement = null;
      this.dataset = Object.create(null); this.attributes = Object.create(null); this.style = {};
      this.className = ''; this.value = ''; this.open = false; this.hidden = false;
      this._text = ''; this.rect = null;
      this.classList = {
        add: value => { this.className = [...new Set([...this.className.split(/\s+/).filter(Boolean),value])].join(' '); },
        remove: value => { this.className = this.className.split(/\s+/).filter(part => part !== value).join(' '); },
        contains: value => this.className.split(/\s+/).includes(value),
      };
    }
    set textContent(value) { this._text = String(value); this.replaceChildren(); }
    get textContent() { return this._text + this.children.map(child => child.textContent).join(''); }
    setAttribute(name, value) { this.attributes[name] = String(value); }
    append(...nodes) { for (const node of nodes) { assert.ok(node instanceof Element); node.parentElement = this; this.children.push(node); } }
    replaceChildren(...nodes) { for (const child of this.children) child.parentElement = null; this.children = []; this.append(...nodes); }
    contains(node) { return Boolean(node && (node === this || this.children.some(child => child.contains(node)))); }
    matches(selector) {
      const attr = selector.match(/^\[data-([a-z-]+)(?:="([^"]+)")?\]$/);
      if (attr) {
        const key = attr[1].replace(/-([a-z])/g, (_,ch) => ch.toUpperCase());
        return Object.prototype.hasOwnProperty.call(this.dataset,key) && (attr[2] === undefined || this.dataset[key] === attr[2]);
      }
      return this.tagName === selector.toUpperCase();
    }
    closest(selector) { let node = this; while (node) { if (node.matches(selector)) return node; node = node.parentElement; } return null; }
    querySelectorAll(selector) { const all = []; for (const child of this.children) { if (child.matches(selector)) all.push(child); all.push(...child.querySelectorAll(selector)); } return all; }
    querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
    getBoundingClientRect() {
      if (this.rect) return {...this.rect};
      const top = this.dataset.stage === undefined ? 0 : 650 + Number(this.dataset.stage) * 900 - window.scrollY;
      const height = this.style.height ? parseFloat(this.style.height) : 820;
      return {top,bottom:top+height,height,width:960,left:0,right:960};
    }
    focus(options) { assert.equal(options?.preventScroll,true); document.activeElement = this; focusCalls += 1; }
  }
  const elements = new Map(ids.map(id => [id,new Element()]));
  document.getElementById = id => { assert.ok(elements.has(id), `missing real fixture id: ${id}`); return elements.get(id); };
  document.createElement = tag => new Element(tag);
  if (observer) window.IntersectionObserver = class {
    constructor(callback, options) { this.callback = callback; this.options = options; this.nodes = new Set(); this.disconnected = false; observers.push(this); }
    observe(node) { this.nodes.add(node); }
    disconnect() { this.nodes.clear(); this.disconnected = true; }
  };
  vm.runInNewContext(scripts[0][2], {window,document}, {filename:'interactive-history/index.html',timeout:1000});
  const root = elements.get('history');
  const page = {
    document,window,elements,root,observers,frames,
    snapshot: () => JSON.parse(JSON.stringify(window.nudiscoInteractiveHistoryDemo.snapshot())),
    stage: index => root.children.find(node => Number(node.dataset.stage) === index),
    bodyState: index => page.snapshot().stages.find(stage => stage.index === index),
    focusCalls: () => focusCalls,
    select: value => { selection = value; },
    advance: () => elements.get('continue').fire('click'),
    reset: () => elements.get('reset').fire('click'),
    click: node => { assert.ok(node, 'test target must exist'); root.fire('click',node); },
    input: (node,value) => { assert.ok(node); node.value = value; root.fire('input',node); },
    change: (node,value) => { assert.ok(node); node.value = value; root.fire('change',node); },
    toggle: (node,open) => { assert.ok(node); node.open = open; root.fire('toggle',node); },
    observe: (index,intersecting) => { const node = page.stage(index); assert.ok(node); observers.at(-1).callback([{target:node,isIntersecting:intersecting}]); },
    flush: () => { const pending = [...frames.entries()]; frames.clear(); for (const [,callback] of pending) callback(); },
    show: index => {
      const node = page.stage(index); assert.ok(node); node.rect = {top:0,bottom:820,height:820,width:960};
      if (observer) page.observe(index,true); else { window.fire('scroll'); page.flush(); }
      return node;
    },
    hide: index => {
      const node = page.stage(index); assert.ok(node); node.rect = {top:4000,bottom:4820,height:820,width:960};
      if (observer) page.observe(index,false); else { window.fire('scroll'); page.flush(); }
      return node;
    },
  };
  return page;
}

const cases = {
  cumulative_losses() {
    const page = fixture(), first = page.bodyState(0);
    assert.deepEqual(first.shown,['river','window','night']);
    let previous = page.snapshot();
    for (let n = 0; n < 14 && previous.latest !== null; n += 1) {
      const latest = previous.stages.find(stage => stage.index === previous.latest);
      page.advance();
      const current = page.snapshot();
      assert.equal(current.losses.length,previous.losses.length+1);
      const [removed,at] = current.losses.at(-1);
      assert.ok(latest.candidates.includes(removed)); assert.equal(at,current.count-1);
      assert.deepEqual(page.bodyState(0).parts,first.parts,'later losses must not rewrite the first stage');
      assert.deepEqual(page.bodyState(0).shown,first.shown);
      for (const stage of current.stages) {
        for (const [key,missingAt] of current.losses) if (missingAt <= stage.index) {
          assert.ok(!stage.candidates.includes(key));
          if (key.startsWith('post:')) assert.ok(!stage.shown.includes(key.slice(5)));
          else assert.ok(!stage.parts.includes(key));
        }
      }
      previous = current;
    }
    assert.equal(page.snapshot().latest,null);
    assert.ok(!page.snapshot().losses.some(([key]) => key === 'continue'));
    const visible = fixture(), resting = fixture();
    for (let i = 0; i < 8; i += 1) {
      for (const stage of resting.snapshot().stages) resting.hide(stage.index);
      visible.advance(); resting.advance();
      assert.deepEqual(resting.snapshot().losses,visible.snapshot().losses,
        'removal candidates must depend on saved logical state, not mounted DOM');
    }
  },
  independent_state() {
    const page = fixture();
    const zero = page.show(0);
    page.input(zero.querySelector('[data-action="search"]'),'river');
    page.advance();
    assert.equal(page.bodyState(1).query,'river');
    page.input(zero.querySelector('[data-action="search"]'),'night');
    page.change(zero.querySelector('[data-action="sort"]'),'reverse');
    assert.equal(page.bodyState(0).query,'night'); assert.equal(page.bodyState(1).query,'river');
    page.click(zero.querySelector('[data-action="continue"]'));
    assert.equal(page.bodyState(2).query,'river','old Continue derives from latest stage');
    assert.equal(page.bodyState(2).order,'original');
    // Reach a stage with a removed record and surviving search, then verify
    // the event handler cannot resurrect it by querying or changing order.
    const second = fixture(); let checked = false;
    for (let n = 0; n < 14 && second.snapshot().latest !== null; n += 1) {
      second.advance(); const snap = second.snapshot();
      if (snap.latest === null) break;
      const stage = snap.stages.find(s => s.index === snap.latest);
      const removed = snap.losses.find(([key]) => key.startsWith('post:'));
      if (removed && stage.parts.includes('search')) {
        const node = second.show(stage.index);
        second.input(node.querySelector('[data-action="search"]'),removed[0].slice(5));
        assert.ok(!second.bodyState(stage.index).shown.includes(removed[0].slice(5)));
        second.input(node.querySelector('[data-action="search"]'),'');
        const more = node.querySelector('[data-action="more"]'); if (more) second.click(more);
        assert.ok(!second.bodyState(stage.index).shown.includes(removed[0].slice(5)));
        checked = true; break;
      }
    }
    assert.ok(checked,'seeded trace must exercise removed-record search');
  },
  remount_state() {
    const page = fixture(), zero = page.show(0);
    page.click(zero.querySelector('[data-action="more"]'));
    page.change(zero.querySelector('[data-action="sort"]'),'reverse');
    page.toggle(zero.querySelector('[data-expand="moon"]'),true);
    page.toggle(zero.querySelector('[data-expand="about"]'),true);
    const before = page.bodyState(0);
    page.hide(0);
    assert.equal(page.bodyState(0).mounted,false);
    assert.equal(zero.style.height,'820px');
    assert.equal(zero.children.length,1);
    page.click(zero.querySelector('[data-action="open"]'));
    const after = page.bodyState(0);
    assert.equal(after.mounted,true); assert.equal(zero.style.height,'');
    for (const key of ['query','kind','order','ids','shown','openIds','aboutOpen']) assert.deepEqual(after[key],before[key]);
    assert.equal(zero.querySelector('[data-action="sort"]').value,'reverse');
    assert.equal(zero.querySelector('[data-expand="moon"]').open,true);
    assert.equal(zero.querySelector('[data-expand="about"]').open,true);
    assert.equal(page.document.activeElement.dataset.role,'heading');
    assert.equal(page.focusCalls(),1,'explicit reopening alone requests focus');
  },
  focus_and_selection() {
    const page = fixture(), zero = page.show(0), input = zero.querySelector('[data-action="search"]');
    page.document.activeElement = input; page.hide(0);
    assert.equal(page.bodyState(0).mounted,true);
    page.document.activeElement = null; page.root.fire('focusout',input); page.flush();
    assert.equal(page.bodyState(0).mounted,false,'focus release must reconsider without another intersection callback');
    page.show(0); const details = zero.querySelector('[data-expand="river"]');
    page.select({isCollapsed:false,anchorNode:details,focusNode:details,rangeCount:1,
      getRangeAt:() => ({intersectsNode:node => node.contains(details)})}); page.hide(0);
    assert.equal(page.bodyState(0).mounted,true);
    page.select(null); page.document.fire('selectionchange'); page.flush();
    assert.equal(page.bodyState(0).mounted,false);
    const spanning = fixture(); for (let i = 0; i < 3; i += 1) spanning.advance();
    for (let i = 0; i < 4; i += 1) spanning.show(i);
    const anchor = spanning.stage(0).querySelector('[data-role="heading"]');
    const focus = spanning.stage(2).querySelector('[data-role="heading"]');
    assert.ok(!spanning.stage(1).contains(anchor) && !spanning.stage(1).contains(focus));
    const inspected = new Set();
    spanning.select({isCollapsed:false,anchorNode:anchor,focusNode:focus,rangeCount:1,
      getRangeAt:index => { assert.equal(index,0); return {intersectsNode:node => {
        const id = Number(node.dataset.stage); inspected.add(id); return id >= 0 && id <= 2;
      }}; }});
    for (let i = 0; i < 4; i += 1) spanning.hide(i);
    for (let i = 0; i < 3; i += 1) assert.equal(spanning.bodyState(i).mounted,true,
      'all intersected stages must remain mounted, including the middle stage');
    assert.ok(inspected.has(1),'the real script must inspect range intersection for the middle stage');
    assert.equal(spanning.bodyState(3).mounted,false,'an inspected nonintersecting stage can rest');
    spanning.select(null); spanning.document.fire('selectionchange'); spanning.flush();
    for (let i = 0; i < 3; i += 1) assert.equal(spanning.bodyState(i).mounted,false);
    spanning.show(1);
    spanning.select({isCollapsed:false,anchorNode:anchor,focusNode:focus});
    spanning.hide(1); assert.equal(spanning.bodyState(1).mounted,true,'missing range API conservatively retains content');
    spanning.select({isCollapsed:false,rangeCount:1,getRangeAt:() => { throw Error('unavailable range'); }});
    spanning.hide(1); assert.equal(spanning.bodyState(1).mounted,true,'range-inspection errors conservatively retain content');
  },
  blank_continuations() {
    const page = fixture();
    for (let i = 0; i < 30 && page.snapshot().latest !== null; i += 1) page.advance();
    const exhausted = page.snapshot(); assert.equal(exhausted.latest,null);
    assert.ok(exhausted.losses.filter(([key]) => key.startsWith('post:')).length < exhausted.sourceRecords,
      'zero display candidates may coexist with hidden surviving source records');
    const observed = page.observers.at(-1).nodes.size;
    for (let i = 0; i < 90; i += 1) page.click(page.root.children.at(-1).querySelector('[data-action="continue"]'));
    const end = page.snapshot();
    assert.equal(end.count,exhausted.count+90); assert.equal(end.blankCount,exhausted.blankCount+90);
    assert.equal(end.stages.length,exhausted.stages.length); assert.equal(end.sourceRecords,6);
    assert.equal(page.observers.at(-1).nodes.size,observed);
    assert.deepEqual(end.losses,exhausted.losses);
    for (const node of page.root.children.filter(node => node.classList.contains('blank'))) {
      assert.equal(node.children.length,1); assert.equal(node.children[0].tagName,'BUTTON');
      assert.equal(node.children[0].textContent,'continue.');
    }
  },
  fallback_reset_print() {
    const page = fixture({observer:false});
    page.hide(0); assert.equal(page.bodyState(0).mounted,false);
    page.document.hidden = true; page.show(0); assert.equal(page.bodyState(0).mounted,false);
    page.document.hidden = false; page.document.fire('visibilitychange'); page.flush();
    assert.equal(page.bodyState(0).mounted,true);
    page.hide(0); page.window.fire('beforeprint'); assert.equal(page.bodyState(0).mounted,true);
    page.window.fire('afterprint'); page.flush(); assert.equal(page.bodyState(0).mounted,false);
    page.advance(); page.advance(); page.reset();
    assert.equal(page.snapshot().count,1); assert.deepEqual(page.snapshot().losses,[]);
    assert.equal(page.root.children.length,1); assert.equal(page.frames.size,0);
    const observed = fixture(); const oldObserver = observed.observers[0]; observed.advance(); observed.reset();
    assert.equal(oldObserver.disconnected,true); assert.equal(oldObserver.nodes.size,0);
    assert.equal(observed.observers.at(-1).nodes.size,1);
  },
  snapshot_and_navigation() {
    const page = fixture(); const saved = page.snapshot(), external = page.window.nudiscoInteractiveHistoryDemo.snapshot();
    external.stages[0].ids.push('fabricated'); external.stages[0].openIds.push('fabricated'); external.losses.push(['title',0]);
    assert.deepEqual(page.snapshot(),saved);
    const button = page.elements.get('continue'); page.document.activeElement = button;
    for (let i = 0; i < 25; i += 1) page.advance();
    assert.equal(page.document.activeElement,button); assert.equal(page.focusCalls(),0);
    assert.equal(page.window.scrollY,0); assert.equal(page.window.location.hash,'');
    assert.ok(Object.isFrozen(page.window.nudiscoInteractiveHistoryDemo));
  },
};
const selected = process.argv[2] ? [process.argv[2]] : Object.keys(cases);
for (const name of selected) { assert.ok(cases[name],`unknown case ${name}`); cases[name](); }
process.stdout.write(JSON.stringify({status:'passed',cases:selected})+'\n');
