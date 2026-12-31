// The scroll film on the home page: scrolling follows one tap down through the five layers of the stack.
import { Color, Group, InstancedMesh, Matrix4, Mesh, MeshBasicMaterial, NeutralToneMapping, PCFShadowMap, PerspectiveCamera, PlaneGeometry, Scene, ShaderMaterial, SphereGeometry, AdditiveBlending, Vector3, WebGLRenderer } from 'three'
import { ACTS } from './acts.js'
import { clamp, hop, mix, ramp, sin, spring } from './ease.js'
import { Layer } from './layer.js'
import { shared, studio, sun, TOP } from './look.js'
import { acts, APART, DAWN, finale, OPENING, OWNER, PEEL, SHUT, total } from './plot.js'

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)]
const film = $('#film'), stage = $('.stage', film), canvas = $('canvas', film), root = document.documentElement
const coarse = matchMedia('(pointer: coarse)').matches, small = innerWidth <= 820
const STEP = small ? 300 : 380 // pixels of scroll for one beat
const FOV = 24, PACE = .5 // beats a second when it plays by itself
const V = new Vector3()

/** No 3D here: the pictures and texts of the page tell the same story. */
function flat() { root.classList.add('flat'); root.classList.remove('filming', 'ready'); document.body.classList.remove('night'); film.style.height = '' }

function able() {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('DecompressionStream' in window)) return false
  try { return !!document.createElement('canvas').getContext('webgl2') } catch { return false }
}

/* ---------------------------------------------------------------- the world */

function sparkOf() {
  const group = new Group()
  const ball = new Mesh(new SphereGeometry(.2, 20, 14), new MeshBasicMaterial({ color: new Color(3, 2.1, .8) }))
  const halo = new Mesh(new PlaneGeometry(1, 1), new ShaderMaterial({
    transparent: true, depthWrite: false, blending: AdditiveBlending, uniforms: { uPower: { value: 1 } },
    vertexShader: 'varying vec2 at; void main() { at = uv * 2. - 1.; gl_Position = projectionMatrix * (modelViewMatrix * vec4(0., 0., 0., 1.) + vec4(position.xy * 2.6, .3, 0.)); }',
    fragmentShader: 'varying vec2 at; uniform float uPower; void main() { float d = length(at); gl_FragColor = vec4(1., .78, .36, pow(max(0., 1. - d), 2.6) * uPower); }',
  }))
  const tail = new InstancedMesh(new SphereGeometry(.2, 10, 8), new MeshBasicMaterial({ color: new Color(2.4, 1.5, .5) }), 14)
  tail.frustumCulled = false
  group.add(ball, halo)
  return { group, tail, halo }
}

/** Where the light is at moment u. Between two beats it jumps in an arc, between two layers it falls. */
const stops = acts.flatMap(a => [
  ...a.beats.flatMap((b, k) => {
    const from = { u: a.start + k + (k ? .3 : .12), i: a.i, at: b.spark }
    return b.roll ? [{ ...from, u: from.u + .12 }, { u: a.start + k + .92, i: a.i, at: b.roll, roll: true }] : [from, { u: a.start + k + .94, i: a.i, at: b.spark }]
  }),
  { u: a.show + .5, i: a.i, at: [0, 4.4, 0] }, { u: a.end, i: a.i, at: [0, 4.4, 0] },
])

function sparkAt(u, heights, out) {
  let k = stops.findIndex(s => s.u > u)
  if (k === 0) { const s = stops[0]; return out.set(s.at[0], s.at[1] + heights[s.i], s.at[2]) }
  if (k < 0) { // the way back up through the whole stack
    const s = stops.at(-1), up = ramp(finale + .1, finale + 1.5, u)
    return out.set(mix(s.at[0], 1.65, up), mix(s.at[1] + heights[4], heights[5] + 2.7, up) + 2 * hop(finale + .1, finale + 1.5, u), mix(s.at[2], .95, up) + 7 * hop(finale + .1, finale + 1.5, u))
  }
  const a = stops[k - 1], b = stops[k], t = ramp(a.u, b.u, u), y0 = a.at[1] + heights[a.i], y1 = b.at[1] + heights[b.i]
  const far = Math.hypot(b.at[0] - a.at[0], b.at[2] - a.at[2]), high = b.roll ? 0 : a.i !== b.i ? 0 : Math.min(2.2, far * .28)
  return out.set(mix(a.at[0], b.at[0], t), mix(y0, y1, t) + high * Math.sin(Math.PI * t), mix(a.at[2], b.at[2], t))
}

