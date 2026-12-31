// What each layer does. `p` holds how far each beat has played (0 to 1), `show` the closing view, `s` the seconds.
// Most of it follows the scroll, so it also runs backwards. Only idle motion (wind, fans, lamps) follows the clock.
import { clamp, cos, hop, mix, PI, ramp, sin, spring } from './ease.js'

function robot(L, name, s, seed, look = 0, busy = 0) {
  L.set(`${name}/head`, { ry: look + .1 * sin(s * .9 + seed), rx: .05 * sin(s * 1.3 + seed) + busy * .16, y: .02 * sin(s * 2 + seed) })
  L.set(`${name}/left`, { rx: busy * .22 * sin(s * 11 + seed) })
  L.set(`${name}/right`, { rx: busy * .22 * sin(s * 12.3 + seed + 2) })
}

function interfaceAct(L, [web, phone, products, system], show, s) {
  // The pointer comes in, taps, and the tap becomes the light that travels on.
  const come = ramp(.02, .42, web), tap = hop(.46, .62, web), leave = ramp(.72, 1, web)
  L.set('pointer', { x: mix(0, .55, come) + leave * 1.6, y: mix(0, -.12, come) + leave * .9, z: mix(0, -.42, come) + .4 * hop(0, .42, web) - tap * .16 + leave * .3, rz: -.12 * hop(0, .42, web) })
  L.set('button', { z: -.13 * tap, s: 1 - .05 * tap })
  L.set('listing', { z: .5 * hop(.05, .95, web), s: 1 + .14 * hop(.05, .95, web) })
  for (let i = 0; i < 4; i++) L.set(`card${i}`, { ry: 2 * PI * ramp(.12 + i * .09, .5 + i * .09, web), z: .35 * hop(.12 + i * .09, .5 + i * .09, web) })
  L.set('phone', { y: .55 * hop(.05, .55, phone), ry: .22 * hop(.05, 1, phone) + .02 * sin(s) })
  L.set('phone/dish', { rz: -2 * PI * ramp(.1, .8, phone) - s * .15, s: 1 + .16 * hop(.1, .9, phone), z: .18 * hop(.1, .9, phone) })
  L.set('phone/order', { z: -.07 * hop(.66, .84, phone) })
  L.set('home', { y: .3 * hop(.05, .5, products), s: 1 + .06 * hop(.05, .5, products) })
  L.set('home/door', { ry: -1.9 * Math.max(ramp(.2, .5, products) * (1 - ramp(.4, .9, system)), show) })
  for (let i = 0; i < 3; i++) L.set(`tree${i}`, { rz: .05 * sin(s * 1.1 + i * 2), sy: 1 + .12 * hop(.1 + i * .08, .5 + i * .08, products) })
  for (let i = 0; i < 3; i++) L.set(`lesson/book${i}`, { ry: (i - 1) * .35 * hop(.3, .95, products), y: i * .16 * hop(.3, .95, products) })
  const throwCap = hop(.34, .92, products)
  L.set('lesson/cap', { y: 1.9 * throwCap, ry: 2 * PI * ramp(.34, .92, products), rz: .35 * throwCap })
  L.set('lesson/cap/tassel', { rz: .25 * sin(s * 2.2) + .8 * throwCap })
  L.set('video/play', { s: 1 + .07 * sin(s * 2.6) })
  L.set('chat', { y: .12 * sin(s * 1.2) })
  for (let i = 0; i < 3; i++) L.set(`chat/dot${i}`, { y: .13 * Math.max(0, sin(s * 4 - i * .7)) })
  const slide = mix(-.7, .85, ramp(.3, .72, system))
  L.set('knob', { x: -.58 * (1 - ramp(.08, .28, system)) })
  L.set('slider', { x: slide, s: 1 + .15 * hop(.3, .72, system) })
  L.set('fill', { sx: (1.65 + slide) / 1.65 })
  L.set('press', { y: -.07 * hop(.74, .9, system) })
  for (let i = 0; i < 5; i++) L.set(`swatch${i}`, { y: .42 * hop(.42 + i * .07, .7 + i * .07, system), ry: PI / 2 * ramp(.42 + i * .07, .7 + i * .07, system) })
}

const HUB = [-.6, -.7], DESKS = [[-4.5, -2.5], [-4.65, .4], [2.7, -3.35], [-2.4, 2.1], [4.7, -2.2], [3.75, .7]]

