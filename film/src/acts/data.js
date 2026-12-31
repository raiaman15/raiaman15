import { clamp, hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { there } from './figures.js'

export function data(L, [sort, locked, plug, act], s) {
  // Everything falls into the funnel mixed and leaves the machine in order.
  for (let i = 0; i < 28; i++) {
    const t = clamp((sort - (i * 11 % 28) / 28 * .3) / .16)
    L.set(`pipeline/hopper/raw${i}`, { y: 5 * (1 - t) * (1 - t), rx: 4 * (1 - t), ry: 5 * (1 - t), s: t > 0 ? 1 : .001 })
  }
  const run = ramp(.15, 1, sort)
  L.set('pipeline/hopper', { rz: .012 * sin(s * 31) * hop(.1, 1, sort) })
  L.set('pipeline/machine/gear0', { rz: -s * .5 - 9 * run })
  L.set('pipeline/machine/gear1', { rz: s * .68 + 12 * run })
  for (let i = 0; i < 3; i++) {
    const x = (i * .95 + s * .35 + 7 * run) % 2.85
    L.set(`pipeline/block${i}`, { x: x - i * .95, s: sort > .25 ? there(clamp(x * 5) * clamp((2.85 - x) * 5)) : .001 })
  }
  for (let c = 0; c < 3; c++) for (let r = 0, n = 0; r < 3; r++) for (let l = 0; l < 3 - r; l++, n++) {
    const a = .34 + l * .16 + r * .06 + c * .035, t = clamp((sort - a) / .14)
    L.set(`pipeline/tidy${c}${r}${l}`, { y: 3.4 * (1 - t) * (1 - t), s: t > 0 ? 1 : .001 })
  }

  // A wave runs over the 63 locks. One key opens one drawer.
  const into = ramp(.36, .54, locked), quarter = ramp(.56, .64, locked), slide = ramp(.66, .86, locked)
  for (let n = 0; n < 63; n++) {
    const wave = hop((n % 9) * .025 + Math.floor(n / 9) * .03, .2 + (n % 9) * .025 + Math.floor(n / 9) * .03, locked)
    L.set(`cabinet/drawer${n}`, { z: .16 * wave, glow: 1 + 5 * wave + (n === 31 ? 0 : .8 * Math.max(0, sin(s * 1.4 + n * 1.7)) * ramp(.9, 1, locked)) })
  }
  L.set('cabinet/drawer31', { s: .001 })
  L.set('cabinet/key', { x: .2, y: 1.62 * ramp(.24, .42, locked) + .1, z: mix(.5, -1.7, into) + 1.2 * slide, s: .62 * there(ramp(.18, .26, locked)), rx: 1.5 * quarter })
  L.set('cabinet/open', { z: 1.2 * slide })

  // Three assistants plug in, and a wave runs over the 46 tools.
  for (let i = 0; i < 3; i++) {
    const a = .02 + i * .07, go = ramp(.26 + i * .08, .44 + i * .08, plug)
    for (let j = 0; j < 3; j++) L.set(`assistants/chat${i}/message${j}`, { s: there(spring(a + j * .08, a + j * .08 + .14, plug)), z: .25 * hop(a + j * .08, a + j * .08 + .2, plug) })
    L.set(`assistants/chat${i}`, { y: .06 * hop(.4 + i * .08, .56 + i * .08, plug) })
    L.set(`assistants/plug${i}`, { z: -.55 * (1 - go), y: .75 * (1 - go) })
  }
  for (let n = 0; n < 46; n++) {
    const a = .5 + (n % 12) * .022 + Math.floor(n / 12) * .035, idle = Math.max(0, sin(s * 2.6 - (n % 12) * .5 - Math.floor(n / 12) * .7)) * ramp(.95, 1, plug)
    L.set(`assistants/tool${n}`, { y: .5 * hop(a, a + .2, plug) + .05 * idle })
  }
  L.set('assistants/app', { y: .3 * hop(.5, .7, plug) + .22 * hop(.74, .92, plug), s: 1 + .12 * hop(.5, .8, plug) })
  L.set('assistants/app/door', { ry: -1.7 * ramp(.7, .85, plug) })
  steps(L, act, s)
}

/** Sign in, pay, tell someone. */
function steps(L, t, s) {
  const near = ramp(.02, .14, t), into = ramp(.14, .21, t)
  L.set('actions/signin', { x: 1.45 * near, y: .47 * near + .4 * hop(.02, .14, t), z: 1.35 * near - .75 * into, ry: PI / 2 * near, rx: 0, rz: 1.5 * ramp(.22, .28, t) })
  L.set('actions/lock/shackle', { y: .4 * ramp(.28, .34, t), ry: -.7 * ramp(.31, .4, t) })
  L.set('actions/lock', { y: .2 * hop(.27, .4, t) })
  const scan = hop(.4, .62, t)
  L.set('actions/scan', { y: .92 * sin(t * 42) * (scan > 0 ? 1 : 0), s: there(scan), glow: 2 })
  L.set('actions/paid', { s: there(spring(.6, .7, t)) * 1.25, rz: -2 * PI * (1 - ramp(.58, .72, t)) })
  L.set('actions/message', { s: there(spring(.72, .85, t)), y: .08 * sin(s * 1.8), rz: .03 * sin(s * 1.3) })
  for (let i = 0; i < 2; i++) L.set(`actions/message/tick${i}`, { s: there(spring(.86 + i * .06, .93 + i * .06, t)) })
}
