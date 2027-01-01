import { hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { robot } from './figures.js'

/** What each product does while it is shown. `t` runs from 0 to 1. */
const SHOWS = {
  easemylease: (set, t, s) => { set('home/door', { ry: -1.9 * ramp(.3, .6, t) }); set('sign', { rz: .04 * sin(s * 2) }); set('keys', { y: .16 * hop(.3, .9, t) + .02 * sin(s * 1.6), rz: .06 * sin(s * 1.8) }) },
  'smart-home': (set, t, s) => { for (let i = 0; i < 5; i++) { const a = .16 + i * .1; set(`device${i}`, { glow: mix(1, .1, ramp(0, .1, t) * (1 - ramp(a, a + .08, t))) + 1.2 * hop(a, a + .3, t), y: .08 * hop(a, a + .25, t), x: i === 4 ? .12 * sin(s) : 0 }) } },
  myfoodcraving: (set, t, s) => {
    const up = hop(.1, 1.1, t)
    set('lid', { y: .72 * up, rz: -.5 * up, x: .5 * up })
    for (let i = 0; i < 6; i++) set(`food${i}`, { y: (.34 + .14 * (i % 3)) * up * (1 + .12 * sin(s * 2 + i)), ry: s * .6 * up })
  },
  picartist: (set, t) => {
    set('camera', { y: .1 * hop(.1, .4, t), rx: -.1 * hop(.1, .5, t) })
    for (let i = 0; i < 3; i++) { set(`print${i}`, { y: .22 * hop(.2 + i * .12, .55 + i * .12, t) }); set(`print${i}/star`, { s: i === 1 ? 1 : Math.max(.001, t > 0 && t < 1 ? 0 : 1), ry: i === 1 ? 2 * PI * ramp(.5, .8, t) : 0 }) }
  },
  easemydisease: (set, t, s) => set('heart', { s: 1 + .07 * Math.max(0, sin(s * 6)) ** 3 + .06 * hop(.1, .9, t), y: .06 * hop(.1, .9, t) }),
  'ngo-help': (set, t) => { const drop = ramp(.42, .7, t); set('coin', { y: .3 * hop(.05, .45, t) - 1.05 * drop, ry: 4 * PI * ramp(.05, .45, t) + PI / 2 * ramp(.36, .46, t), s: Math.max(.001, 1 - ramp(.64, .72, t)) }); set('box', { y: .05 * hop(.66, .84, t) }) },
  'temporal-framework': (set, t, s) => { set('clock/hand', { rz: -s * .8 - 6 * ramp(0, 1, t) }); for (let i = 0; i < 18; i++) { const k = t > 0 && t < 1 ? ramp(.05 + i * .035, .17 + i * .035, t) : 1; set(`grain${i}`, { y: .95 * (1 - k), s: k > 0 ? 1 : .001 }) } },
  contexthub: (set, t, s) => { set('core', { ry: s * .4 + 3 * t, glow: 1 + .5 * hop(.1, .9, t) }); set('pages', { ry: -s * .22 - 3 * t }) },
  'claude-code-plugins': (set, t, s, L) => {
    robot(L, 'claude-code-plugins/thing/robot', s, 1, 0, .3)
    set('robot/right', { rx: -1.6 * hop(.1, 1, t) })
    for (let i = 0; i < 3; i++) set(`plug${i}`, { y: .24 * hop(.15 + i * .12, .55 + i * .12, t), ry: PI / 2 * ramp(.15 + i * .12, .55 + i * .12, t) })
  },
}

/** How large a product stands in front. The tall ones stay inside the picture. */
const SIZES = { easemylease: 1.42, easemydisease: 1.14, 'temporal-framework': 1.2, 'claude-code-plugins': 1.3, contexthub: 1.36, 'ngo-help': 1.6 }

/** `turns` holds for each product how far its turn has come (0 before, 1 after). `front` is where the shown one stands. */
export function products(L, turns, s, front) {
  for (const { slug, t } of turns) {
    const set = (name, change) => L.set(`${slug}/thing/${name}`, change)
    SHOWS[slug]?.(set, t, s, L)
    const k = ramp(0, .3, t) * (1 - ramp(.76, 1, t)), at = L.byName.get(slug).at
    L.set(`${slug}/thing`, {
      x: (front[0] - at.x) * k, y: front[1] * k + 1.4 * Math.sin(PI * k), z: (front[2] - at.z) * k,
      ry: mix(0, .42, k) + .1 * sin(s * .9) * k, s: mix(1, SIZES[slug] || 1.5, spring(0, .34, t) * (1 - ramp(.76, 1, t))),
    })
  }
}
