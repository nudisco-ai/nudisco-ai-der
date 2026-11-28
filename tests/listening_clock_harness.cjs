'use strict';

// Run the reviewed HTML's actual inline script. These small DOM doubles do not
// establish native media events, layout, keyboard behavior or audibility.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../examples/listening-clock/index.html'), 'utf8');
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi)];
assert.equal(scripts.length, 1);
assert.equal(scripts[0][1].trim(), '');
const markup = html.replace(scripts[0][0], '');
const ids = [...markup.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
assert.equal(new Set(ids).size, ids.length, 'real markup IDs must be unique');

class Element {
  constructor() {
    this.listeners = new Map();this.attributes = Object.create(null);
    this.children = [];this.textContent = '';this.value = '';this.disabled = false;
  }
  addEventListener(type, callback) { this.listeners.set(type, [...(this.listeners.get(type) || []), callback]); }
  fire(type) { for (const callback of this.listeners.get(type) || []) callback({type,currentTarget:this}); }
  setAttribute(name, value) { this.attributes[name] = value; }
  replaceChildren(...children) { this.children = children; }
}

function fixture() {
  const elements = new Map(ids.map(id => [id, new Element()]));
  elements.get('source-choice').value = 'reading-1';
  const document = {
    getElementById(id) { assert.ok(elements.has(id), `unexpected real ID: ${id}`);return elements.get(id); },
    createElement(tag) { assert.equal(tag, 'li');return new Element(); },
    createElementNS(namespace, tag) { assert.equal(namespace, 'http://www.w3.org/2000/svg');assert.equal(tag, 'rect');return new Element(); }
  };
  const window = {};
  vm.runInNewContext(scripts[0][2], {document,window}, {filename:'listening-clock/index.html',timeout:1000});
  const page = {
    elements,window,
    snapshot: () => JSON.parse(JSON.stringify(window.nudiscoListeningClock.snapshot())),
    click(id) { const element=elements.get(id);assert.ok(element);if (!element.disabled) element.fire('click'); },
    seek(value) { elements.get('seek-position').value=String(value);page.click('seek'); },
    load(id) { elements.get('source-choice').value=id;page.click('load'); },
    play() { if (!page.snapshot().playing) page.click('play'); }
  };
  return page;
}

function complete(page, id) { page.load(id);page.play();page.click('finish'); }

const cases = {
  pause_seek_and_union() {
    const p=fixture();
    p.click('advance');
    assert.equal(p.snapshot().elapsed,15);assert.equal(p.snapshot().media,0);
    p.play();p.click('advance');
    assert.deepEqual(p.snapshot().ranges,[[0,15]]);assert.equal(p.snapshot().media,15);
    p.seek(0);p.click('advance');
    assert.equal(p.snapshot().media,15,'same-load replay must not double count');
    assert.equal(p.snapshot().elapsed,45);
    p.seek(10);p.click('advance');
    assert.deepEqual(p.snapshot().ranges,[[0,25]]);assert.equal(p.snapshot().media,25,'overlap only adds its new suffix');
    p.seek(60);p.click('advance');
    assert.deepEqual(p.snapshot().ranges,[[0,25],[60,75]]);assert.equal(p.snapshot().media,40);
    p.seek(25);p.click('advance');p.click('advance');p.click('advance');
    assert.deepEqual(p.snapshot().ranges,[[0,75]],'touching ranges and bridging overlaps must merge');
    assert.equal(p.snapshot().media,75);
    assert.equal(p.elements.get('played-spans').children.length,1);
    p.click('play');
    const media=p.snapshot().media;p.click('next');p.click('advance');
    assert.equal(p.snapshot().media,media,'Next and paused advance manufacture no media time');
    assert.equal(p.snapshot().playing,false,'source transition preserves pause');
  },
  fresh_load_counts_again() {
    const p=fixture();p.play();p.click('advance');
    p.load('reading-1');
    assert.equal(p.snapshot().load,2);assert.deepEqual(p.snapshot().ranges,[]);
    assert.equal(p.snapshot().accounted,0);assert.equal(p.snapshot().media,15);
    p.click('advance');
    assert.equal(p.snapshot().media,30,'new epoch may credit the same source again');
    p.load('missing');
    assert.equal(p.snapshot().load,2);assert.equal(p.snapshot().current,'reading-1');
  },
  story_completion_requires_coverage_and_order() {
    const p=fixture();p.load('harbor-1');p.play();p.seek(105);p.click('finish');
    assert.equal(p.snapshot().next.harbor,0,'ending after a forward seek is not full coverage');
    complete(p,'harbor-2');
    assert.equal(p.snapshot().next.harbor,0,'a later episode cannot advance the expected one');
    p.load('harbor-1');p.click('advance');p.click('next');
    assert.equal(p.snapshot().next.harbor,0,'skipping remains unfinished');
    complete(p,'harbor-1');
    assert.equal(p.snapshot().next.harbor,1);assert.equal(p.snapshot().next.orbit,0);
    complete(p,'harbor-1');
    assert.equal(p.snapshot().next.harbor,1,'an earlier replay cannot advance a later episode');
    complete(p,'orbit-1');
    assert.deepEqual(p.snapshot().next,{harbor:1,orbit:1});
    complete(p,'harbor-2');complete(p,'harbor-3');
    assert.deepEqual(p.snapshot().next,{harbor:3,orbit:1});
    assert.equal(p.elements.get('harbor-progress').textContent,'All 3 episodes complete');
  },
  seeking_to_endpoint_is_not_natural_completion() {
    const p=fixture();p.load('harbor-1');p.play();p.seek(120);
    assert.equal(p.elements.get('finish').disabled,true);
    p.click('advance');
    assert.equal(p.snapshot().current,'harbor-1');assert.equal(p.snapshot().media,0);
    assert.equal(p.snapshot().next.harbor,0);
    p.seek(0);p.click('finish');
    assert.equal(p.snapshot().next.harbor,1);
  },
  threshold_integration_and_category_scope() {
    const p=fixture();p.load('reading-2');p.play();
    for (let i=0;i<7;i++) p.click('advance'); // 105 reading seconds: 52.5 target.
    assert.equal(p.snapshot().readingDebt,52.5);
    p.load('orbit-1');p.click('advance'); // Programme 120: 60 target, actual 105.
    assert.equal(p.snapshot().programme,120);assert.equal(p.snapshot().readingDebt,45);
    p.click('advance');
    assert.equal(p.snapshot().readingDebt,41.25,'new interval uses the later 25% target');
    const q=fixture();q.load('reading-2');q.play();
    for (let i=0;i<7;i++) q.click('advance');
    q.load('orbit-1');q.click('finish'); // 105 -> 205: 15*.5 + 85*.25 = 28.75 desired.
    assert.equal(q.snapshot().programme,205);assert.equal(q.snapshot().readingDebt,23.75);
    assert.equal(q.snapshot().current,'interlude');
    const before=q.snapshot();q.click('finish');const after=q.snapshot();
    assert.equal(after.media,before.media+12);assert.equal(after.programme,before.programme);
    assert.equal(after.readingDebt,before.readingDebt,'interlude is outside the programme budget');
  },
  overdue_special_waits_without_catchup() {
    const p=fixture();p.load('reading-2');p.play();
    for (let i=0;i<8;i++) p.click('advance');
    assert.equal(p.snapshot().media,120);assert.equal(p.snapshot().current,'reading-2');
    assert.equal(p.snapshot().specialDue,true);assert.equal(p.snapshot().specials,0);
    p.click('finish');
    assert.equal(p.snapshot().media,480);assert.equal(p.snapshot().specials,1);
    assert.equal(p.snapshot().current,'interlude');assert.equal(p.snapshot().specialAt,660);
    assert.equal(p.snapshot().readingDebt,120,'positive debt is bounded');
    p.click('next');
    assert.notEqual(p.snapshot().current,'interlude');assert.equal(p.snapshot().specials,1);
    p.click('next');p.click('next');
    assert.equal(p.snapshot().media,480);assert.equal(p.snapshot().specials,1,'skipping cannot make the special immediately due again');
    const q=fixture();q.load('reading-2');q.play();
    for(let i=0;i<8;i++)q.click('advance');
    q.click('play');q.click('next');
    assert.equal(q.snapshot().current,'interlude');assert.equal(q.snapshot().playing,false,'due Next boundary preserves pause');
  },
  input_bounds_reset_and_detached_snapshot() {
    const p=fixture();p.seek(-50);assert.equal(p.snapshot().position,0);
    p.seek(999);assert.equal(p.snapshot().position,90);
    p.seek('not a number');assert.equal(p.snapshot().position,90);
    p.seek(8.9);assert.equal(p.snapshot().position,8);
    p.play();p.click('advance');
    const detached=p.window.nudiscoListeningClock.snapshot();
    detached.next.harbor=3;detached.ranges[0][0]=900;detached.currentTrack.duration=900;
    assert.equal(p.snapshot().next.harbor,0);assert.equal(p.snapshot().ranges[0][0],8);assert.equal(p.snapshot().currentTrack.duration,90);
    for(let i=0;i<20;i++)p.click('next');
    assert.equal(p.snapshot().events.length,10);
    p.click('reset');
    const initial=fixture().snapshot();assert.deepEqual(p.snapshot(),initial);
    assert.equal(p.elements.get('source-choice').value,'reading-1');
    assert.equal(p.elements.get('play').attributes['aria-pressed'],'false');
  },
  finite_session_and_load_limits() {
    const p=fixture();
    for(let i=0;i<5761;i++)p.click('advance');
    assert.equal(p.snapshot().elapsed,86400);assert.equal(p.snapshot().media,0);
    assert.equal(p.snapshot().limited,true);assert.equal(p.elements.get('play').disabled,true);
    p.click('reset');assert.equal(p.snapshot().limited,false);
    for(let i=0;i<10000;i++)p.load('reading-1');
    assert.equal(p.snapshot().load,10000);assert.equal(p.snapshot().limited,true);
    assert.equal(p.snapshot().events.length,10);assert.equal(p.snapshot().playing,false);
    const q=fixture();
    for(let i=1;i<9999;i++)q.load('reading-1');
    q.load('reading-2');q.play();q.click('finish');
    assert.equal(q.snapshot().load,10000);assert.equal(q.snapshot().limited,true);
    assert.equal(q.snapshot().specials,0,'a refused new load must not pretend an interlude was dispatched');
    assert.equal(q.snapshot().specialAt,120);
  }
};

const selected=process.argv[2]?[process.argv[2]]:Object.keys(cases);
for(const name of selected){assert.ok(cases[name],`unknown case: ${name}`);cases[name]();}
process.stdout.write(JSON.stringify({status:'passed',cases:selected})+'\n');
