import { clamp, hop, mix, ramp, sin, spring } from '../ease.js'
import { person, robot, there } from './figures.js'

const SEATS = [[-2.05, 1.5], [.2, 2.1], [2.2, 1.2]]

export function workshop(L, [brief, context, crew, gate], s) {
  // The blueprint rolls out and the drawing appears on it.
  const out = ramp(.06, .42, brief)
  L.set('brief/sheet', { sx: there(out) })
  L.set('brief/roll', { x: 3.55 * out, rz: -14 * out, s: mix(1, .72, out) })
  for (let i = 0; i < 9; i++) L.set(`brief/stroke${i}`, { s: there(ramp(.36 + i * .055, .5 + i * .055, brief)) })
  // He stands at the table, and later at the button.
  const went = ramp(.3, .6, crew), press = hop(.7, .82, gate)
  L.set('me', { x: 6.95 * went, z: .05 * went, y: 2 * hop(.3, .6, crew), ry: .5 * went - .2 * (1 - went) })
  if (went < .5) person(L, 'me', s, { down: .28, lift: .16 + .07 * sin(brief * 40) * hop(.3, .95, brief) })
  else person(L, 'me', s, { down: .12, look: .3, lift: .3 * ramp(.6, .7, gate) - .16 * press + .5 * hop(.86, 1.2, gate), left: .5 * hop(.86, 1.2, gate) })

  // One core, five facts, the same page for every agent.
  L.set('context/core', { ry: s * .3 + 3 * context, y: .08 * sin(s * 1.6), s: 1 + .1 * hop(.2, .5, context) })
  for (let i = 0; i < 4; i++) L.set(`context/core/slice${i}`, { y: (i - 1.5) * .16 * (hop(.05, .9, context) + .15), glow: 1 + 2.4 * hop(.1 + i * .06, .4 + i * .06, context) })
  L.set('context/orbit', { ry: -s * .35 - 4 * ramp(0, 1, context), s: there(spring(.02, .3, context)) })
  for (let i = 0; i < 5; i++) L.set(`context/orbit/fact${i}`, { ry: s * .35 + 4 * ramp(0, 1, context) })
  SEATS.forEach(([x, z], i) => {
    const a = .3 + i * .12, go = ramp(a, a + .26, context), got = ramp(a + .22, a + .32, context)
    L.set(`context/page${i}`, { x: x * go, z: (z + 1) * go, y: -.95 * go + 1.3 * hop(a, a + .26, context), ry: 6.28 * go, s: go > 0 && got < 1 ? 1.15 : .001 })
    robot(L, `context/seat${i}`, s, i * 2, 0, .4 * got)
    L.set(`context/seat${i}`, { y: .35 * hop(a + .2, a + .4, context) })
    L.set(`context/seat${i}/screen`, { glow: .3 + 3.4 * got, fade: .8 * (1 - got) })
  })

  // The planner fills its board. Three others build, side by side.
  for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) {
    const a = .04 + c * .07 + r * .05
    L.set(`crew/task${c}${r}`, { s: there(spring(a, a + .16, crew)), z: .5 * hop(a, a + .2, crew) })
    L.set(`crew/task${c}${r}/tick`, { s: there(spring(.42 + r * .16 + c * .05, .54 + r * .16 + c * .05, crew)) })
  }
  robot(L, 'crew/planner', s, 0, 2.6 * hop(.02, .42, crew), 0)
  L.set('crew/planner/right', { rx: -1.7 * hop(.05, .42, crew) })
  for (let i = 0; i < 3; i++) {
    robot(L, `crew/worker${i}`, s, i * 1.7, 0, crew > .25 && crew < 1 ? 1 : .15)
    for (let j = 0; j < 4; j++) {
      const t = clamp((crew - .28 - j * .15 - i * .04) / .13)
      L.set(`crew/piece${i}${j}`, { y: 1.8 * (1 - t) * (1 - t), s: t > 0 ? 1 : .001, ry: 1.5 * (1 - t) })
    }
  }
  checked(L, gate, s, press)
}

/** A faulty part goes back. A good one waits for his yes. */
function checked(L, t, s, press) {
  const back = ramp(.32, .5, t)
  L.set('gate/faulty', { x: -.6 + 1.6 * ramp(0, .16, t) - 3.2 * back, y: 1.9 * hop(.32, .5, t), rz: 3 * back, s: t > 0 && back < 1 ? 1 - .5 * back : .001 })
  L.set('gate/good', { x: -2.8 + 1.6 * ramp(.38, .52, t) + 1.35 * ramp(.62, .7, t) + 2.1 * ramp(.8, 1, t), s: t > .36 ? 1 : .001, y: .35 * hop(.84, 1, t) })
  const first = hop(.12, .34, t), second = hop(.48, .66, t), look = Math.max(first, second)
  robot(L, 'gate/checker', s, 3, .5 * first * sin(t * 90) * .5, 0)
  L.set('gate/checker/lens', { x: .25 * sin(t * 40) * look, y: .28 * look, z: .5 * look, rx: -.2 * look })
  L.set('gate/yes', { y: -.13 * press, glow: 1 + 5 * hop(.74, 1, t) })
  L.set('gate/bar', { rx: 1.25 * ramp(.78, .88, t) })
}