function agentsAct(L, [plan, work, check, gate], show, s) {
  const tasks = ['00', '01', '02', '10', '11', '20', '21', '22']
  tasks.forEach((t, i) => {
    const k = spring(.08 + i * .08, .3 + i * .08, plan)
    L.set(`task${t}`, { s: Math.max(.001, k), z: .5 * hop(.08 + i * .08, .3 + i * .08, plan) })
    if (t[0] === '2') L.set(`task${t}/tick`, { s: Math.max(.001, spring(.5 + i * .04, .72 + i * .04, work)) })
  })
  robot(L, 'planner', s, 0, 2.6 * hop(.05, .75, plan), 0)
  L.set('planner/right', { rx: -1.7 * hop(.1, .8, plan) })
  L.set('planner', { y: .12 * hop(0, .4, plan) })
  const busy = hop(-.1, 1.1, work) * (work > 0 && work < 1 ? 1 : 0)
  for (let i = 0; i < 5; i++) {
    robot(L, `worker${i}`, s, i * 1.7, 0, Math.max(busy, .25 + show * .6))
    L.set(`worker${i}`, { y: .3 * hop(.05 + i * .08, .3 + i * .08, work) })
    // A page goes out from the planner and comes back done.
    const go = ramp(.02 + i * .05, .42 + i * .05, work), home = ramp(.55 + i * .04, .95, work), way = mix(-.35, .62, go) - home * .85
    move(L, i, way, .5 * hop(.02 + i * .05, .42 + i * .05, work) + .5 * hop(.55 + i * .04, .95, work), work)
  }
  move(L, 5, mix(-.4, .7, ramp(0, .3, check)), .4 * hop(0, .3, check), check)
  robot(L, 'checker', s, 3, -.35 * hop(.1, .9, check), 0)
  const sweep = hop(.12, .82, check)
  L.set('checker/lens', { x: 1.1 * sweep + .3 * sin(check * 14) * sweep, y: .1 * sweep, z: .75 * sweep, rx: -.55 * sweep })
  L.set('papers/verdict', { y: .75 * hop(.2, .85, check), rx: .5 * hop(.2, .85, check) })
  L.set('papers/verdict/stamp', { s: Math.max(.001, spring(.66, .8, check)), y: .5 * hop(.6, .76, check) })
  for (let i = 0; i < 9; i++) L.set(`papers/sheet${i}`, { ry: .1 * sin(check * 9 + i) * sweep })
  const pressed = hop(.3, .5, gate)
  L.set('gate/person/arm', { rx: .5 * hop(.18, .34, gate) - .12 * pressed })
  L.set('gate/person', { rx: -.05 * pressed, y: .1 * hop(.55, .8, gate) })
  L.set('gate/yes', { y: -.1 * pressed })
  L.set('gate/bar', { rz: 1.25 * ramp(.44, .66, gate) })
  for (let i = 0; i < 5; i++) L.set(`notebook/bar${i}`, { sy: mix(.12, 1, spring(.02 + i * .05, .25 + i * .05, show)) + .03 * sin(s * 2 + i) })
}

function move(L, i, way, high, on) {
  const [x, z] = DESKS[i], at = .56
  L.set(`doc${i}`, { x: (x - HUB[0]) * (way - .06 - at + .5), z: (z - HUB[1]) * (way - .06 - at + .5), y: .2 + high * 1.3, ry: high, s: on > 0 && on < .995 ? 1 : .001 })
}

