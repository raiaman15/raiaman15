// The scroll film on the home page: an idea becomes a product, and every layer of the stack adds something to it.
import { Color, CustomToneMapping, PCFShadowMap, PerspectiveCamera, Scene, Vector3, WebGLRenderer } from 'three'
import { ACTS } from './acts/index.js'
import { clamp, mix, ramp, sin } from './ease.js'
import { ideaOf } from './idea.js'
import { Layer } from './layer.js'
import { shared, studio, sun } from './look.js'
import { evenly, wayThrough } from './path.js'
import { acts, APART, DAY, finale, MAKER, NIGHT, OPENING, PRODUCTS, REST, SHOWN, SHUT, STOPS, top, total } from './plot.js'
import { quality } from './quality.js'
import { steps } from './steps.js'
import { walk } from './walk.js'

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)]
const film = $('#film'), stage = $('.stage', film), canvas = $('canvas', film), root = document.documentElement
const coarse = matchMedia('(pointer: coarse)').matches, small = innerWidth <= 820
const FOV = 24, LAST = STOPS.length - 1
const SLOW = 1.9 // how much longer the way to the next stop takes when the film plays by itself
const MANY = acts.length, FRONT = [2.7, 2.5, 2.7] // where a product stands while it is shown, from the middle of its plate
const V = new Vector3()

/** No 3D here: the pictures and texts of the page tell the same story. */
function flat() { root.classList.add('flat'); root.classList.remove('filming', 'ready'); document.body.classList.remove('night') }

function able() {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('DecompressionStream' in window)) return false
  try { return !!document.createElement('canvas').getContext('webgl2') } catch { return false }
}

/* ---------------------------------------------------------------- the stack */

/** Heights of all plates at moment u, how far the things on them are up, and how far the stack is open. */
function stackAt(u, heights, opens) {
  const apart = ramp(finale, finale + .95, u) * (1 - ramp(finale + 1.5, finale + 2.4, u))
  for (const a of acts) {
    const i = a.i, late = .3 + (MANY - 1 - i) * .12, away = u < OPENING - .5 ? clamp((u - late) / .8) : 0
    const come = u < OPENING - .5 ? 1 : clamp((u - a.enter + .2) / .66)
    heights[i] = i * mix(SHUT, APART, apart) + 24 * away * away * away + 17 * (1 - come) ** 2.4
    const seen = u < OPENING - .5 ? away < 1 : come > 0
    const next = acts[i + 1], fold = next && u < finale ? 1 - ramp(next.enter - .22, next.enter + .12, u) : 1
    for (let k = 0; k < 4; k++) {
      const up = a === top ? (u < NIGHT ? 1 : clamp((u - a.enter - .1) / .9)) : u < a.enter ? 0 : clamp((u - a.start - k + .08) / .36)
      opens[i][k] = !seen ? -1 : u < finale ? up * fold : a === top ? 1 : ramp(.15, .85, apart)
    }
  }
}

const newState = () => ({ heights: Array(MANY).fill(0), opens: acts.map(() => [0, 0, 0, 0]) })

/* --------------------------------------------------------------- the camera */

const SHELF = { at: [2.6, 4.15, 2.6], size: 11.6, turn: 38, tilt: 14 } // the front corner of the top plate, where each product comes to

