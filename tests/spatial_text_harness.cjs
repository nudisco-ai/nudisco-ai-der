'use strict';

// Execute the actual finite model embedded in the example. DOM behavior is
// deliberately outside this harness; no second physics implementation is used.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '../examples/spatial-text/index.html'), 'utf8');
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi)];
assert.equal(scripts.length, 1);
assert.equal(scripts[0][1].trim(), '');
const scope = { module: { exports: {} } };
vm.runInNewContext(scripts[0][2], scope, { filename: 'spatial-text/index.html', timeout: 1000 });
const { createScene, overlap } = scope.module.exports;
const plain = value => JSON.parse(JSON.stringify(value));
const note = (model, id = 'start') => plain(model.snapshot().notes.find(n => n.id === id));
const camera = model => plain(model.snapshot().camera);

// Minimal event/element doubles for the adapter's gesture ownership and reader
// handoff. They deliberately do not calculate layout or emulate native input.
function pageFixture({canvasAvailable=false,width=1000,height=540,dpr=1}={}) {
  let document;
  const canvasContext={setTransform(){},clearRect(){},fillRect(){},strokeRect(){},fillText(){}};
  class Events {
    constructor(){this.listeners=new Map();}
    addEventListener(type,fn){if(!this.listeners.has(type))this.listeners.set(type,[]);this.listeners.get(type).push(fn);}
    fire(type,values={}){const e={type,target:this,currentTarget:this,button:0,detail:1,prevented:false,stopped:false,preventDefault(){this.prevented=true;},stopImmediatePropagation(){this.stopped=true;},...values};for(const fn of this.listeners.get(type)||[]){fn(e);if(e.stopped)break;}return e;}
  }
  class Element extends Events {
    constructor(tag='div'){super();this.tagName=tag.toUpperCase();this.children=[];this.parentNode=null;this.dataset={};this.style={};this.attributes={};this.classes=new Set();this.open=false;this.disabled=false;this.captures=new Set();this.clientWidth=1000;this.clientHeight=540;this.isConnected=true;this.focusCalls=0;this.classList={add:(...names)=>names.forEach(x=>this.classes.add(x)),remove:(...names)=>names.forEach(x=>this.classes.delete(x)),contains:name=>this.classes.has(name),toggle:(name,value)=>{const next=value===undefined?!this.classes.has(name):value;if(next)this.classes.add(name);else this.classes.delete(name);return next;}};}
    set className(value){this.classes=new Set(value.split(/\s+/).filter(Boolean));}
    get className(){return [...this.classes].join(' ');}
    append(...nodes){for(const node of nodes){node.parentNode=this;node.isConnected=true;this.children.push(node);}}
    remove(){if(this.parentNode)this.parentNode.children=this.parentNode.children.filter(x=>x!==this);this.parentNode=null;this.isConnected=false;}
    setAttribute(name,value){this.attributes[name]=value;}
    closest(selector){for(let node=this;node;node=node.parentNode){if(selector.split(',').some(s=>s.startsWith('.')?node.classes.has(s.slice(1)):node.tagName===s.toUpperCase()))return node;}return null;}
    getBoundingClientRect(){return {left:0,top:0,width:this.clientWidth,height:this.clientHeight};}
    getContext(){return canvasAvailable?canvasContext:null;}
    setPointerCapture(id){this.captures.add(id);}
    hasPointerCapture(id){return this.captures.has(id);}
    releasePointerCapture(id){this.captures.delete(id);}
    focus(){this.focusCalls++;document.activeElement=this;}
    showModal(){this.open=true;}
    close(){if(this.open){this.open=false;this.fire('close');}}
  }
  document=new Events();document.hidden=false;document.activeElement=null;
  const ids=[...html.replace(scripts[0][0],'').matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
  const elements=new Map(ids.map(id=>[id,new Element(id==='map'?'canvas':id==='reader'?'dialog':'div')]));
  elements.get('stage').clientWidth=width;elements.get('stage').clientHeight=height;
  document.getElementById=id=>{assert.ok(elements.has(id),`unexpected element ${id}`);return elements.get(id);};
  document.createElement=tag=>new Element(tag);
  const window=new Events(),frames=new Map();let nextFrame=0,now=0;
  const media=new Map();
  const matchMedia=query=>{if(!media.has(query)){const item=new Events();item.matches=false;media.set(query,item);}return media.get(query);};
  const environment={window,document,matchMedia,devicePixelRatio:dpr,performance:{now:()=>now},requestAnimationFrame:fn=>{frames.set(++nextFrame,fn);return nextFrame;},cancelAnimationFrame:id=>frames.delete(id),queueMicrotask:fn=>fn(),getSelection:()=>({isCollapsed:true})};
  vm.runInNewContext(scripts[0][2],environment,{filename:'spatial-text/index.html DOM adapter',timeout:1000});
  const stage=elements.get('stage'),plane=elements.get('plane');
  return {elements,stage,frames,window,snapshot:()=>plain(window.nudiscoSpatialDemo.snapshot()),card:id=>plane.children.find(n=>n.dataset.id===id),
    click(id){elements.get(id).fire('click');},
    elapse(milliseconds){now+=milliseconds;},
    pointer(type,id,x,y,target=stage){now+=16;const e=stage.fire(type,{pointerId:id,clientX:x,clientY:y,target});if(type==='pointerup'||type==='pointercancel')stage.releasePointerCapture(id);return e;}
  };
}

const cases = {
  displaced_rediscovery() {
    const model = createScene();
    const before = note(model);
    assert.equal(model.move('start', 3200, 1700), true);
    assert.equal(model.snapshot().mounted.includes('start'), false);
    model.setCamera(-4000, -3000);
    assert.equal(model.snapshot().mounted.includes('start'), false);
    model.setCamera(3300, 1800);
    assert.equal(model.snapshot().mounted.includes('start'), true);
    const after = note(model);
    assert.equal(after.id, before.id);
    assert.equal(after.text, before.text);
    assert.deepEqual([after.x, after.y], [3200, 1700]);
    model.setCamera(0, 0);
    model.find();
    assert.deepEqual(camera(model), { x: 3315, y: 1810, z: 1 });
    assert.equal(model.snapshot().mounted.includes('start'), true);
  },

  whole_object_late_admission() {
    const model = createScene();
    assert.equal(model.queue(), true);
    assert.equal(note(model, 'late').admitted, false);
    // At this camera the center is offscreen but part of the whole box still
    // crosses the protected viewport. It must remain queued.
    model.setCamera(550, 0);
    assert.equal(note(model, 'late').admitted, false);
    model.setCamera(650, 0);
    assert.equal(note(model, 'late').admitted, true);
    const [admission] = model.snapshot().admissions;
    assert.equal(admission.id, 'late');
    assert.equal(overlap(admission.rect, admission.protectedView), false);
    model.setCamera(0, 0);
    assert.equal(model.snapshot().mounted.includes('late'), true);
    assert.equal(model.snapshot().admissions.length, 1);
  },

  overview_rechecks_current_camera() {
    const model = createScene();
    model.queue();
    model.setCamera(650, 0, .4);
    assert.equal(model.snapshot().overview, true);
    assert.equal(model.snapshot().mounted.length, 0);
    assert.equal(note(model, 'late').admitted, false);
    model.setCamera(0, 0, 1);
    assert.equal(model.snapshot().overview, false);
    assert.equal(note(model, 'late').admitted, false);
    model.setCamera(650, 0);
    assert.equal(note(model, 'late').admitted, true);
    model.move('start', 950, 300);
    model.setCamera(950, 300, .4);
    assert.deepEqual([note(model).x, note(model).y], [950, 300]);
    model.setCamera(950, 300, .6);
    assert.equal(model.snapshot().overview, true, 'hysteresis holds overview below 65%');
    model.setCamera(950, 300, .65);
    assert.equal(model.snapshot().overview, false);
    assert.equal(model.snapshot().mounted.includes('start'), true);
  },

  zoom_keeps_pointer_anchor() {
    const model = createScene(840, 520);
    model.setCamera(230, -410, 1);
    const before = plain(model.world(103, 380));
    model.zoomAt(.35, 103, 380);
    const after = plain(model.world(103, 380));
    assert.ok(Math.abs(before.x - after.x) < 1e-8);
    assert.ok(Math.abs(before.y - after.y) < 1e-8);
    model.zoomAt(1.4, 103, 380);
    assert.ok(Math.abs(model.world(103, 380).x - before.x) < 1e-8);
    assert.ok(Math.abs(model.world(103, 380).y - before.y) < 1e-8);
  },

  physics_limits_and_rest() {
    const model = createScene();
    model.move('start', -100, -80);
    model.release('start', 20000, 20000);
    const initial = note(model);
    assert.ok(Math.hypot(initial.vx, initial.vy) <= 460.000001);
    // Each update caps elapsed work, even after a long suspension.
    model.step(60);
    assert.ok(Math.hypot(note(model).x-initial.x, note(model).y-initial.y) < 100);
    let changed = true, frames = 0;
    while ((changed || model.snapshot().notes.some(n => n.life > 0)) && frames < 700) {
      changed = model.step(1/60); frames++;
    }
    assert.ok(frames < 700, 'overlapping rectangles must converge to rest');
    assert.equal(model.step(1/60), false);
    assert.equal(model.snapshot().notes.some(n => n.life > 0), false);
    // Coordinate limits are global, not relative to the source position.
    model.move('start', 99999, -99999);
    assert.deepEqual([note(model).x,note(model).y], [50000,-50000]);
  },

  pinned_and_boundary_contacts_settle() {
    const model = createScene();
    model.move('start', 50000, 50000);
    model.move('margin', 50000, 50000);
    model.setCamera(50000, 50000);
    model.pin('start');
    let changed = true, frames = 0;
    while (changed && frames < 200) { changed = model.step(1/60, 'margin'); frames++; }
    assert.ok(frames < 200, 'two pinned contacts must not keep scheduling work');
    model.pin(null);
    frames = 0; changed = true;
    while (changed && frames < 200) { changed = model.step(1/60); frames++; }
    assert.ok(frames < 200, 'boundary-clamped contact must settle');
    assert.equal(model.step(1/60), false);
  },

  reduced_hidden_and_reader_pause() {
    const model = createScene();
    model.setReduced(true);
    model.move('start', -420, -200);
    model.release('start', 300, 80);
    assert.equal(note(model).life, 0);
    assert.equal(note(model).vx, 0);
    model.setReduced(false);
    model.release('start', 300, 80);
    model.setHidden(true);
    const hidden = note(model);
    assert.equal(model.step(.05), false);
    assert.deepEqual(note(model), hidden);
    assert.equal(model.move('start', 90, 90), false);
    model.setHidden(false);
    assert.equal(note(model).life, 0, 'showing the tab must not restart motion');
    model.release('start', 200, 50);
    const oldCamera = camera(model);
    model.setReading(true);
    const before = note(model);
    model.setCamera(900, 900);
    model.zoomAt(.4, 1, 1);
    model.step(.05);
    assert.deepEqual(camera(model), oldCamera);
    assert.deepEqual(note(model), before);
    assert.equal(model.queue(), false);
    model.setReading(false);
    assert.equal(note(model).life, 0);
  },

  finite_limits_focus_and_detached_state() {
    const model = createScene();
    for(let i=0;i<20;i++)model.queue();
    assert.equal(model.snapshot().notes.length, 10);
    model.pin('start');
    model.setCamera(8000, 8000);
    assert.equal(model.snapshot().mounted.includes('start'), true);
    assert.ok(model.snapshot().mounted.length <= 10);
    model.pin(null);
    assert.equal(model.snapshot().mounted.includes('start'), false);
    model.hold('margin');
    assert.equal(model.snapshot().mounted.includes('margin'), true, 'held cards survive culling');
    model.hold(null);
    assert.equal(model.snapshot().mounted.includes('margin'), false);
    const before=plain(model.snapshot()),copy=model.snapshot();
    copy.notes[0].x=123;copy.camera.x=-88;copy.mounted.push('fake');copy.notes=[];
    assert.deepEqual(plain(model.snapshot()),before);
    model.setReduced(true);model.reset();
    assert.equal(model.snapshot().notes.length,9);
    assert.equal(model.snapshot().admissions.length,0);
    assert.equal(model.snapshot().lastMoved,null);
    assert.equal(model.snapshot().reduced,true);
    assert.deepEqual(camera(model),{x:0,y:0,z:1});
    for(const boundary of [-50000,50000]){
      const edge=createScene();edge.setCamera(boundary,boundary);edge.queue();
      const late=note(edge,'late');
      assert.ok(Math.abs(late.x)<=50000&&Math.abs(late.y)<=50000,'queued origins obey the same coordinate bound as moved notes');
      assert.equal(late.admitted,false,'boundary clamping must keep the arrival in view and queued');
    }
    for(const [width,height,dpr] of [[1000,700,2],[1,1,.5]]){
      const page=pageFixture({canvasAvailable:true,width,height,dpr}),canvas=page.elements.get('map');
      assert.ok(canvas.width>=1&&canvas.height>=1,'tiny canvases retain at least one pixel');
      assert.ok(canvas.width*canvas.height<=1500000,'integer backing dimensions must obey the pixel ceiling');
    }
  },

  native_selection_does_not_own_a_pointer() {
    const page=pageFixture(),card=page.card('start');
    const native=page.pointer('pointerdown',1,100,100,card);
    assert.equal(native.prevented,false);
    assert.equal(page.stage.captures.size,0);
    // The native selection can finish outside the stage. A later empty-space
    // pointer must still start a pan, not a pinch with a stale first pointer.
    page.pointer('pointerdown',2,300,250);
    page.pointer('pointermove',2,380,250);
    assert.deepEqual(page.snapshot().camera,{x:-80,y:0,z:1});
    page.pointer('pointerup',2,380,250);
    assert.equal(page.stage.captures.size,0);
  },

  pinch_cancels_throw_and_reader_returns_focus() {
    const page=pageFixture();page.click('grab');
    const card=page.card('start');
    page.pointer('pointerdown',1,100,100,card);
    page.pointer('pointermove',1,200,100,card);
    assert.equal(card.classList.contains('held'),true);
    assert.equal(page.snapshot().heldId,'start');
    page.pointer('pointerdown',2,300,100);
    assert.equal(card.classList.contains('held'),false);
    assert.equal(page.snapshot().heldId,null);
    page.pointer('pointermove',2,400,100);
    page.pointer('pointerup',2,400,100);
    page.pointer('pointerup',1,200,100);
    assert.equal(page.snapshot().notes.some(n=>n.life>0),false);
    // Global cancellation releases captures, including an unfinished grab.
    page.pointer('pointerdown',3,120,120,page.card('start'));
    assert.equal(page.stage.captures.has(3),true);
    page.window.fire('blur');
    assert.equal(page.stage.captures.size,0);
    const current=page.card('start'),read=current.children.find(n=>n.tagName==='BUTTON');
    const oldCamera=page.snapshot().camera;
    read.fire('click',{detail:0});
    assert.equal(page.elements.get('reader').open,true);
    assert.equal(page.snapshot().reading,true);
    page.click('close-reader');
    assert.equal(page.elements.get('reader').open,false);
    assert.equal(page.snapshot().reading,false);
    assert.deepEqual(page.snapshot().camera,oldCamera);
    assert.equal(read.focusCalls,1);
    assert.equal(page.elements.get('reader-body').textContent,'');
    const finalCard=page.card('start');
    page.pointer('pointerdown',4,100,100,finalCard);
    page.pointer('pointermove',4,150,100,finalCard);
    page.elapse(250);
    page.pointer('pointerup',4,150,100,finalCard);
    assert.equal(page.snapshot().notes.some(n=>n.life>0),false,'a held pause must not release stale velocity');
  }
};
const requested=process.argv[2]||'all';
assert.ok(requested==='all'||Object.hasOwn(cases,requested),'unknown spatial case');
const names=requested==='all'?Object.keys(cases):[requested];
for(const name of names)cases[name]();
process.stdout.write(JSON.stringify({status:'passed',cases:names,scope:'actual inline model and DOM/event doubles; no native browser'})+'\n');