/* --------------------------------------------------------------- the camera */

const wide = { at: [0, 0, 0], size: 25, turn: 45, tilt: 27 }
/** Views in order: each one stands from `from` to `to`, and the camera travels in between. */
const views = [
  { from: -1, to: .25, i: 0, ...acts[0].whole, size: 31, at: [0, -2, 0], tilt: 27 },
  { from: 1.25, to: 1.75, all: true, ...wide },
  ...acts.flatMap(a => [
    ...a.beats.map((b, k) => ({ from: a.start + k + (k ? .3 : .15), to: a.start + k + .93, i: a.i, ...b })),
    { from: a.show + .45, to: a.end + (a.i < 4 ? .1 : 0), i: a.i, ...a.whole },
  ]),
  { from: finale + .7, to: finale + 1.1, all: true, ...wide, turn: 60 },
  { from: finale + 1.9, to: finale + 2.3, i: 5, ...OWNER.whole },
  { from: finale + 3, to: total + 1, i: 5, ...OWNER.whole, at: [0, -2.6, 0], size: 28, turn: 45, tilt: 25 },
]

function viewAt(u, heights, narrow) {
  const height = v => v.all ? (heights[0] + heights[4]) / 2 + 1.6 : heights[v.i]
  const sized = v => v.all ? (narrow ? 25 : 72) : narrow ? Math.min(v.size, 18.5) : v.size
  let k = views.findIndex(v => v.to > u)
  if (k < 0) k = views.length - 1
  const b = views[k], a = views[Math.max(0, k - 1)], t = u >= b.from ? 1 : ramp(a.to, b.from, u)
  const drift = v => v.turn + 5 * clamp((u - v.from) / (v.to - v.from), 0, 1) - 2.5
  return {
    x: mix(a.at[0], b.at[0], t), y: mix(a.at[1] + height(a), b.at[1] + height(b), t), z: mix(a.at[2], b.at[2], t),
    size: Math.exp(mix(Math.log(sized(a)), Math.log(sized(b)), t)), turn: mix(drift(a), drift(b), t), tilt: mix(a.tilt, b.tilt, t),
  }
}

/* ------------------------------------------------------------ the whole film */

/** Heights and openness of all plates at moment u. The owner's plate is the sixth. */
function stackAt(u, heights, opens) {
  const apart = ramp(.35, 1.35, u) * (1 - ramp(1.8, OPENING, u)), again = ramp(finale, finale + .8, u) * (1 - ramp(finale + 1.15, finale + 2.1, u))
  const spread = Math.max(apart, again), end = u >= finale
  let gone = 0
  for (const a of acts) {
    const away = a.i < 4 ? ramp(a.end, a.end + PEEL, u) : 0
    gone += away
    const back = end ? 1 : 0
    const base = -a.i * mix(SHUT, APART, spread)
    heights[a.i] = base + away * 17 * (1 - back) * 1
    const mine = a.i === 0 ? 1 : ramp(a.start - PEEL * .75, a.start + .2, u)
    opens[a.i] = end ? Math.max(again > 0 ? ramp(.15, .8, again) : 0, u < finale + .2 && a.i === 4 ? 1 : 0) : Math.max(mine, ramp(.1 + a.i * .1, .5 + a.i * .1, apart))
    if (!end && a.i > 0 && u < a.start - PEEL) opens[a.i] = ramp(.1 + a.i * .1, .5 + a.i * .1, apart)
  }
  // The open plate stays at height 0: the plates below come up as the ones above leave.
  if (!end) for (const a of acts) heights[a.i] += Math.min(gone, a.i) * SHUT * (1 - spread)
  const land = ramp(finale + 1, finale + 2.1, u)
  if (end) {
    const arrive = ramp(finale, finale + .8, u)
    for (const a of acts) heights[a.i] = a.i === 4 ? mix(0, heights[4], arrive) : heights[a.i] + (1 - arrive) * 24
  }
  heights[5] = heights[0] + mix(26, SHUT, land)
  opens[5] = ramp(finale + 1.7, finale + 2.5, u)
}

