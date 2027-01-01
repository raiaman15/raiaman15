import { clamp, hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { there } from './figures.js'

export function live(L, [release, safe, recover], s) {
  // Four versions roll through the gate and get their tick.
  let gate = 0
  for (let i = 0; i < 4; i++) {
    const base = -4 + i * 1.15, from = -5.7 + (i - 3) * 1.5, x = Math.min(from + 10.6 * ramp(-.1, 1.05, release) + .2, .55 + i * 1.12)
    const near = 1 - clamp(Math.abs(x - .2) / 1.1)
    gate = Math.max(gate, near)
    L.set(`release/parcel${i}`, { x: x - base, s: there(clamp((x + 4.75) * 4)) })
    L.set(`release/parcel${i}/tick`, { s: there(spring(-.3, .35, x)), z: .3 * hop(-.3, .5, x) })
  }
  L.set('release/bar', { rx: 1.3 * clamp(gate * 1.6) })
  for (let i = 0; i < 3; i++) L.set(`release/lamp${i}`, { glow: .25 + 1.9 * clamp(gate * 3 - i) })

  // Glass closes over the data, and what does not belong bounces off.
  for (let i = 0; i < 8; i++) L.set(`security/petal${i}`, { rx: 1.75 * (1 - ramp(.08 + i * .03, .36 + i * .03, safe)) })
  for (let i = 0; i < 3; i++) L.set(`security/store/tier${i}`, { glow: 1 + .6 * hop(.5, 1.1, safe) + .3 * sin(s * 2 + i) })
  L.set('security/shield', { s: there(spring(.52, .7, safe)), z: .9 * (1 - ramp(.52, .72, safe)), y: .03 * sin(s * 1.6), ry: PI * (1 - ramp(.5, .74, safe)) })
  for (let i = 0; i < 4; i++) {
    const a = .3 + i * .12, t = clamp((safe - a) / .3), far = 2.3 + 3.4 * Math.abs(1 - 2 * t) ** 1.2, side = [.5, 1.9, -.2, 1.2][i]
    L.set(`security/stray${i}`, { x: far * sin(side), z: far * Math.cos(side), y: .35 + 1.6 * t * (t > .5 ? 1.4 * (t - .5) + .7 : .7), rx: s * 2, ry: s * 3, s: t > 0 && t < 1 ? 1 : .001 })
  }
  takeover(L, recover, s)
}

const RACKS = [-3, 0, 3] // seen from the switch

/** The middle server fails, the arrow turns, and the requests run to the next one. */
function takeover(L, t, s) {
  const broken = ramp(.3, .36, t) * (1 - ramp(.84, .92, t)), turned = ramp(.42, .54, t)
  for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) {
    const fast = sin(s * (5 + (i * 7 + r * 3) % 5) + i * 2.4 + r), dead = r === 1 ? broken : 0
    L.set(`recovery/rack${r}/blade${i}`, { z: .3 * hop(.02 + r * .05 + i * .015, .24 + r * .05 + i * .015, t), glow: (fast > -.35 ? 1 : .3) * (1 - dead) + (r === 2 ? .8 * hop(.5, .8, t) : 0), fade: dead * .55 })
  }
  L.set('recovery/rack1', { rz: .02 * sin(t * 160) * hop(.28, .44, t) })
  L.set('recovery/rack2', { y: .16 * hop(.52, .7, t) })
  if (broken) L.set('recovery/rack1/eyes', { sy: 1 - .88 * broken }) // it sleeps until it is well again
  for (let i = 0; i < 3; i++) L.set(`recovery/state${i}`, { s: i === 1 && broken > .5 ? .001 : 1, glow: i === (turned > .5 ? 2 : 1) ? 1.6 : .4 })
  L.set('recovery/alarm', { s: there(broken), glow: 1 + sin(s * 7) * .5 })
  L.set('recovery/switch', { ry: -1.02 * turned })
  for (let i = 0; i < 12; i++) {
    const run = (s * .55 + i / 12) % 1, to = RACKS[turned > .5 ? 2 : 1], stop = broken > .3 && turned < .5 ? .5 : 1
    const go = Math.min(run, stop)
    L.set(`recovery/request${i}`, { x: to * go * go * (3 - 2 * go), z: -2.05 * go, y: .05 * sin(run * PI), s: there(clamp(run * 8) * clamp((stop - run) * 8)) })
  }
  for (let i = 0; i < 4; i++) L.set(`backups/copy${i}`, { z: 1.4 * (1 - ramp(.5 + i * .1, .66 + i * .1, t)), s: t > .5 + i * .1 ? 1 : .001 })
}
