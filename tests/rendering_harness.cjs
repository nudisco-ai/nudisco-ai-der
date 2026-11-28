'use strict';

// Execute the checked-in demo script with deliberately small DOM/timer doubles.
// This tests its finite model and event handlers, not native browser behavior.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../examples/immersive-rendering/index.html'), 'utf8');
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi)];
assert.equal(scripts.length, 1, 'the fixture must have exactly one inline script');
assert.equal(scripts[0][1].trim(), '', 'the harness expects the reviewed inline script');
const markup = html.replace(scripts[0][0], '');
const ids = [...markup.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
assert.equal(new Set(ids).size, ids.length, 'fixture IDs must be unique');

class Events {
  constructor() { this.listeners = new Map(); }
  addEventListener(type, callback) {
    if (!this.listeners.has(type)) this.listeners.set(type, []);
    this.listeners.get(type).push(callback);
  }
  fire(type) {
    for (const callback of this.listeners.get(type) || []) callback({ type, currentTarget: this });
  }
}

class Element extends Events {
  constructor() {
    super();
    this.children = [];
    this.attributes = Object.create(null);
    this.dataset = Object.create(null);
    this.textContent = '';
    this.disabled = false;
    this.isConnected = true;
    this.open = false;
    this.focusCalls = 0;
    this.modalCalls = 0;
  }
  setAttribute(name, value) { this.attributes[name] = value; }
  append(...children) { this.children.push(...children); }
  replaceChildren(...children) { this.children = children; }
  focus() { this.focusCalls += 1; }
  showModal() { this.open = true; this.modalCalls += 1; }
  close() {
    if (!this.open) return;
    this.open = false;
    this.fire('close');
  }
}

function fixture() {
  const elements = new Map(ids.map(id => [id, new Element()]));
  const lab = new Element();
  const document = new Events();
  document.hidden = false;
  document.getElementById = id => {
    assert.ok(elements.has(id), `missing real fixture ID: ${id}`);
    return elements.get(id);
  };
  document.querySelector = selector => {
    assert.equal(selector, '.lab', 'unexpected selector needs an explicit test double');
    return lab;
  };
  document.createElementNS = () => new Element();
  const timers = new Map();
  let nextTimer = 0;
  const window = {
    setTimeout(callback, delay) {
      const id = ++nextTimer;
      timers.set(id, { callback, delay });
      return id;
    },
    clearTimeout(id) { timers.delete(id); }
  };
  vm.runInNewContext(scripts[0][2], { window, document }, { filename: 'immersive-rendering/index.html', timeout: 1000 });
  return {
    document, elements, timers, window,
    // Copy across the VM boundary so assertion prototypes match ordinary Node data.
    snapshot: () => JSON.parse(JSON.stringify(window.nudiscoRenderingDemo.snapshot())),
    click(id) {
      const element = document.getElementById(id);
      if (!element.disabled) element.fire('click');
    },
    tick() {
      assert.equal(timers.size, 1, 'playback should have one pending timer');
      const [id, timer] = timers.entries().next().value;
      assert.equal(timer.delay, 1800);
      timers.delete(id);
      timer.callback();
    }
  };
}

function sequence(mode = 'bounds') {
  const page = fixture();
  if (mode === 'center') page.click('rule-center');
  const states = [page.snapshot()];
  for (let i = 0; i < 6; i += 1) {
    page.click('next');
    states.push(page.snapshot());
  }
  return { page, states };
}

function overlapArea(rect) {
  const width = Math.max(0, Math.min(rect.x + rect.width, 680) - Math.max(rect.x, 280));
  const height = Math.max(0, Math.min(rect.y + rect.height, 375) - Math.max(rect.y, 75));
  return width * height;
}

const cases = {
  whole_object_admission() {
    const { states } = sequence();
    assert.deepEqual(states[0].active.map(item => item.id), ['note-a', 'note-b']);
    assert.equal(states[0].admissions.length, 0);
    assert.deepEqual(states[1].queued.map(item => item.id), ['edge']);
    assert.equal(states[1].active.length, 2);
    assert.ok(overlapArea(states[1].queued[0].rect) > 0);
    assert.deepEqual(states[2].admissions.map(item => [item.id, item.step]), [['edge', 2]]);
    assert.equal(states[3].awaitingResponse, true);
    assert.deepEqual(states[3].admissions, states[2].admissions);
    assert.equal(states[3].active.find(item => item.id === 'edge').admittedStep, 2);
    assert.equal(states[4].awaitingResponse, false);
    assert.deepEqual(states[4].queued.map(item => item.id), ['late']);
    assert.ok(overlapArea(states[4].queued[0].rect) > 0);
    assert.equal(states[4].active.some(item => item.id === 'late'), false);
    assert.deepEqual(states[5].admissions.map(item => [item.id, item.step]), [['edge', 2], ['late', 5]]);
    assert.deepEqual(states[6].admissions, states[5].admissions);
    assert.deepEqual(states[6].active.map(item => [item.id, item.admittedStep]), states[5].active.map(item => [item.id, item.admittedStep]));
    assert.ok(overlapArea(states[6].active.find(item => item.id === 'late').rect) > 0);
    for (const state of states) {
      assert.equal(state.overlaps, 0);
      for (const admission of state.admissions) {
        assert.equal(admission.overlap, false);
        assert.equal(overlapArea(admission.rect), 0, 'first-admission geometry must be outside the protected view');
      }
    }
  },

  center_only_failure() {
    const { states } = sequence('center');
    const first = states[1].admissions[0];
    assert.equal(first.id, 'edge');
    assert.equal(first.step, 1);
    assert.equal(first.overlap, true);
    assert.ok(first.rect.x + first.rect.width / 2 > 680);
    assert.ok(overlapArea(first.rect) > 0, 'the deliberately inadequate rule must expose the edge overlap');
    assert.equal(states[1].overlaps, 1);
    assert.deepEqual(states[4].queued.map(item => item.id), ['late']);
    assert.deepEqual(states[6].admissions.map(item => [item.id, item.step]), [['edge', 1], ['late', 5]]);
    assert.equal(states[6].overlaps, 1);
  },

  finite_limits_and_reset() {
    for (const mode of ['bounds', 'center']) {
      const { page, states } = sequence(mode);
      for (const state of states) {
        assert.equal(state.activeLimit, 4);
        assert.equal(state.queueLimit, 2);
        assert.ok(state.active.length <= 4);
        assert.ok(state.queued.length <= 2);
        assert.equal(new Set(state.active.map(item => item.id)).size, state.active.length);
        assert.equal(new Set(state.admissions.map(item => item.id)).size, state.admissions.length);
      }
      const end = page.snapshot();
      for (let i = 0; i < 10; i += 1) page.click('next');
      assert.deepEqual(page.snapshot(), end, 'the finite path must stop at its final state');
      page.click('reset');
      const reset = page.snapshot();
      assert.equal(reset.mode, mode);
      assert.equal(reset.step, 0);
      assert.equal(reset.active.length, 2);
      assert.equal(reset.queued.length, 0);
      assert.equal(reset.admissions.length, 0);
      assert.equal(reset.overlaps, 0);
      assert.equal(reset.playing, false);
      assert.equal(page.timers.size, 0);
    }
  },

  hidden_document_pauses() {
    const page = fixture();
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
    page.click('play');
    assert.equal(page.snapshot().playing, true);
    page.tick();
    assert.equal(page.snapshot().step, 1);
    page.document.hidden = true;
    page.document.fire('visibilitychange');
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
    page.document.hidden = false;
    page.document.fire('visibilitychange');
    assert.equal(page.snapshot().playing, false, 'visibility alone must not restart playback');
    page.click('play');
    page.document.hidden = true;
    page.tick();
    assert.equal(page.snapshot().step, 1, 'a timer reaching a hidden document must not advance it');
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
    page.click('play');
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
  },

  playback_end_and_manual_step() {
    const page = fixture();
    page.click('play');
    for (let step = 1; step <= 6; step += 1) {
      page.tick();
      assert.equal(page.snapshot().step, step);
    }
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
    assert.equal(page.elements.get('next').disabled, true);
    assert.equal(page.elements.get('play').disabled, true);
    page.click('reset');
    page.click('play');
    page.click('next');
    assert.equal(page.snapshot().step, 1);
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
    page.click('play');
    page.click('rule-center');
    assert.equal(page.snapshot().mode, 'center');
    assert.equal(page.snapshot().step, 0);
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
  },

  dialog_pause_and_focus_request() {
    const page = fixture();
    const note = page.elements.get('note');
    const opener = page.elements.get('open-note');
    page.click('play');
    page.click('open-note');
    assert.equal(note.open, true);
    assert.equal(note.modalCalls, 1);
    assert.equal(page.snapshot().playing, false);
    assert.equal(page.timers.size, 0);
    page.click('close-note');
    assert.equal(note.open, false);
    assert.equal(opener.focusCalls, 1);
    page.click('open-note');
    note.close(); // Model a close event; this does not test a native Escape key.
    assert.equal(opener.focusCalls, 2);
    page.click('open-note');
    opener.isConnected = false;
    note.close();
    assert.equal(opener.focusCalls, 2, 'a detached opener must not receive focus');
  },

  snapshot_is_detached() {
    const page = fixture();
    page.click('next');
    const before = page.snapshot();
    const exposed = page.window.nudiscoRenderingDemo.snapshot();
    exposed.active[0].id = 'changed';
    exposed.active[0].rect.x = -999;
    exposed.active.push({ id: 'extra' });
    exposed.queued[0].rect.x = -999;
    exposed.queued.length = 0;
    exposed.step = 99;
    assert.deepEqual(page.snapshot(), before);
    page.click('next');
    const admitted = page.snapshot();
    const other = page.window.nudiscoRenderingDemo.snapshot();
    other.admissions[0].rect.x = -999;
    other.admissions[0].id = 'changed';
    other.admissions.length = 0;
    assert.deepEqual(page.snapshot(), admitted);
  }
};

const requested = process.argv[2] || 'all';
assert.ok(requested === 'all' || Object.hasOwn(cases, requested), 'unknown rendering case');
const names = requested === 'all' ? Object.keys(cases) : [requested];
for (const name of names) cases[name]();
process.stdout.write(JSON.stringify({ status: 'passed', cases: names, scope: 'script model with DOM/timer doubles' }) + '\n');
