import { hop, ramp, sin } from '../ease.js'
import { person, robot } from './figures.js'

/** `idea` lifts his hand at the start, `proud` waves at the end. */
export function maker(L, [idea, proud], s) {
  const wave = ramp(0, .2, proud)
  person(L, 'me', s, { lift: Math.max(ramp(0, .5, idea), wave) + .05 * sin(s * 5) * wave, look: -.35 * idea + .15 * wave, down: -.12 * idea })
  L.set('me', { y: .5 * hop(.05, .5, proud) })
  for (let i = 0; i < 2; i++) {
    robot(L, `aide${i}`, s, i * 2, .3 * sin(s * .7 + i), .15)
    L.set(`aide${i}`, { y: .7 * hop(.2 + i * .15, .6 + i * .15, proud) + .4 * hop(.4 + i * .1, .9 + i * .1, idea) })
    if (wave) L.set(`aide${i}/right`, { rx: -2.3 * wave + .2 * sin(s * 6 + i) })
  }
}
