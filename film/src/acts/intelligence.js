import { clamp, hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { there } from './figures.js'

const WIDE = ['Our', 'school', 'needs', '40', 'desks', 'by', 'June'].map(w => .18 + .085 * w.length)
const STARTS = WIDE.map((w, i) => -5.75 + WIDE.slice(0, i).reduce((a, b) => a + b + .04, 0) + w / 2)

export function intelligence(L, [words, search, own], s) {
  // Words run into the model, light runs through its layers, and a filled form comes out.
  for (let i = 0; i < 7; i++) {
    const k = clamp((words - .02 - i * .062) / .34)
    L.set(`words/token${i}`, { x: mix(-5.6, -1.7, k) - STARTS[i], y: .12 * Math.abs(sin(k * 12)), s: there(clamp(k * 9) * clamp((1 - k) * 12)) * 1.25 })
  }
  for (let i = 0; i < 6; i++) {
    const run = Math.max(hop(.26 + i * .05, .5 + i * .05, words), .7 * hop(.44 + i * .05, .64 + i * .05, words))
    L.set(`words/layer${i}`, { glow: .8 + 3.2 * run + .25 * sin(s * 3 - i), y: .22 * run, sy: there(spring(.02 + i * .03, .22 + i * .03, words)) })
  }
  for (let i = 0; i < 3; i++) L.set(`words/field${i}`, { s: there(spring(.62 + i * .1, .78 + i * .1, words)), z: .5 * hop(.62 + i * .1, .84 + i * .1, words) })
  L.set('words/done', { s: there(spring(.9, 1, words)) * 1.2 })

  // A request flies in, light runs to its nearest points, and the best one steps out.
  const come = ramp(.04, .34, search)
  L.set('search/cloud', { ry: .22 * sin(s * .25) + .5 * (1 - ramp(0, .8, search)), fade: .55 * ramp(.36, .5, search) * (1 - ramp(.92, 1, search)) })
  L.set('search/cloud/query', { x: -3.6 * (1 - come), y: 2.2 * (1 - come) + .8 * hop(.04, .34, search), z: 2.4 * (1 - come), s: search > 0 ? 1 + .12 * sin(s * 4) : .001 })
  for (let i = 0; i < 5; i++) {
    const a = .36 + i * .05, on = ramp(a, a + .12, search)
    L.set(`search/cloud/link${i}`, { s: there(on) })
    L.set(`search/cloud/near${i}`, { s: 1 + .55 * on + .3 * hop(a + .06, a + .2, search), glow: 1 + 3 * on })
  }
  const best = spring(.66, .86, search)
  L.set('search/match/badge', { s: there(best), x: -2.6 * (1 - ramp(.62, .84, search)), y: 1.6 * hop(.62, .88, search) + .05 * sin(s * 1.7), ry: 2 * PI * ramp(.62, .86, search) })
  L.set('search/match/badge/tick', { s: there(spring(.86, .98, search)) })

  // Photos arrive on the laptop, the best get a star, and the person is lifted out of one.
  const keep = [1, 3, 5], calm = ramp(.5, .62, own)
  for (let i = 0; i < 6; i++) {
    const a = .03 + i * .045, best = keep.includes(i), on = spring(a, a + .18, own)
    L.set(`laptop/photo${i}`, { s: there(on) * (best ? 1 + .06 * calm : 1 - .12 * calm), z: 2 * (1 - ramp(a, a + .18, own)), y: .8 * (1 - ramp(a, a + .18, own)), fade: best ? .25 * calm : .75 * ramp(.36, .46, own) })
    L.set(`laptop/photo${i}/star`, { s: best ? there(spring(.36 + i * .02, .48 + i * .02, own)) : .001, rz: best ? 2 * PI * ramp(.36, .52, own) : 0 })
  }
  const lift = ramp(.72, .92, own)
  L.set('laptop/picture', { s: there(spring(.54, .7, own)), z: .25 * calm })
  L.set('laptop/picture/person', { z: 1.05 * lift, y: .12 * lift + .04 * sin(s * 1.5) * lift, x: .5 * lift, s: 1 + .12 * lift, ry: .16 * lift })
}