/** The views and the moment at which the camera is at each of them. */
function viewsFor(narrow) {
  const [mx, mz] = MAKER.places[+narrow], both = { x: narrow ? 1.4 : -2.4, z: narrow ? 1.4 : 2.4 }
  const together = { all: [both.x, narrow ? 1.2 : 1, both.z], size: narrow ? 21 : 36, turn: 45, tilt: 21 }
  return [
    { u: 0, ...together },
    { u: .55, ...together, turn: 47 },
    { u: NIGHT + .45, all: [mx + .3, narrow ? 2.2 : 1.8, mz], size: narrow ? 9 : 11, turn: 52, tilt: 13 },
    ...acts.flatMap(a => a === top
      ? [{ u: a.enter + .35, i: a.i, at: [0, .9, 0], size: 25, turn: 38, tilt: 25 }, { u: a.start + .3, i: a.i, ...SHELF }, { u: a.end - .3, i: a.i, ...SHELF, turn: SHELF.turn + 8 }]
      : [{ u: a.enter + .3, i: a.i, at: [0, -.3, 0], size: 20.5, turn: a.i % 2 ? 47 : 41, tilt: 29 }, ...a.beats.flatMap((b, k) => [{ u: a.start + k + .6, i: a.i, ...b }, { u: a.start + k + REST + .03, i: a.i, ...b, turn: b.turn + 2 }])]),
    { u: finale + 1.2, all: [0, (MANY - 1) * APART / 2 + 1.2, 0], size: narrow ? 27 : 67, turn: 62, tilt: 21 },
    { u: finale + 2.9, ...together, all: [both.x, narrow ? .8 : 1.1, both.z], size: narrow ? 20 : 33, turn: 46, tilt: 19 },
    { u: total, ...together, all: [both.x, narrow ? .8 : 1.1, both.z], size: narrow ? 20 : 33, turn: 50, tilt: 19 },
  ]
}

/** The camera's way through all views, for an upright (`narrow`) or a wide window. */
function wayFor(narrow) {
  const { heights, opens } = newState()
  return wayThrough(viewsFor(narrow).map(v => {
    if (v.all) return { ...v, x: v.all[0], y: v.all[1], z: v.all[2] }
    stackAt(v.u, heights, opens)
    return { ...v, x: v.at[0], y: v.at[1] + v.i * SHUT, z: v.at[2], size: narrow ? Math.min(v.size, 18.6) : v.size }
  }))
}

/* ---------------------------------------------------------------- the light */

/** Where the idea is: over the desk, then with every thing it needs, layer by layer, and back over the desk. */
const stops = [
  { u: NIGHT + .2, home: true }, { u: OPENING - .3, home: true },
  ...acts.flatMap(a => [
    { u: a.enter + .4, i: a.i, at: [0, 3.4, 0] },
    ...(a.beats || []).flatMap((b, k) => [{ u: a.start + k + .24, i: a.i, at: b.spark }, { u: a.start + k + .92, i: a.i, at: b.roll || b.spark, roll: !!b.roll }]),
    ...(a === top ? [{ u: a.start, i: a.i, at: [0, 7.6, 0] }, { u: a.end, i: a.i, at: [0, 7.6, 0] }] : []),
  ]),
  { u: finale + .9, i: MANY - 1, at: [0, 5, 0] }, { u: finale + 1.6, i: MANY - 1, at: [0, 5, 0] }, { u: finale + 2.7, home: true, high: 5 },
]

function sparkAt(u, heights, home, out) {
  const k = stops.findIndex(s => s.u > u), put = s => s.home ? home : [s.at[0], s.at[1] + heights[s.i], s.at[2]]
  if (k <= 0) return out.fromArray(put(stops.at(k < 0 ? -1 : 0)))
  const a = stops[k - 1], b = stops[k], t = ramp(a.u, b.u, u), p = put(a), q = put(b), far = Math.hypot(p[0] - q[0], p[2] - q[2])
  const high = b.roll ? 0 : b.high || Math.min(2.2, far * .28)
  return out.set(mix(p[0], q[0], t), mix(p[1], q[1], t) + high * Math.sin(Math.PI * t), mix(p[2], q[2], t))
}

const colour = new Color(), other = new Color()
const moods = [{ u: 0, m: DAY }, { u: .5, m: DAY }, { u: NIGHT - .1, m: acts[0] }, ...acts.flatMap(a => [{ u: a.enter + .15, m: a }, { u: a.end - .22, m: a }]), { u: total + 1, m: DAY }]
function moodAt(u) {
  const k = moods.findIndex(s => s.u > u), a = moods[k - 1], b = moods[k], t = ramp(a.u, b.u, u)
  const blend = (x, y) => colour.set(x).lerp(other.set(y), t).clone()
  return {
    back: [blend(a.m.back[0], b.m.back[0]), blend(a.m.back[1], b.m.back[1])], sky: blend(a.m.sky, b.m.sky), sun: blend(a.m.sun, b.m.sun),
    soft: mix(a.m.soft, b.m.soft, t), power: mix(a.m.power, b.m.power, t), glow: mix(a.m.glow, b.m.glow, t), dark: t < .5 ? !!a.m.dark : !!b.m.dark,
  }
}

