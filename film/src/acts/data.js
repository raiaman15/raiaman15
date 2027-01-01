import { clamp, hop, PI, ramp, sin, spring } from '../ease.js'
import { there } from './figures.js'

export function data(L, [sort, locked, plug, act], s) {
  // Everything falls into the funnel mixed and leaves the machine in order.
  for (let i = 0; i < 28; i++) {
    const t = clamp((sort - (i * 11 % 28) / 28 * .3) / .16)
    L.set(`pipeline/hopper/raw${i}`, { y: 3.6 * (1 - t) * (1 - t), rx: 4 * (1 - t), ry: 5 * (1 - t), s: t > 0 ? 1 : .001 })
  }
  const run = ramp(.15, 1, sort)
  L.set('pipeline/hopper', { rz: .012 * sin(s * 31) * hop(.1, 1, sort) })
  L.set('pipeline/machine/gear0', { rz: -s * .5 - 9 * run })
  L.set('pipeline/machine/gear1', { rz: s * .67 + 12 * run })
  for (let r = 0; r < 7; r++) L.set(`pipeline/machine/jobs${r}`, { glow: .55 + 1.5 * hop(.22 + r * .05, .5 + r * .05, sort) + .35 * Math.max(0, sin(s * 2.4 - r * .9)) })
  for (let i = 0; i < 3; i++) {
    const x = (i * .95 + s * .3 + 7 * run) % 2.85
    L.set(`pipeline/jar${i}`, { x: x - i * .95, s: sort > .25 ? there(clamp(x * 5) * clamp((2.85 - x) * 5)) : .001 })
  }
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) {
    const a = .36 + r * .15 + c * .035, t = ramp(a, a + .16, sort)
    L.set(`pipeline/tidy${r}${c}`, { z: 1.3 * (1 - t), y: .5 * hop(a, a + .16, sort), s: t > 0 ? there(spring(a, a + .16, sort)) : .001 })
  }

  // A wave runs over the 63 locks. One key opens one drawer.
  const into = ramp(.36, .54, locked), quarter = ramp(.56, .64, locked), slide = ramp(.66, .86, locked)
  for (let n = 0; n < 63; n++) {
    const wave = hop((n % 9) * .025 + Math.floor(n / 9) * .03, .2 + (n % 9) * .025 + Math.floor(n / 9) * .03, locked)
    if (n !== 31) L.set(`cabinet/drawer${n}`, { z: .1 * wave })
  }
  L.set('cabinet/key', { x: .5 * (1 - ramp(.24, .44, locked)), y: .5 * (1 - ramp(.24, .44, locked)), z: 1.1 * (1 - into) + .72 * slide, s: there(ramp(.18, .3, locked)), rz: -PI / 2 * quarter })
  L.set('cabinet/open', { z: .72 * slide })

  // Three assistants plug in, and a wave runs over the 46 tools.
  for (let i = 0; i < 3; i++) {
    const a = .02 + i * .07, go = ramp(.26 + i * .08, .44 + i * .08, plug)
    for (let j = 0; j < 2; j++) L.set(`assistants/chat${i}/message${j}`, { s: there(spring(a + j * .16, a + j * .16 + .16, plug)), z: .2 * hop(a + j * .16, a + j * .16 + .22, plug) })
    L.set(`assistants/chat${i}`, { y: .06 * hop(.4 + i * .08, .56 + i * .08, plug) })
    L.set(`assistants/plug${i}`, { z: -.5 * (1 - go), y: .4 * hop(.26 + i * .08, .44 + i * .08, plug) })
  }
  for (let n = 0; n < 46; n++) {
    const a = .5 + (n % 12) * .022 + Math.floor(n / 12) * .035, idle = Math.max(0, sin(s * 2.6 - (n % 12) * .5 - Math.floor(n / 12) * .7)) * ramp(.95, 1, plug)
    L.set(`assistants/tool${n}`, { y: .2 * hop(a, a + .2, plug) + .03 * idle })
  }
  L.set('assistants/app', { y: .16 * hop(.62, .84, plug), s: 1 + .06 * hop(.62, .86, plug) })
  L.set('assistants/app/door', { ry: -1.7 * ramp(.7, .85, plug) })
  steps(L, act, s)
}

/** Sign in, pay, tell someone. */
function steps(L, t, s) {
  const into = ramp(.04, .22, t)
  L.set('actions/signin', { z: 1.5 * (1 - into), y: .5 * (1 - into), x: .4 * (1 - into), s: there(ramp(0, .06, t)), rz: -PI / 2 * ramp(.22, .3, t) })
  L.set('actions/lock/shackle', { y: .26 * ramp(.29, .35, t), ry: -.4 * ramp(.32, .42, t) })
  L.set('actions/lock', { y: .1 * hop(.28, .4, t) })
  const scan = hop(.4, .62, t)
  L.set('actions/scan', { y: .5 * sin(t * 42) * (scan > 0 ? 1 : 0), s: there(scan), glow: 2 })
  L.set('actions/paid', { s: there(spring(.6, .7, t)), ry: -2 * PI * (1 - ramp(.58, .74, t)) })
  L.set('actions/message', { s: there(spring(.72, .85, t)), y: .04 * sin(s * 1.8), rz: .015 * sin(s * 1.3) })
  for (let i = 0; i < 2; i++) L.set(`actions/message/tick${i}`, { s: there(spring(.86 + i * .06, .93 + i * .06, t)) })
}
