import { hop, ramp, sin } from '../ease.js'
import { robot } from './figures.js'

/** `idea`: the helpers look up as it starts to shine. `proud`: they jump and wave at the end. */
export function maker(L, [idea, proud], s) {
  const wave = ramp(0, .2, proud)
  for (let i = 0; i < 2; i++) {
    robot(L, `aide${i}`, s, i * 2, .3 * sin(s * .7 + i) * (1 - idea) + (i ? .5 : -.55) * idea, .15, -.3 * idea)
    L.set(`aide${i}`, { y: .7 * hop(.2 + i * .15, .6 + i * .15, proud) + .4 * hop(.4 + i * .1, .9 + i * .1, idea) })
    if (wave) L.set(`aide${i}/right`, { rx: -2.3 * wave + .2 * sin(s * 6 + i) })
  }
}