function servicesAct(L, [call, serve, tools, sign], show, s) {
  for (const c of [0, 1]) for (let i = 0; i < 3; i++) {
    const a = .06 + c * .1 + i * .14
    L.set(`chat${c}/message${i}`, { s: Math.max(.001, spring(a, a + .2, call)), z: .3 * hop(a, a + .25, call) })
  }
  L.set('chat0', { y: .04 * sin(s * 1.4) })
  L.set('chat1', { y: .04 * sin(s * 1.4 + 2) })
  const plugIn = ramp(.5, .9, call)
  L.set('plug0', { x: -.42 * plugIn, z: -.18 * plugIn, y: .25 * hop(.5, .9, call) })
  L.set('plug1', { x: .72 * plugIn, y: .25 * hop(.5, .9, call) })
  const lift = hop(.02, .98, serve)
  for (let i = 0; i < 3; i++) L.set(`tier${i}`, { y: i * .42 * lift, ry: (i - 1) * .5 * ramp(.1, .8, serve) * (1 - ramp(.6, 1, serve)), glow: 1 + 1.2 * hop(.15 + i * .2, .5 + i * .2, serve) + .3 * sin(s * 3 + i) })
  L.set('crown', { y: 1.35 * lift + .05 * sin(s * 2) })
  L.set('crown/bolt', { ry: 2 * PI * ramp(.1, .9, serve) + .2 * sin(s) })
  for (let n = 0; n < 46; n++) {
    const wave = (n % 8) * .045 + Math.floor(n / 8) * .06, on = hop(.08 + wave, .34 + wave, tools)
    L.set(`tools/key${n}`, { y: .55 * on - .1 * hop(.34 + wave, .44 + wave, tools) + (show ? .12 * show * Math.max(0, sin(s * 3 - wave * 12)) : 0) })
  }
  // The key flies up in front of the hole, goes in and turns.
  const near = ramp(.03, .3, sign), into = ramp(.32, .46, sign), quarter = ramp(.48, .6, sign)
  L.set('key', { x: 1.27 * near, y: .57 * near + .5 * hop(.03, .3, sign), z: .95 * near - .85 * into, ry: 2.06 * near, rx: 1.4 * quarter })
  L.set('lock/shackle', { y: .42 * ramp(.6, .72, sign), ry: -.7 * ramp(.66, .84, sign) })
  L.set('lock', { y: .14 * hop(.5, .75, sign) })
  L.set('globe/world', { ry: s * .25 })
  for (let i = 0; i < 3; i++) { const run = (s * .35 + i * 2) % 6; L.set(`mail${i}`, { x: run - .2 - i * 2, s: clamp(run * 3) * clamp((5.6 - run) * 3) || .001 }) }
}

const BELT = 4.0

function dataAct(L, [mess, sort, keep, answer], show, s) {
  for (let i = 0; i < 34; i++) {
    const a = (i * 7 % 34) / 34 * .6, fall = clamp((mess - a) / .3)
    L.set(`hopper/raw${i}`, { y: 5.5 * (1 - fall) * (1 - fall) + .25 * hop(.8, 1.2, fall), ry: 5 * (1 - fall), rx: 3 * (1 - fall), s: fall > 0 ? 1 : .001 })
  }
  L.set('hopper', { ry: .03 * sin(s * 9) * hop(0, 1.6, sort) })
  const spin = sort * 7 + s * .5
  L.set('machine/gear0', { rz: spin })
  L.set('machine/gear1', { rz: -spin * 1.35 + .3 })
  L.set('machine', { sy: 1 + .035 * sin(sort * 40) * hop(0, 1, sort) })
  for (let i = 0; i < 4; i++) {
    const run = (sort * 6 + s * .22 + i * 1.12) % (BELT + .5)
    L.set(`block${i}`, { x: run - i * 1.12, s: clamp(run * 2.5) * clamp((BELT + .4 - run) * 3) || .001 })
  }
  for (let i = 0; i < 5; i++) L.set(`step${i}/tick`, { s: Math.max(.001, spring(.15 + i * .16, .35 + i * .16, sort)), y: .3 * hop(.15 + i * .16, .35 + i * .16, sort) })
  for (const p of L.parts) if (p.name.startsWith('tidy')) {
    const [col, row, level] = [...p.name.slice(4)].map(Number), a = .02 + col * .075 + row * .05 + level * .1
    const t = clamp((keep - a) / .28)
    L.set(p.name, { y: 4.5 * (1 - t) * (1 - t) + .16 * hop(.75, 1.15, t), s: t > 0 ? 1 : .001 })
  }
  for (const [store, tiers] of [['store0', 4], ['store1', 3]]) for (let i = 0; i < tiers; i++) L.set(`${store}/tier${i}`, { y: i * .3 * hop(.2, .95, keep), glow: 1 + .5 * sin(s * 2 + i) })
  for (let i = 0; i < 6; i++) L.set(`dashboard/bar${i}`, { sy: Math.max(.02, spring(.05 + i * .07, .4 + i * .07, answer)) })
  L.set('dashboard/trend', { sx: Math.max(.001, ramp(.35, .93, answer)), sy: Math.max(.001, ramp(.35, .93, answer)) })
  L.set('dashboard/share', { rz: -2 * PI * ramp(.2, .9, answer), s: mix(.6, 1, spring(.15, .6, answer)) })
}

