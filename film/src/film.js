// The scroll film on the home page: an idea becomes a product, and every layer of the stack adds something to it.
import { AdditiveBlending, Color, CustomToneMapping, Group, InstancedMesh, Matrix4, Mesh, MeshBasicMaterial, PCFShadowMap, PerspectiveCamera, PlaneGeometry, Scene, ShaderMaterial, SphereGeometry, Vector3, WebGLRenderer } from 'three'
import { ACTS } from './acts/index.js'
import { clamp, hop, mix, ramp, sin } from './ease.js'
import { Layer } from './layer.js'
import { surfaces } from './load.js'
import { shared, studio, sun } from './look.js'
import { evenly, wayThrough } from './path.js'
import { acts, APART, DAY, finale, MAKER, NIGHT, OPENING, PRODUCTS, REST, SHOWN, SHUT, STOPS, top, total } from './plot.js'
import { quality } from './quality.js'
import { steps } from './steps.js'

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)]
const film = $('#film'), stage = $('.stage', film), canvas = $('canvas', film), root = document.documentElement
const coarse = matchMedia('(pointer: coarse)').matches, small = innerWidth <= 820
const FOV = 24, LAST = STOPS.length - 1
const PACE = .62, LONGEST = 2.7 // beats a second on the way to the next stop, and the most seconds that one way takes
const MANY = acts.length, FRONT = [2.7, 2.5, 2.7] // where a product stands while it is shown, from the middle of its plate
const V = new Vector3(), TAIL = 40 // beads in the tail of the light, so close that they look like one stroke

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
      : [{ u: a.enter + .3, i: a.i, at: [0, .7, 0], size: 20, turn: a.i % 2 ? 47 : 41, tilt: 29 }, ...a.beats.flatMap((b, k) => [{ u: a.start + k + .6, i: a.i, ...b }, { u: a.start + k + REST + .03, i: a.i, ...b, turn: b.turn + 2 }])]),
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

function sparkOf() {
  const group = new Group()
  const ball = new Mesh(new SphereGeometry(.11, 20, 14), new MeshBasicMaterial({ color: new Color(3, 2.1, .8) }))
  const halo = new Mesh(new PlaneGeometry(1, 1), new ShaderMaterial({
    transparent: true, depthWrite: false, blending: AdditiveBlending, uniforms: { uPower: { value: 1 } },
    vertexShader: 'varying vec2 at; void main() { at = uv * 2. - 1.; gl_Position = projectionMatrix * (modelViewMatrix * vec4(0., 0., 0., 1.) + vec4(position.xy * 1.9, .3, 0.)); }',
    fragmentShader: 'varying vec2 at; uniform float uPower; void main() { float d = length(at); gl_FragColor = vec4(1., .78, .36, pow(max(0., 1. - d), 2.6) * uPower); }',
  }))
  const tail = new InstancedMesh(new SphereGeometry(.1, 10, 8), new MeshBasicMaterial({ color: new Color(2.4, 1.5, .5) }), TAIL)
  tail.frustumCulled = false
  group.add(ball, halo)
  return { group, tail, halo }
}

/** Where the idea is: in his hand, then with every thing it needs, layer by layer, and back in his hand. */
const stops = [
  { u: NIGHT + .2, hand: true }, { u: OPENING - .3, hand: true },
  ...acts.flatMap(a => [
    { u: a.enter + .4, i: a.i, at: [0, 3.4, 0] },
    ...(a.beats || []).flatMap((b, k) => [{ u: a.start + k + .24, i: a.i, at: b.spark }, { u: a.start + k + .92, i: a.i, at: b.roll || b.spark, roll: !!b.roll }]),
    ...(a === top ? [{ u: a.start, i: a.i, at: [0, 7.6, 0] }, { u: a.end, i: a.i, at: [0, 7.6, 0] }] : []),
  ]),
  { u: finale + .9, i: MANY - 1, at: [0, 5, 0] }, { u: finale + 1.6, i: MANY - 1, at: [0, 5, 0] }, { u: finale + 2.7, hand: true, high: 5 },
]

