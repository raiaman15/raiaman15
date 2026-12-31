import { clamp, hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { person, robot, there } from './figures.js'

const SEATS = [[-2.05, 1.2], [-.15, 2.6], [1.75, 1.6]] // from the column to each helper

export function workshop(L, [brief, context, crew, gate], s) {
  // The plan rolls out, a pencil runs over it, and the three questions stick to it.
  const out = ramp(.04, .4, brief), busy = hop(.34, 1, brief)
  L.set('brief/sheet', { sx: there(out) })
  L.set('brief/roll', { x: 2.84 * out, rz: -22 * out, s: mix(1, .6, out) })
  for (let i = 0; i < 3; i++) L.set(`brief/note${i}`, { s: there(spring(.52 + i * .13, .66 + i * .13, brief)), y: .3 * hop(.5 + i * .13, .68 + i * .13, brief) })
  L.set('brief/pencil', { x: -.6 + .9 * brief + .22 * sin(brief * 46) * busy, z: .2 - .55 * brief + .16 * sin(brief * 31) * busy, y: .02 + .02 * sin(s * 2), rx: .1 * sin(brief * 46) * busy })
  // He bends over the table, and later turns to the button.
  const went = ramp(.55, .95, crew), press = hop(.72, .84, gate)
  L.set('me', { ry: 1.55 * went, x: .22 * went })
  person(L, 'me', s, { down: .2 * (1 - went) + .1 * press, look: -.15 * (1 - went) + .1 * went, lift: .2 * (1 - went) + .03 * sin(brief * 40) * busy + .24 * ramp(.56, .7, gate) - .07 * press, left: .1 })

  // One column of facts, and the same page for every agent.
  L.set('context/core', { ry: s * .3 + 3 * context })
  for (let i = 0; i < 4; i++) L.set(`context/core/page${i}`, { s: there(spring(.02 + i * .06, .26 + i * .06, context)), y: .05 * sin(s * 1.3 + i * 1.6), glow: 1 + 1.2 * hop(.24, .6, context) })
  SEATS.forEach(([x, z], i) => {
    const a = .28 + i * .12, got = ramp(a + .2, a + .3, context), again = ((s * .45 + i * .33) % 1), k = context < 1 ? ramp(a, a + .24, context) : again
    L.set(`context/pulse${i}`, { x: x * k, z: z * k, s: k > .12 && k < .96 ? .9 : .001 })
    robot(L, `context/seat${i}`, s, i * 2, 0, .3 * got)
    L.set(`context/seat${i}`, { y: .16 * hop(a + .18, a + .36, context) })
    L.set(`context/seat${i}/screen`, { s: there(spring(a + .16, a + .32, context)), glow: .2 + 1.1 * got })
  })

  // The planner fills its board. Three others build, side by side.
  for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) {
    const a = .04 + c * .07 + r * .05
    L.set(`crew/task${c}${r}`, { s: there(spring(a, a + .16, crew)), z: .5 * hop(a, a + .2, crew) })
    L.set(`crew/task${c}${r}/tick`, { s: there(spring(.42 + r * .16 + c * .05, .54 + r * .16 + c * .05, crew)) })
  }
  robot(L, 'crew/planner', s, 0, 2.4 * hop(.02, .42, crew), 0)
  L.set('crew/planner/right', { rx: -1.7 * hop(.05, .42, crew) })
  for (let i = 0; i < 3; i++) {
    robot(L, `crew/worker${i}`, s, i * 1.7, 0, crew > .25 && crew < 1 ? 1 : .15)
    for (let j = 0; j < 4; j++) {
      const t = clamp((crew - .28 - j * .15 - i * .04) / .13)
      L.set(`crew/piece${i}${j}`, { y: 1.4 * (1 - t) * (1 - t), s: there(ramp(0, .3, t)), ry: PI * (1 - t) })
    }
  }
  checked(L, gate, s, press)
}

/** A faulty box goes back. A good one waits for his yes, and then it rises to the next layer. */
function checked(L, t, s, press) {
  const back = ramp(.3, .48, t), rise = ramp(.8, 1, t)
  L.set('gate/faulty', { x: -1.25 * ramp(0, .14, t) + 1.5 * back, y: 1.1 * hop(.3, .48, t) - .2 * back, rz: -2 * back, z: .5 * back, s: t > 0 && back < 1 ? 1 - .45 * back : .001 })
  L.set('gate/good', { x: -1.25 * ramp(.36, .5, t) - 2.15 * ramp(.6, .7, t), s: t > .34 ? 1 : .001, y: .45 * rise + .04 * sin(s * 1.5) * rise, ry: .5 * rise })
  const first = hop(.1, .32, t), second = hop(.46, .64, t), look = Math.max(first, second)
  robot(L, 'gate/checker', s, 3, .25 * first * sin(t * 70), 0)
  L.set('gate/checker/lens', { x: .1 + .16 * sin(t * 30) * look, y: -.1 * look, z: .3 * look, rx: -.5 * look })
  L.set('gate/yes', { y: -.05 * press, glow: .7 + 2.4 * hop(.72, 1, t) + .3 * sin(s * 3) * ramp(.6, .7, t) })
}
