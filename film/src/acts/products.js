import { hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { robot } from './figures.js'

/** What each product does while it is shown. `t` runs from 0 to 1. */
const SHOWS = {
  easemylease: (set, t, s) => { set('home/door', { ry: -1.9 * ramp(.3, .6, t) }); set('sign', { rz: .1 * sin(s * 2) }) },
  'smart-home': (set, t, s) => { for (let i = 0; i < 5; i++) set(`device${i}`, { s: 1 + .6 * hop(.15 + i * .1, .45 + i * .1, t) + .1 * sin(s * 3 + i), glow: 1 + 2 * hop(.15 + i * .1, .5 + i * .1, t) }) },
  myfoodcraving: (set, t, s) => {
    const up = hop(.1, 1.1, t)
    set('lid', { y: 1.15 * up, rz: -.4 * up, x: .5 * up })
    for (let i = 0; i < 5; i++) set(`food${i}`, { y: .55 * up * (1 + .3 * sin(s * 3 + i)), ry: s })
  },
  picartist: (set, t) => {
    set('camera/lens', { rz: PI * ramp(.1, .5, t), z: .2 * hop(.1, .6, t) })
    for (let i = 0; i < 3; i++) { set(`print${i}`, { y: .35 * hop(.2 + i * .12, .6 + i * .12, t) }); set(`print${i}/star`, { s: i === 1 ? 1 + .8 * ramp(.5, .8, t) : Math.max(.001, 1 - ramp(.3, .6, t)), rz: 2 * PI * ramp(.4, .9, t) }) }
  },
  easemydisease: (set, t, s) => set('heart', { s: 1 + .1 * Math.max(0, sin(s * 6)) ** 3 + .12 * hop(.1, .9, t), y: .12 * hop(.1, .9, t) }),
  'ngo-help': (set, t) => { const drop = ramp(.35, .7, t); set('coin', { y: .9 * hop(.05, .5, t) - .8 * drop, ry: 4 * PI * ramp(.05, .5, t), s: Math.max(.001, 1 - ramp(.62, .72, t)) }); set('box', { s: 1 + .1 * hop(.62, .9, t) }) },
  'temporal-framework': (set, t, s) => { set('clock/hand', { rz: -s - 6 * ramp(0, 1, t) }); for (let i = 0; i < 8; i++) { const k = ramp(.1 + i * .08, .3 + i * .08, t); set(`grain${i}`, { y: 1.3 * (1 - k) * (t > 0 ? 1 : 0) }) } },
  contexthub: (set, t, s) => { set('core', { ry: s * .4 + 3 * t, y: .06 * sin(s * 1.6), glow: 1 + hop(.1, .9, t) }); set('pages', { ry: -s * .5 - 4 * t }) },
  'claude-code-plugins': (set, t, s, L) => {
    robot(L, 'claude-code-plugins/thing/robot', s, 1, 0, .3)
    set('robot/right', { rx: -1.8 * hop(.1, 1, t) })
    for (let i = 0; i < 3; i++) set(`plug${i}`, { y: .5 * hop(.15 + i * .12, .6 + i * .12, t), ry: PI / 2 * ramp(.15 + i * .12, .6 + i * .12, t) })
  },
}

/** `turns` holds for each product how far its turn has come (0 before, 1 after). `front` is where the shown one stands. */
export function products(L, turns, s, front) {
  for (const { slug, t } of turns) {
    const set = (name, change) => L.set(`${slug}/thing/${name}`, change)
    SHOWS[slug]?.(set, t, s, L)
    const k = ramp(0, .3, t) * (1 - ramp(.76, 1, t)), at = L.byName.get(slug).at
    L.set(`${slug}/thing`, {
      x: (front[0] - at.x) * k, y: front[1] * k + 1.4 * Math.sin(PI * k), z: (front[2] - at.z) * k,
      ry: mix(0, .42, k) + .1 * sin(s * .9) * k, s: mix(1, 2.05, spring(0, .34, t) * (1 - ramp(.76, 1, t))),
    })
  }
}