function infraAct(L, [check, ship, run, recover], show, s) {
  for (let i = 0; i < 4; i++) {
    const from = [-3.1, -1.5, 1.9, 3.4][i], start = -3.5 + (3 - i) * -1.55, x = start + 8.6 * check, there = check > 0 ? x : start
    const at = clamp(there, -3.5, 9), end = [-1.05, .55, 2.05, 3.5][i], to = Math.min(at, end)
    L.set(`parcel${i}`, { x: to - from, s: there < -3.6 ? .001 : 1, y: .06 * hop(0, 1, (check * 9 + i) % 1) * (check < 1 && check > 0 ? 1 : 0) })
    L.set(`parcel${i}/tick`, { s: Math.max(.001, spring(.35, 1.25, to)), z: .25 * hop(.35, 1.25, to) })
  }
  // The crane fetches a container from the left and sets it on the pile.
  const swing = ramp(.2, .72, ship), down = ramp(.74, .92, ship), up = ramp(.02, .2, ship), back = ramp(.93, 1, ship)
  const angle = mix(-.95, 0, swing), reach = 3.1, cx = -sin(angle) * -reach, cz = cos(angle) * reach
  const high = mix(mix(-1.27, 2.4, up), 0, down)
  L.set('crane/jib', { ry: angle })
  const hook = mix(high + 1.25 + .62 + 1.27 - (.62 + 4.95) - .05, -1.2, back)
  L.set('crane/jib/hook', { y: hook + .72 })
  L.set('crane/jib/rope', { sy: Math.max(.1, (.55 - hook) / 1.35) })
  L.set('cargo', { x: cx, y: high, z: cz - reach, ry: angle * .6 })
  for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) {
    const a = .06 + r * .12 + (8 - i) * .05, fast = sin(s * (5 + (i * 7 + r * 3) % 5) + i * 2.4 + r)
    const broken = r === 1 ? ramp(.08, .16, recover) * (1 - ramp(.62 + i * .025, .68 + i * .025, recover)) : 0
    L.set(`rack${r}/blade${i}`, { z: .75 * hop(a, a + .3, run), glow: (fast > -.35 ? 1.15 : .25) * (1 - broken), fade: broken * .5 })
  }
  L.set('rack1', { rz: .02 * sin(recover * 90) * hop(.08, .3, recover), y: .12 * hop(.62, .95, recover) })
  L.set('fan/blades', { rz: -s * 5 })
  L.set('shield', { y: .1 * sin(s * 1.5) + .4 * hop(.2, .8, recover), s: 1 + .22 * hop(.2, .8, recover), ry: 2 * PI * ramp(.22, .7, recover) })
  for (let i = 0; i < 3; i++) { const go = hop(.3 + i * .09, .72 + i * .09, recover); L.set(`copy${i}`, { y: go * (1.6 - i * .2), z: -go * .6, x: go * .9, glow: 1 + go }) }
  L.set('cloud', { y: .16 * sin(s * .9), x: .12 * sin(s * .6) })
  L.set('cloud/arrow', { y: .1 * sin(s * 3) })
}

function ownerAct(L, [land, run], show, s) {
  for (let i = 0; i < 5; i++) {
    robot(L, `aide${i}`, s, i * 2, .2 * sin(s * .7 + i), .15)
    L.set(`aide${i}`, { y: .5 * hop(.08 + i * .14, .3 + i * .14, run) })
    L.set(`aide${i}/right`, { rx: -2.3 * hop(.05 + i * .14, .42 + i * .14, run) })
  }
  const yes = hop(.72, .9, run)
  L.set('me/arm', { rx: -.9 * hop(.1, .62, run) + .05 * sin(s * 2) })
  L.set('me', { y: .03 * sin(s * 1.6), rz: .015 * sin(s) })
  L.set('yes', { y: -.09 * yes })
  L.set('tree0', { rz: .02 * sin(s) })
}

export const ACTS = { interface: interfaceAct, agents: agentsAct, services: servicesAct, data: dataAct, infra: infraAct, owner: ownerAct }