function sparkAt(u, heights, hand, out) {
  const k = stops.findIndex(s => s.u > u), put = s => s.hand ? hand : [s.at[0], s.at[1] + heights[s.i], s.at[2]]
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
  renderer.toneMappingExposure = 1.45
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = PCFShadowMap
  renderer.shadowMap.autoUpdate = false
  renderer.setClearColor(0, 0)
  const scene = new Scene(), camera = new PerspectiveCamera(FOV, 1, 1, 400), lamp = sun(small ? 1024 : 2048), spark = sparkOf()
  scene.environment = studio(renderer)
  scene.add(lamp, lamp.target, spark.group, spark.tail)
  canvas.addEventListener('webglcontextlost', flat)

  const sharp = Math.min(8, renderer.capabilities.getMaxAnisotropy())
  shared.uSurfaces.value = await surfaces(`${base}surfaces.webp?v=${version}`, sharp)
  const layers = await Promise.all([...acts, MAKER].map(async a => {
    const l = await Layer.open(base, a.name, version, a.beats ? a.beats.map(b => b.parts) : [a === top ? PRODUCTS.map(p => p.slug) : []], sharp)
    l.act = ACTS[a.name]
    scene.add(l.mesh)
    return l
  }))
  const him = layers.at(-1), offered = new Set(PRODUCTS.map(p => p.slug))
  const hidden = layers[top.i].parts.filter(p => p.up === 0 && !offered.has(p.name)).map(p => p.name) // switched off in data/projects.json
  him.mesh.scale.setScalar(MAKER.scale)

  let u = 0, to = 0, playing = false, W = 1, H = 1, last = performance.now(), clock = 0, at = 0, speed = 0, cap = PACE, calm = 0, inView = true, px = 0, py = 0, sx = 0, sy = 0, count = 0
  const { heights, opens } = newState(), hand = [0, 0, 0], ways = [wayFor(false), wayFor(true)]
  const busy = v => v > top.start && v < top.end - .3 ? 1 : 0 // here the products move, not the camera
  const even = ways.map(w => evenly(w, total, busy)), upright = () => W < H * .9, goal = () => even[+upright()].scrollAt(STOPS[to].u)
  const say = $$('.say', film).map(el => ({ el, time: timeOf(el.dataset.at), at: el.dataset.at, card: el.classList.contains('card') }))
  const title = $('.title', film), end = $('.end', film), name = $('.floor', film), nav = $('.rail', film), rail = $$('button', nav), play = $('.play', film), back = $('.back', film), onward = $('.onward', film), uses = $$('.uses li', film)

  const pace = quality(stage.clientWidth, stage.clientHeight, small)
  function size() {
    W = stage.clientWidth; H = stage.clientHeight
    renderer.setPixelRatio(pace.now.sharp); renderer.setSize(W, H, false)
    camera.aspect = W / H
    const [x, z] = MAKER.places[+upright()]
    him.mesh.position.set(x, 0, z)
    hand.splice(0, 3, x + 1.2, 4.1, z + .25)
  }
  new ResizeObserver(size).observe(stage); size()

  /* ---- time */
  function setPlay(v) {
    if (v === playing) return
    playing = v
    if (v && to === LAST) jump(0)
    play.classList.toggle('on', v)
    play.setAttribute('aria-label', v ? 'Pause' : 'Play')
    $('.play-word', play).textContent = v ? 'Pause' : 'Play'
  }
  /** Goes to a stop, on the way through everything in between. */
  function go(stop) {
    to = clamp(stop, 0, LAST)
    cap = Math.max(PACE, Math.abs(goal() - at) / LONGEST)
    calm = 0
    back.disabled = to === 0; onward.disabled = to === LAST
  }
  /** Goes to a stop far away: the picture goes out for a moment and comes back just before it. */
  function jump(stop) {
    const from = at
    go(stop)
    if (Math.abs(goal() - from) < 2.6) return
    canvas.classList.add('cut')
    setTimeout(() => { at = clamp(goal() - .55 * Math.sign(goal() - from), 0, total); speed = 0; cap = PACE; canvas.classList.remove('cut') }, 180)
  }
  const passed = () => { const k = STOPS.findIndex(x => x.u >= u - .01); return k < 0 ? LAST : k }
  const by = n => { setPlay(false); go(clamp(to + n, passed() - 3, passed() + 3)) }
  steps(stage, { last: LAST, at: () => to, rested: () => calm * 1000, step: by, jump: k => { setPlay(false); jump(k) } })
  play.addEventListener('click', () => setPlay(!playing))
  back.addEventListener('click', () => by(-1)); onward.addEventListener('click', () => by(1))
  const read = () => {
    const past = scrollY > stage.offsetHeight - 80
    inView = scrollY < stage.offsetHeight * .85
    document.body.classList.toggle('past', past)
    if (past) { document.body.classList.remove('night'); setPlay(false) }
  }
  addEventListener('scroll', read, { passive: true }); read()
  if (!coarse) addEventListener('pointermove', e => { px = e.clientX / innerWidth - .5; py = e.clientY / innerHeight - .5 }, { passive: true })
  rail.forEach((b, i) => b.addEventListener('click', () => { setPlay(false); jump(STOPS.findIndex(x => x.act === i)) }))
  const within = (time, v) => v > time[0] && v < time[1]
  film.addEventListener('focusin', e => {
    const s = say.find(x => x.el.contains(e.target))
    if (s && e.target.matches(':focus-visible')) { setPlay(false); jump(STOPS.findIndex(x => within(s.time, x.u))) }
  })
  /** How long a stop stays when the film plays by itself, by the length of its words. */
  const toRead = () => { const s = say.find(x => within(x.time, STOPS[to].u)); return 1.8 + (s ? s.el.textContent.trim().length : 60) / 42 }

  /* ---- one picture */
  const turnsAt = () => PRODUCTS.map((p, k) => ({ ...p, t: u >= finale ? 0 : clamp((u - top.start) / SHOWN - k) }))

  function act(i, shown) {
    const l = layers[i], a = acts[i]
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

  const m = new Matrix4()
  function light(v, mood) {
    // The idea and its tail.
    const lit = ramp(NIGHT + .1, NIGHT + .35, u) * (1 - ramp(top.start, top.start + .2, u) * (1 - ramp(finale + 1.7, finale + 2, u)))
    sparkAt(u, heights, hand, spark.group.position)
    spark.group.position.y += .06 * sin(clock * 3)
    spark.group.visible = spark.tail.visible = lit > .01
    spark.group.scale.setScalar(Math.max(.001, lit) * clamp(v.size / 9, .8, 2.6))
    spark.halo.material.uniforms.uPower.value = lit * (mood.dark ? .9 : .42)
    shared.uSpark.value.set(spark.group.position.x, spark.group.position.y, spark.group.position.z, lit * (mood.dark ? 1.3 : .5))
    for (let i = 0; i < TAIL; i++) {
      sparkAt(u - (i + 1) * .0032, heights, hand, V)
      const s = Math.max(.001, lit * (1 - (i + 1) / (TAIL + 1)) ** 1.6) * spark.group.scale.x
      spark.tail.setMatrixAt(i, m.makeScale(s, s, s).setPosition(V.x, V.y, V.z))
    }
    spark.tail.instanceMatrix.needsUpdate = true
  }

  function draw() {
    stackAt(u, heights, opens)
    const mood = moodAt(u), v = ways[+upright()](u)
    shared.uSky.value.copy(mood.sky).multiplyScalar(mood.soft); shared.uGlow.value = mood.glow; shared.uBack.value.copy(mood.back[0])
    lamp.color.copy(mood.sun); lamp.intensity = mood.power
    stage.style.setProperty('--near', mood.back[0].getStyle()); stage.style.setProperty('--far', mood.back[1].getStyle())
    film.classList.toggle('dark', mood.dark); document.body.classList.toggle('night', mood.dark && inView)
    const shown = u > top.start && u < finale ? turnsAt().find(t => t.t > .02 && t.t < .98) : null
    look(v, asideAt(u))
    layers.forEach((_, i) => act(i, shown))
    const wide = u < OPENING - .4 || u > finale
    lamp.aim(wide ? 0 : v.x * .5, wide ? clamp(v.y, 3, 20) : v.y * .9, wide ? 3 : v.z * .5, wide ? 24 : 12.5)
    light(v, mood)
    words(shown)
    renderer.shadowMap.needsUpdate = count++ % pace.now.shadow === 0
    renderer.render(scene, camera)
  }

  function tick(now) {
    requestAnimationFrame(tick)
    const dt = Math.min(.25, (now - last) / 1000); last = now
    if (!inView || document.hidden || root.classList.contains('flat')) return
    clock += dt
    if (pace.saw(dt)) size()
    // It goes to its stop with a soft start and a soft end, never faster than `cap`, and rests there.
    const away = goal() - at, wanted = clamp(away * 2, -cap, cap)
    speed += (wanted - speed) * (1 - Math.exp(-8 * dt)); at = clamp(at + speed * dt, 0, total)
    calm = Math.abs(away) < .02 ? calm + dt : 0
    if (playing && calm > toRead()) { if (to === LAST) setPlay(false); else go(to + 1) }
    u = even[+upright()].beatAt(at)
    sx += (px - sx) * Math.min(1, dt * 3); sy += (py - sy) * Math.min(1, dt * 3)
    draw()
  }

  /** One plate alone with everything on it finished, for film/pictures.cjs. */
  function still(k) {
    u = finale + 1.25; clock = 2; inView = true
    draw()
    layers.forEach((l, i) => { l.mesh.visible = i === k })
    spark.group.visible = spark.tail.visible = false
    look({ x: 0, y: heights[k] + 1.5, z: 0, size: 17.4, turn: 38, tilt: 27 })
    lamp.aim(0, heights[k] + 1.5, 0, 11)
    renderer.shadowMap.needsUpdate = true
    renderer.render(scene, camera)
  }

  window.stackFilm = { still, at(v, seconds = 2) { u = v; at = even[+upright()].scrollAt(v); speed = 0; clock = seconds; inView = true; draw() }, total, acts, finale, stops: STOPS, renderer, layers, now: () => ({ u, to, at, calm, playing }), go, freeze() { inView = false } }
  draw()
  root.classList.add('ready')
  requestAnimationFrame(tick)
  window.stackFilm.ready = true
}

if (film) able() ? begin().catch(e => { console.error(e); flat() }) : flat()
