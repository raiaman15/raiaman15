import { clamp, hop, mix, ramp, sin, spring } from '../ease.js'
import { person, there } from './figures.js'

const KEPT = [[-.75, .24], [.75, .24], [-.75, 1.4], [.75, 1.4]], GOOD = [0, -1, 1, 2, -1, 3] // which shelf place each tool gets

export function foundations(L, [career, model, learn], s) {
  // A stone for each employer drops in, and he jumps up onto it.
  for (let i = 0; i < 5; i++) {
    const t = clamp((career - i * .15) / .22)
    L.set(`career/stone${i}`, { y: 7 * (1 - t) * (1 - t), s: t > 0 ? 1 : .001, sy: t > 0 ? 1 - .1 * hop(.8, 1.4, (career - i * .15) / .22) : .001 })
  }
  let x = 0, y = 7 * (1 - clamp(career / .22)) ** 2, lean = 0
  for (let i = 0; i < 4; i++) { const a = .27 + i * .15, k = ramp(a, a + .16, career); x += 2.06 * k; y += .52 * k + 1.1 * hop(a, a + .16, career); lean += .12 * hop(a, a + .16, career) }
  L.set('career/me', { x, y, rz: -lean, ry: .25 })
  const cheer = hop(.86, 1.25, career)
  person(L, 'career/me', s, { lift: cheer, left: cheer, look: .1 })

  // Points scatter, a line finds its place among them, and the small network lights up.
  for (let i = 0; i < 18; i++) {
    const a = .02 + (i * 7 % 18) * .016, t = ramp(a, a + .16, model)
    L.set(`board/point${i}`, { s: there(spring(a, a + .16, model)), y: (1 - t) * (i % 2 ? 1 : -.8), z: 1.2 * (1 - t) })
  }
  const learned = ramp(.34, .62, model)
  L.set('board/fit', { sx: there(ramp(.3, .42, model)), rz: (1 - learned) * (.55 * Math.cos(model * 34) - .25), glow: 1 + 1.2 * learned })
  ;[3, 4, 4, 2].forEach((n, c) => { for (let r = 0; r < n; r++) {
    const wave = Math.max(hop(.5 + c * .1, .74 + c * .1, model), .5 * Math.max(0, sin(s * 2.4 - c * 1.1 + r * .3)) * ramp(.85, 1, model))
    L.set(`net/node${c}${r}`, { s: there(spring(.12 + c * .06 + r * .02, .34 + c * .06 + r * .02, model)) * (1 + .22 * wave), glow: .7 + 4 * wave })
  } })

  // New tools ride through the tester. The best go on the shelf, the rest in the bin.
  let yes = 0, no = 0
  GOOD.forEach((place, i) => {
    const k = (learn - .02 - i * .12) / .4, ride = clamp(k / .5), fly = ramp(.52, 1, k), test = hop(.3, .62, k)
    if (place < 0) no = Math.max(no, test); else yes = Math.max(yes, test)
    const [tx, ty, tz] = place < 0 ? [1.35, .3, .5] : [3.75 + KEPT[place][0], KEPT[place][1], 0]
    L.set(`learning/tool${i}`, {
      x: mix(4.1 * ride, tx + 4.9, fly), y: mix(0, ty - .46, fly) + (place < 0 ? 1.5 : 2.2) * hop(.52, 1, k), z: mix(0, tz, fly),
      ry: 2 * Math.PI * fly, s: k > 0 ? place < 0 ? mix(1, .7, fly) : 1.12 : .001,
    })
  })
  L.set('learning/good', { glow: .4 + 5 * yes, s: 1 + .5 * yes })
  L.set('learning/bad', { glow: .4 + 5 * no, s: 1 + .5 * no })
  L.set('learning/ray', { sy: .9 + .1 * sin(s * 9), glow: 1 + 2 * Math.max(yes, no) })
}