const colour = new Color(), other = new Color()
function moodAt(u) {
  const list = [{ u: 0, m: DAWN }, { u: 1.6, m: DAWN }, ...acts.flatMap(a => [{ u: a.start - .1, m: a }, { u: a.end + .05, m: a }]), { u: finale + .55, m: DAWN }, { u: total, m: DAWN }]
  let k = list.findIndex(s => s.u > u)
  if (k < 1) k = k < 0 ? list.length - 1 : 1
  const a = list[k - 1], b = list[k], t = ramp(a.u, b.u, u)
  const blend = (x, y) => colour.set(x).lerp(other.set(y), t).clone()
  return {
    back: [blend(a.m.back[0], b.m.back[0]), blend(a.m.back[1], b.m.back[1])], sky: blend(a.m.sky, b.m.sky), sun: blend(a.m.sun, b.m.sun),
    soft: mix(a.m.soft, b.m.soft, t), power: mix(a.m.power, b.m.power, t), glow: mix(a.m.glow, b.m.glow, t), dark: t < .5 ? !!a.m.dark : !!b.m.dark,
  }
}

async function begin() {
  const base = film.dataset.base, version = film.dataset.version
  film.style.height = `calc(${Math.round(total * STEP)}px + 100svh)`
  root.classList.add('filming')
  const renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' })
  renderer.toneMapping = NeutralToneMapping
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = PCFShadowMap
  renderer.setClearColor(0, 0)
  let sharp = Math.min(devicePixelRatio || 1, small ? 1.75 : 2)
  const scene = new Scene(), camera = new PerspectiveCamera(FOV, 1, 1, 400), lamp = sun(small ? 1024 : 2048), spark = sparkOf()
  scene.environment = studio(renderer)
  scene.add(lamp, lamp.target, spark.group, spark.tail)
  canvas.addEventListener('webglcontextlost', flat)

  const layers = [], names = [...acts.map(a => a.name), OWNER.name]
  const add = async i => { const l = await Layer.open(base, names[i], version); l.act = ACTS[names[i]]; scene.add(l.mesh); layers[i] = l }
  await Promise.all(acts.map((_, i) => add(i)))

  let u = 0, goal = 0, playing = false, follow = 0, W = 1, H = 1, last = performance.now(), clock = 0, inView = true, px = 0, py = 0, sx = 0, sy = 0, idle = 0, slow = 0, drawn = 0, lazy = false, count = 0
  const heights = Array(6).fill(0), opens = Array(6).fill(0), top = () => film.offsetTop, yOf = v => top() + v * STEP
  const say = $$('.say', film).map(el => ({ el, i: +el.dataset.layer, k: +el.dataset.beat })), tags = $$('.tag', film).map(el => ({ el, i: +el.dataset.layer, k: +el.dataset.tag }))
  const title = $('.title', film), end = $('.end', film), name = $('.floor', film), nav = $('.rail', film), rail = $$('button', nav), play = $('.play', film)

  function size() {
    W = stage.clientWidth; H = stage.clientHeight
    renderer.setPixelRatio(sharp); renderer.setSize(W, H, false)
    camera.aspect = W / H
  }
  new ResizeObserver(size).observe(stage); size()

  /* ---- time */
  function setPlay(v) {
    if (v === playing) return
    playing = v
    if (v) { if (goal > total - .1) { scrollTo({ top: yOf(0), behavior: 'instant' }); goal = u = 0 } follow = goal }
    play.classList.toggle('on', v)
    play.setAttribute('aria-label', v ? 'Pause' : 'Play')
    $('.play-word', play).textContent = v ? 'Pause' : 'Play'
  }
  play.addEventListener('click', () => setPlay(!playing))
  const read = () => {
    const now = clamp((scrollY - top()) / STEP, 0, total), foot = top() + film.offsetHeight, past = scrollY > foot - 80
    if (playing && Math.abs(now - follow) > .15) setPlay(false)
    if (!playing) goal = now
    idle = 0; inView = scrollY < foot - H * .15
    document.body.classList.toggle('past', past)
    if (past) document.body.classList.remove('night')
  }
  addEventListener('scroll', read, { passive: true }); read(); u = goal
  for (const kind of ['wheel', 'touchstart']) addEventListener(kind, e => { if (!e.target.closest?.('.play')) setPlay(false) }, { passive: true })
  addEventListener('keydown', e => { if (['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End', ' '].includes(e.key) && !e.target.closest('button')) setPlay(false) })
  if (!coarse) addEventListener('pointermove', e => { px = e.clientX / innerWidth - .5; py = e.clientY / innerHeight - .5 }, { passive: true })
  const go = v => { setPlay(false); scrollTo({ top: yOf(v), behavior: 'instant' }) }
  rail.forEach((b, i) => b.addEventListener('click', () => go(acts[i].start + .6)))
  film.addEventListener('focusin', e => { const t = tags.find(x => x.el.contains(e.target)); if (t && e.target.matches(':focus-visible')) go(tagTime(acts[t.i], t.k) + .35) })

  const tagTime = (a, k) => a.show + .4 + k * .42
  /** When the scrolling rests between two beats, the film drifts on to a moment worth looking at. */
  function settled(v) {
    if (playing || idle < .35 || v > finale + 2.6) return v
    const near = v < .3 ? 0 : v < OPENING ? (v < .8 ? 0 : 1.5) : null
    if (near !== null) return near
    const a = acts.findLast(x => v >= x.start - PEEL)
    if (v >= finale) return v < finale + .5 ? finale + 1 : v
    if (v > a.end) return v < a.end + PEEL * .4 ? a.end : a.end + PEEL + .5
    if (v >= a.show) return Math.max(v, a.show + .5)
    const k = clamp(Math.floor(v - a.start), 0, a.beats.length - 1), part = v - a.start - k
    return a.start + k + Math.max(part, .5)
  }

  /* ---- one picture */
  function act(i) {
    const a = acts[i], l = layers[i]
    if (!l?.mesh.visible) return
    l.rest()
    if (i < 5) {
      const beats = a.beats.map((_, k) => clamp((u - a.start - k - .12) / .86))
      l.act(l, u < finale ? beats : beats.map(() => 1), u < finale ? ramp(a.show, a.show + .8, u) : 1, clock)
      // At the end of a layer the finished projects light up one after the other.
      const out = 1 - ramp(a.end - .35, a.end - .1, u)
      a.shows.forEach((_, k) => {
        const t = tagTime(a, k), on = ramp(t - .1, t + .08, u) * (1 - ramp(t + .36, t + .5, u))
        if (on > .001 && k < 3) l.parts.forEach(p => { if (p.up >= 0 || p.i === 0) if (!a.shows[k].some(h => p.name === h || p.name.startsWith(`${h}/`))) p.now.fade = Math.max(p.now.fade, on * out * .8) })
      })
    } else l.act(l, [ramp(finale + 1, finale + 2.1, u), clamp((u - finale - 2.1) / 1.6)], 0, clock)
    l.open = opens[i]
    l.own.uCover.value = i === 5 ? 1 : mix(.55, 1, Math.max(opens[i], .2))
    l.update()
  }

  function words() {
    title.style.opacity = 1 - ramp(.12, .5, u); title.classList.toggle('off', u > .5)
    end.classList.toggle('on', u > finale + 2.9)
    nav.classList.toggle('off', u > finale + 1.9)
    let reading = false
    for (const s of say) {
      const at = s.i < 5 ? acts[s.i].start + s.k : finale + (s.k ? 2 : .35), long = s.i < 5 ? 1 : s.k ? 9 : 1.35
      const on = u > at + .08 && u < at + long - .02
      s.el.classList.toggle('on', on); reading ||= on && s.i < 5
      s.el.classList.toggle('past', u >= at + long - .02)
    }
    stage.classList.toggle('reading', reading)
    const now = u < OPENING - .3 || u > finale ? -1 : acts.findLastIndex(a => u >= a.start - PEEL * .5)
    rail.forEach((b, i) => { b.setAttribute('aria-current', i === now ? 'step' : 'false'); b.style.setProperty('--done', u >= finale ? 1 : clamp((u - acts[i].start) / (acts[i].end - acts[i].start))) })
    const label = now < 0 ? '' : name.dataset.names.split('|')[now]
    if (name.textContent !== label) name.textContent = label
    pinned()
  }

  /** Names stand on the things they belong to and make room for each other. */
  function pinned() {
    const placed = [], list = W <= 820, low = !list && H <= 480 // a phone, or a phone on its side
    const things = tags.filter(t => t.i < 5 && t.el.classList.contains('on')).map(t => { layers[t.i].topOf(acts[t.i].pins[t.k], V).project(camera); return { t, x: (V.x * .5 + .5) * W, y: (.5 - V.y * .5) * H } })
    let row = 62
    for (const t of tags) {
      const last = t.i === 5, a = acts[t.i], from = last ? finale + (list ? 2.9 : 2.25) + t.k * .13 : tagTime(a, t.k), layer = layers[last ? t.k : t.i]
      const on = !!layer && u > from && (last || u < a.end - .12)
      t.el.classList.toggle('on', on)
      if (!on) continue
      const right = t.k % 2 === 1, w = t.el.offsetWidth, h = t.el.offsetHeight
      if (last) V.set(right ? 6 : -6, heights[t.k] + .3, right ? -5.4 : 5.4); else layer.topOf(a.pins[t.k], V)
      V.project(camera)
      const x = (V.x * .5 + .5) * W, y = (.5 - V.y * .5) * H
      let left, up
      if (list) { // below the stack, so that nothing is covered
        const edge = (.5 - V.set(6, heights[4], 6).project(camera).y * .5) * H
        left = last ? W / 2 - 104 : (W - w) / 2
        up = edge + 24 + t.k * (last ? 27 : 62)
      } else if (low && !last) { left = 20; up = row; row += h + 10 } else if (last) { left = clamp(right ? x + 34 : x - 34 - w, 12, W - w - 12); up = y - h / 2 } else {
        // Above the thing, or else a little to one side, or higher up.
        const spots = [[0, 34], [w / 2 - 22, 34], [22 - w / 2, 34], [0, 84], [w / 2 - 22, 84], [22 - w / 2, 84], [0, 130], [w * .95, 60], [-w * .95, 60]]
        const fits = spots.map(([dx, dy]) => [clamp(x + dx - w / 2, 12, W - w - 12), clamp(y - h - dy, 70, H - h - 90)])
        const free = ([l, v]) => !placed.some(p => l < p[0] + p[2] + 8 && l + w + 8 > p[0] && v < p[1] + p[3] + 8 && v + h + 8 > p[1])
        const clear = ([l, v]) => !things.some(o => o.t !== t && o.x > l - 30 && o.x < l + w + 30 && o.y > v - 60 && o.y < v + h)
        ;[left, up] = fits.find(p => free(p) && clear(p)) || fits.find(free) || fits[0]
        placed.push([left, up, w, h])
        t.el.style.setProperty('--x', `${clamp(x - left, 14, w - 14).toFixed(1)}px`)
        t.el.style.setProperty('--long', `${Math.max(0, y - up - h - 4).toFixed(1)}px`)
      }
      t.el.style.transform = `translate(${left.toFixed(1)}px, ${up.toFixed(1)}px)`
    }
  }

  const m = new Matrix4()
  function draw() {
    stackAt(u, heights, opens)
    const mood = moodAt(u), narrow = W < H * .9
    shared.uSky.value.copy(mood.sky).multiplyScalar(mood.soft); shared.uGlow.value = mood.glow; shared.uBack.value.copy(mood.back[0])
    lamp.color.copy(mood.sun); lamp.intensity = mood.power
    stage.style.setProperty('--near', mood.back[0].getStyle()); stage.style.setProperty('--far', mood.back[1].getStyle())
    film.classList.toggle('dark', mood.dark); document.body.classList.toggle('night', mood.dark && inView)
    const v = viewAt(u, heights, narrow), spread = v.size > 21
    layers.forEach((l, i) => {
      if (!l) return
      const now = u < finale ? acts.findLastIndex(a => u >= a.start - PEEL) : -1
      l.mesh.position.y = heights[i]
      l.mesh.visible = i === 5 ? u > finale + .9 : u >= finale || heights[i] < 15 && (now < 0 || i >= now - 1)
    })
    names.forEach((_, i) => act(i))

    const asp = W / H, wanted = v.size * .5, halfHigh = narrow ? wanted / asp * .98 : Math.max(wanted * .66, wanted / asp)
    const far = halfHigh / Math.tan(FOV * Math.PI / 360), angle = (v.turn + sx * 7) * Math.PI / 180, tilt = (v.tilt + sy * 4) * Math.PI / 180
    camera.position.set(v.x + far * Math.sin(angle) * Math.cos(tilt), v.y + far * Math.sin(tilt), v.z + far * Math.cos(angle) * Math.cos(tilt))
    camera.lookAt(v.x, v.y, v.z)
    camera.near = Math.max(1, far - 40); camera.far = far + 90
    const lift = narrow ? .05 : H <= 480 ? .075 : .035
    camera.setViewOffset(W, H, 0, H * lift, W, H)
    camera.updateProjectionMatrix(); camera.updateMatrixWorld()
    lamp.aim(v.x * .5, spread && opens[4] > .1 && u < 3 || u > finale && u < finale + 2 ? heights[2] + 2 : v.y * .8, v.z * .5, spread && (u < 3 || u < finale + 2) ? 24 : 11.5)

    // The travelling light and its tail.
    const lit = ramp(acts[0].start + .5, acts[0].start + .62, u) * (1 - ramp(finale + 2.7, finale + 2.9, u))
    sparkAt(u, heights, spark.group.position)
    spark.group.position.y += .06 * sin(clock * 3)
    spark.group.visible = spark.tail.visible = lit > .01
    spark.group.scale.setScalar(Math.max(.001, lit) * clamp(v.size / 9, .7, 2.4))
    spark.halo.material.uniforms.uPower.value = lit * (mood.dark ? .9 : .42)
    shared.uSpark.value.set(spark.group.position.x, spark.group.position.y, spark.group.position.z, lit * (mood.dark ? 1.3 : .5))
    for (let i = 0; i < 14; i++) {
      sparkAt(u - (i + 1) * .011, heights, V)
      const s = Math.max(.001, lit * (1 - (i + 1) / 15)) * spark.group.scale.x
      spark.tail.setMatrixAt(i, m.makeScale(s, s, s).setPosition(V.x, V.y, V.z))
    }
    spark.tail.instanceMatrix.needsUpdate = true
    words()
    if (lazy) { lamp.shadow.autoUpdate = false; lamp.shadow.needsUpdate = count++ % 3 === 0 } // slow device: shadows follow a little later
    renderer.render(scene, camera)
  }

  /* ---- fewer pixels if the device cannot keep up */
  function pace(dt) {
    if (dt > .2 || drawn++ < 40) return
    slow = mix(slow, dt, .04)
    if (slow < .026) return
    if (sharp > 1) { sharp = Math.max(1, sharp * .8); size() } else lazy = true
    slow = .016; drawn = 0
  }

  function tick(now) {
    requestAnimationFrame(tick)
    const dt = Math.min(.25, (now - last) / 1000); last = now
    if (!inView || document.hidden || root.classList.contains('flat')) return
    clock += dt; idle += dt; pace(dt)
    if (playing) {
      const calm = acts.some(a => u > a.show + .3 && u < a.end - .2) ? .72 : 1
      follow = Math.min(total, follow + dt * PACE * calm); goal = follow
      scrollTo({ top: yOf(follow), behavior: 'instant' })
      if (follow >= total) setPlay(false)
    }
    const want = settled(goal), d = want - u, fast = Math.abs(goal - u) > 4
    u += fast ? d : clamp(d * (1 - Math.exp(-dt * (idle > .35 ? 2.6 : 7))), -3.4 * dt, 3.4 * dt)
    sx += (px - sx) * Math.min(1, dt * 3); sy += (py - sy) * Math.min(1, dt * 3)
    draw()
  }

  window.stackFilm = { at(v, seconds = 2) { u = goal = v; clock = seconds; idle = 0; inView = true; draw() }, total, acts, finale, renderer, layers, freeze() { inView = false } }
  draw()
  root.classList.add('ready')
  requestAnimationFrame(tick)
  await add(5)
  window.stackFilm.ready = true
}

if (film) able() ? begin().catch(e => { console.error(e); flat() }) : flat()