/* ---------------------------------------------------------------- the words */

/** From when to when a line shows. `at` is the layer and the part it belongs to. */
function timeOf(at) {
  const [name, part] = at.split('.'), k = +part
  if (name === 'opening') return [NIGHT + .05, OPENING - .2]
  if (name === 'ending') return k ? [finale + 2.35, total + 1] : [finale + .3, finale + 1.75]
  const a = acts.find(x => x.name === name), long = a === top ? SHOWN : 1
  return part === 'name' ? [a.enter + .02, a.start - .06] : [a.start + k * long + .02, a.start + (k + 1) * long - .03]
}

/** How much room a card takes at moment u, from 0 to 1. Cards stand beside all parts and products, not beside the names of layers. */
function asideAt(u) {
  const a = acts.findLast(x => u >= x.enter)
  if (!a || u > finale + .4) return 0
  return u >= finale ? 1 - ramp(finale, finale + .4, u) : ramp(a.start - .35, a.start + .15, u) * (a === top ? 1 : 1 - ramp(a.end - .1, a.end, u))
}

async function begin() {
  const base = film.dataset.base, version = film.dataset.version
  root.classList.add('filming')
  const renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' })
  renderer.toneMapping = CustomToneMapping
  renderer.toneMappingExposure = .96
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = PCFShadowMap
  renderer.shadowMap.autoUpdate = false
  renderer.setClearColor(0, 0)
  const scene = new Scene(), camera = new PerspectiveCamera(FOV, 1, 1, 400), lamp = sun(small ? 1024 : 2048), idea = ideaOf()
  scene.environment = studio(renderer)
  scene.add(lamp, lamp.target, idea.group, idea.tail)
  canvas.addEventListener('webglcontextlost', flat)

  const layers = Array(MANY + 1).fill(null), offered = new Set(PRODUCTS.map(p => p.slug))
  let closed = null, hidden = [], opened = false // `closed`: the bare plates, until their own models are here
  let u = 0, playing = false, last = performance.now(), clock = 0, inView = true, px = 0, py = 0, sx = 0, sy = 0, count = 0
  const { heights, opens } = newState(), home = [0, 0, 0], ways = [wayFor(false), wayFor(true)]
  const busy = v => v > top.start && v < top.end - .3 ? 1 : 0 // here the products move, not the camera
  let W = stage.clientWidth, H = stage.clientHeight
  const even = ways.map(w => evenly(w, total, busy)), upright = () => W < H * .9
  const say = $$('.say', film).map(el => ({ el, time: timeOf(el.dataset.at), at: el.dataset.at, card: el.classList.contains('card') }))
  const title = $('.title', film), end = $('.end', film), name = $('.floor', film), nav = $('.rail', film), rail = $$('button', nav), play = $('.play', film), back = $('.back', film), onward = $('.onward', film), uses = $$('.uses li', film)

  /** The last stop whose plate is here. */
  function limit() {
    if (!opened) return 1
    const gone = layers.findIndex((l, i) => i < MANY && !l)
    return gone < 0 ? LAST : STOPS.findIndex(x => x.act === gone) - 1
  }
  const road = walk({ film, stage, limit, moved: () => setPlay(false), reads: k => STOPS[k].act !== undefined, places: () => STOPS.map(x => even[+upright()].scrollAt(x.u)) })

  const pace = quality(W, H, small)
  let tall = upright()
  function size() {
    W = stage.clientWidth; H = stage.clientHeight
    renderer.setPixelRatio(pace.now.sharp); renderer.setSize(W, H, false)
    camera.aspect = W / H
    const [x, z] = MAKER.places[+upright()]
    layers[MANY]?.mesh.position.set(x, 0, z)
    home.splice(0, 3, x + MAKER.idea[0], MAKER.idea[1], z + MAKER.idea[2])
    if (upright() === tall) road.measure()
    else { tall = upright(); road.fit(even[+tall].scrollAt(u)) }
  }
  new ResizeObserver(size).observe(stage); size()

  /* ---- time */
  function setPlay(v) {
    if (v === playing) return
    playing = v
    play.classList.toggle('on', v)
    play.setAttribute('aria-label', v ? 'Pause' : 'Play')
    $('.play-word', play).textContent = v ? 'Pause' : 'Play'
  }
  const jump = k => { setPlay(false); road.go(k) }, by = n => jump(clamp(road.stop + n, 0, LAST))
  steps(road, LAST, by)
  play.addEventListener('click', () => {
    setPlay(!playing)
    if (playing) road.go(road.stop === LAST ? 0 : Math.max(1, road.stop), SLOW)
  })
  back.addEventListener('click', () => by(-1)); onward.addEventListener('click', () => by(1))
  const read = () => {
    const below = film.getBoundingClientRect().bottom, past = below < 80
    inView = below > H * .15
    document.body.classList.toggle('past', past)
    if (past) { document.body.classList.remove('night'); setPlay(false) }
  }
  addEventListener('scroll', read, { passive: true }); read()
  if (!coarse) addEventListener('pointermove', e => { px = e.clientX / innerWidth - .5; py = e.clientY / innerHeight - .5 }, { passive: true })
  rail.forEach((b, i) => b.addEventListener('click', () => jump(STOPS.findIndex(x => x.act === i))))
  const within = (time, v) => v > time[0] && v < time[1]
  film.addEventListener('focusin', e => {
    const s = say.find(x => x.el.contains(e.target))
    if (s && e.target.matches(':focus-visible')) jump(STOPS.findIndex(x => within(s.time, x.u)))
  })
  /** How long a stop stays when the film plays by itself, by the length of its words. */
  const toRead = () => { const s = say.find(x => within(x.time, STOPS[road.stop].u)); return 1.8 + (s ? s.el.textContent.trim().length : 60) / 42 }
  /** The next stop, when this one was up long enough. */
  function playOn(now) {
    if (!playing || road.rested(now) < toRead() * 1000) return
    if (road.stop === LAST) setPlay(false)
    else if (road.stop < limit()) road.go(road.stop + 1, SLOW)
  }

  /* ---- one picture */
  const turnsAt = () => PRODUCTS.map((p, k) => ({ ...p, t: u >= finale ? 0 : clamp((u - top.start) / SHOWN - k) }))

  function act(i, shown) {
    const l = layers[i], a = acts[i]
    if (!l) return
    if (i === MANY) {
      const early = u < OPENING + 1, up = early ? 1 - ramp(OPENING - .1, OPENING + .25, u) : ramp(finale + 1.5, finale + 2.1, u)
      l.mesh.visible = up > 0
      if (!up) return
      l.rest()
      l.act(l, [early ? ramp(NIGHT - .2, NIGHT + .4, u) : 0, early ? 0 : ramp(finale + 2.2, finale + 3.2, u)], clock)
      l.opens = [up, 0, 0, 0]
      l.mesh.scale.setScalar(MAKER.scale * up)
      l.update()
      return
    }
    l.mesh.visible = opens[i][0] >= 0
    if (!l.mesh.visible) return
    l.opens = opens[i].map(o => Math.max(0, o))
    l.rest()
    let slide = 0, dim = 0
    if (!l.shut) {
      if (a === top) {
        const turns = turnsAt(), on = turns.find(t => t.t > 0 && t.t < 1), k = on ? ramp(0, .25, on.t) * (1 - ramp(.78, 1, on.t)) : 0
        l.act(l, turns, clock, FRONT)
        for (const h of hidden) l.set(h, { s: .0001 })
        if (k) for (const p of l.parts) if (!p.name.startsWith(on.slug)) p.now.fade = .5 * k
      } else l.act(l, a.beats.map((_, k) => u < finale ? clamp((u - a.start - k - .04) / .8) : 1), clock)
    }
    if (a !== top && shown) { // the layers that the shown product uses come forward and light up
      const used = shown.uses.includes(i), k = ramp(.1, .36, shown.t) * (1 - ramp(.78, 1, shown.t))
      slide = used ? .75 * k : 0
      dim = used ? 0 : .8 * k
      l.own.uCover.value = used ? 1 + .25 * k : 1
    } else l.own.uCover.value = 1
    l.parts[0].now.fade = Math.max(l.parts[0].now.fade, dim)
    l.mesh.position.set(slide, heights[i], slide)
    l.update()
  }

  /** Plates whose models are not here yet show without their things. */
  function bare() {
    for (const a of acts) if (a !== top) {
      const at = closed.byName.get(a.name).at
      closed.set(a.name, { x: -at.x, y: heights[a.i], s: layers[a.i] || opens[a.i][0] < 0 ? .0001 : 1 })
    }
    closed.update()
  }

  function words(shown) {
    title.style.opacity = 1 - ramp(.05, .4, u); title.classList.toggle('off', u > .4)
    end.classList.toggle('on', u > finale + 2.7)
    let reading = false
    for (const s of say) {
      const on = u > s.time[0] && u < s.time[1]
      s.el.classList.toggle('on', on); reading ||= on && !s.card && !s.at.startsWith('ending')
      s.el.classList.toggle('past', u >= s.time[1])
    }
    stage.classList.toggle('reading', reading)
    const now = u < OPENING - .3 || u >= finale ? -1 : acts.findLastIndex(a => u >= a.enter - .2)
    nav.classList.toggle('off', u > finale + 1.9)
    nav.classList.toggle('picking', !!shown)
    rail.forEach((b, i) => {
      b.setAttribute('aria-current', i === now ? 'step' : 'false')
      b.classList.toggle('lit', !!shown && shown.uses.includes(i))
      b.style.setProperty('--done', u >= finale ? 1 : clamp((u - acts[i].enter) / (acts[i].end - acts[i].enter)))
    })
    const label = now < 0 ? '' : rail[now].dataset.name
    if (name.textContent !== label) name.textContent = label
    // In a wide window the layers carry their names when the whole stack opens.
    const open = u > finale + .75 && u < finale + 1.7
    uses.forEach((el, i) => {
      el.classList.toggle('on', open)
      if (!open) return
      V.set(-6, heights[i] + .3, 6).project(camera)
      el.style.transform = `translate(${((V.x * .5 + .5) * W - 18).toFixed(1)}px, ${((.5 - V.y * .5) * H).toFixed(1)}px) translate(-100%, -50%)`
    })
  }

  /** `aside` from 0 to 1: how far the picture makes room for a card, at the left or, in an upright window, below. */
  function look(v, aside = 0) {
    const narrow = upright(), low = H <= 480, asp = W / H, wanted = v.size * .5, halfHigh = narrow ? wanted / asp * .98 : Math.max(wanted * .66, wanted / asp)
    const far = halfHigh / Math.tan(FOV * Math.PI / 360), angle = (v.turn + sx * 7 + 1.1 * sin(clock * .3)) * Math.PI / 180, tilt = (v.tilt + sy * 4) * Math.PI / 180
    camera.position.set(v.x + far * Math.sin(angle) * Math.cos(tilt), v.y + far * Math.sin(tilt), v.z + far * Math.cos(angle) * Math.cos(tilt))
    camera.lookAt(v.x, v.y, v.z)
    camera.near = Math.max(1, far - 45); camera.far = far + 90
    camera.setViewOffset(W, H, narrow ? 0 : -W * (low ? .15 : .115) * aside, H * mix(low ? mix(.085, .02, ramp(finale, finale + .9, u) * (1 - ramp(finale + 1.5, finale + 2.4, u))) : .05, narrow ? .16 : low ? .02 : .015, aside), W, H)
    camera.updateProjectionMatrix(); camera.updateMatrixWorld()
  }

  function light(v, mood, dt) {
    const lit = ramp(NIGHT + .1, NIGHT + .35, u) * (1 - ramp(top.start, top.start + .2, u) * (1 - ramp(finale + 1.7, finale + 2, u)))
    idea.update({ lit, size: clamp(v.size / 8.4, .9, 2.8), glow: mood.dark ? .8 : .3, day: mood.dark ? .4 : 1, clock, dt, way: (back, out) => sparkAt(u - back, heights, home, out) })
    shared.uSpark.value.set(...idea.group.position, lit * (mood.dark ? .8 : .22))
  }

  function draw(dt = 0) {
    stackAt(u, heights, opens)
    const mood = moodAt(u), v = ways[+upright()](u)
    shared.uSky.value.copy(mood.sky).multiplyScalar(mood.soft); shared.uGlow.value = mood.glow; shared.uBack.value.copy(mood.back[0])
    lamp.color.copy(mood.sun); lamp.intensity = mood.power
    stage.style.setProperty('--near', mood.back[0].getStyle()); stage.style.setProperty('--far', mood.back[1].getStyle())
    film.classList.toggle('dark', mood.dark); document.body.classList.toggle('night', mood.dark && inView)
    const shown = u > top.start && u < finale ? turnsAt().find(t => t.t > .02 && t.t < .98) : null
    look(v, asideAt(u))
    layers.forEach((_, i) => act(i, shown))
    if (closed) bare()
    const wide = u < OPENING - .4 || u > finale
    lamp.aim(wide ? 0 : v.x * .5, wide ? clamp(v.y, 3, 20) : v.y * .9, wide ? 3 : v.z * .5, wide ? 24 : 12.5)
    light(v, mood, dt)
    words(shown)
    renderer.shadowMap.needsUpdate = count++ % pace.now.shadow === 0
    renderer.render(scene, camera)
  }

  function tick(now) {
    requestAnimationFrame(tick)
    const dt = Math.min(.25, (now - last) / 1000); last = now
    if (!inView || document.hidden || root.classList.contains('flat')) return
    clock += dt
    const at = road.step(opened ? dt : 0, now)
    root.classList.toggle('waiting', !opened && road.stop > 0)
    if (!opened) return
    if (pace.saw(dt)) size()
    playOn(now)
    back.disabled = road.stop === 0; onward.disabled = road.stop === LAST
    u = even[+upright()].beatAt(at)
    sx += (px - sx) * Math.min(1, dt * 3); sy += (py - sy) * Math.min(1, dt * 3)
    draw(dt)
  }

  /** One plate alone with everything on it finished, for film/pictures.cjs. */
  function still(k) {
    u = finale + 1.25; clock = 2; inView = true
    draw()
    layers.forEach((l, i) => { l.mesh.visible = i === k })
    idea.group.visible = idea.tail.visible = false
    look({ x: 0, y: heights[k] + 1.5, z: 0, size: 17.4, turn: 38, tilt: 27 })
    lamp.aim(0, heights[k] + 1.5, 0, 11)
    renderer.shadowMap.needsUpdate = true
    renderer.render(scene, camera)
  }

  /* ---- the models: first what the opening shows, then plate by plate while the film already runs */
  const sharp = Math.min(8, renderer.capabilities.getMaxAnisotropy())
  async function bring(i, a) {
    const l = await Layer.open(base, a.name, version, a.beats ? a.beats.map(b => b.parts) : [a === top ? PRODUCTS.map(p => p.slug) : []], sharp)
    l.act = ACTS[a.name]
    scene.add(l.mesh)
    return layers[i] = l
  }
  requestAnimationFrame(tick)
  const [floor] = await Promise.all([Layer.open(base, 'plates', version, [], sharp, true), bring(top.i, top), bring(MANY, MAKER)])
  closed = floor; closed.opens = [1, 1, 1, 1]
  scene.add(closed.mesh)
  hidden = layers[top.i].parts.filter(p => p.up === 0 && !offered.has(p.name)).map(p => p.name) // switched off in data/projects.json
  layers[MANY].mesh.scale.setScalar(MAKER.scale)
  size(); draw()
  opened = true; last = performance.now()
  root.classList.add('ready')
  window.stackFilm = {
    still, total, acts, finale, stops: STOPS, renderer, layers, road, ready: false, at(v, seconds = 2) { u = v; road.set(even[+upright()].scrollAt(v)); clock = seconds; inView = true; draw() },
    now: () => ({ u, stop: road.stop, playing, ...road.log() }), go: k => road.go(k), freeze() { inView = false },
  }
  for (const a of acts) if (a !== top) await bring(a.i, a)
  scene.remove(closed.mesh); closed = null
  window.stackFilm.ready = true
}

if (film) able() ? begin().catch(e => { console.error(e); flat() }) : flat()
