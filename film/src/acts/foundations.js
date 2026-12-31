import { clamp, hop, mix, ramp, sin, spring } from '../ease.js'
import { person, there } from './figures.js'

const KEPT = [[-.71, .19], [.71, .19], [-.71, 1.25], [.71, 1.25]], GOOD = [-1, 0, 1, -1, 2, 3] // which shelf place each tool gets

export function foundations(L, [career, model, learn], s) {
  // The stones rise out of the ground one after the other, and he comes up on the last one.
  for (let i = 0; i < 6; i++) {
    const t = ramp(i * .11, i * .11 + .34, career)
    L.set(`career/stone${i}`, { y: -(1.2 + i * .42) * (1 - t) + .07 * hop(.6, 1, t), s: t > 0 ? 1 : .001 })
  }
  person(L, 'career/stone5/me', s, { look: -.5 * (1 - ramp(.75, 1, career)) - .15, left: .12, lift: .16 * ramp(.7, 1, career) })

  // Points scatter, a line finds its place among them, and the small network lights up.
  for (let i = 0; i < 22; i++) {
    const a = .02 + (i * 7 % 22) * .013, t = ramp(a, a + .16, model)
    L.set(`board/point${i}`, { s: there(spring(a, a + .16, model)), y: (1 - t) * (i % 2 ? .8 : -.6), z: .9 * (1 - t) })
  }
  const learned = ramp(.34, .62, model)
  L.set('board/fit', { sx: there(ramp(.3, .42, model)), rz: (1 - learned) * (.4 * Math.cos(model * 34) - .2), glow: 1 + .6 * learned })
  ;[3, 5, 5, 2].forEach((n, c) => { for (let r = 0; r < n; r++) {
    const wave = Math.max(hop(.5 + c * .1, .74 + c * .1, model), .45 * Math.max(0, sin(s * 2.4 - c * 1.1 + r * .3)) * ramp(.85, 1, model))
    L.set(`net/node${c}${r}`, { s: there(spring(.12 + c * .06 + r * .02, .34 + c * .06 + r * .02, model)) * (.92 + .3 * wave), glow: .5 + 2.6 * wave })
  } })

  // New tools ride through the tester. The best go on the shelf, the rest in the bin.
  let yes = 0, no = 0
  GOOD.forEach((place, i) => {
    const k = (learn - .02 - i * .12) / .4, ride = clamp(k / .5), fly = ramp(.52, 1, k), test = hop(.3, .62, k)
    if (place < 0) no = Math.max(no, test); else yes = Math.max(yes, test)
    const [tx, ty, tz] = place < 0 ? [.55 + .1 * i / 3, .1 + .16 * i / 3, .35] : [3.35 + KEPT[place][0], KEPT[place][1], .05]
    L.set(`learning/tool${i}`, {
      x: mix(4.1 * ride, tx + 4.9, fly), y: mix(0, ty - .5, fly) + (place < 0 ? .9 : 1.7) * hop(.52, 1, k), z: mix(0, tz, fly),
      rz: place < 0 ? -1.4 * fly : 0, s: k > 0 ? place < 0 ? mix(1, .62, fly) : 1 : .001,
    })
  })
  L.set('learning/good', { glow: .3 + 3 * yes })
  L.set('learning/bad', { glow: .3 + 3 * no })
  L.set('learning/ray', { sy: .9 + .1 * sin(s * 9), glow: 1 + 2 * Math.max(yes, no) })
}
