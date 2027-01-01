// The camera's way: one smooth curve through all views. It slows down near a view but never stops or jumps.
import { clamp } from './ease.js'

const CALM = .3 // how much slower the camera is at a view than on average

/** Takes keys { u, x, y, z, size, turn, tilt } in order of u and gives a function of u. */
export function wayThrough(keys) {
  const K = keys.map(k => [k.x, k.y, k.z, Math.log(k.size), k.turn, k.tilt]), last = keys.length - 1
  const slope = (i, c) => (K[i + 1][c] - K[i][c]) / (keys[i + 1].u - keys[i].u)
  // The speed at a key is the mean of both sides, held back where the two sides differ much, so that nothing swings past.
  const speed = K.map((_, i) => K[i].map((_, c) => {
    if (i === 0 || i === last) return 0
    const a = slope(i - 1, c), b = slope(i, c), mean = (a + b) / 2, most = 1.6 * Math.min(Math.abs(a), Math.abs(b)) + .12 * Math.max(Math.abs(a), Math.abs(b))
    return clamp(mean, -most, most)
  }))
  return u => {
    let i = keys.findIndex(k => k.u > u) - 1
    if (i < 0) i = u <= keys[0].u ? 0 : last - 1
    const long = keys[i + 1].u - keys[i].u, t = clamp((u - keys[i].u) / long)
    const x = t - CALM * Math.sin(2 * Math.PI * t) / (2 * Math.PI), x2 = x * x, x3 = x2 * x
    const [px, py, pz, zoom, turn, tilt] = K[i].map((a, c) =>
      a * (2 * x3 - 3 * x2 + 1) + speed[i][c] * long * (x3 - 2 * x2 + x) + K[i + 1][c] * (3 * x2 - 2 * x3) + speed[i + 1][c] * long * (x3 - x2))
    return { x: px, y: py, z: pz, size: Math.exp(zoom), turn, tilt }
  }
}

const EVEN = .65 // 0: every beat takes the same scroll, 1: the camera moves the same with every pixel of scroll

/** Gives the beats in which the camera travels far more of the scroll. `busy(u)` is 1 where things move although the camera does not.
    Returns the way from scroll to beat and back, both from 0 to `total`. */
export function evenly(way, total, busy) {
  const N = Math.round(total * 25), far = v => v.size * 2.6, look = v => {
    const a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180, d = far(v)
    return [v.x + d * Math.sin(a) * Math.cos(b), v.y + d * Math.sin(b), v.z + d * Math.cos(a) * Math.cos(b)]
  }
  const speed = Array.from({ length: N }, (_, i) => {
    const a = way(i / N * total), b = way((i + 1) / N * total), p = look(a), q = look(b)
    return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) / far(a)
  })
  const mean = speed.reduce((a, b) => a + b) / N, sums = [0]
  speed.forEach((v, i) => sums.push(sums.at(-1) + (1 - EVEN) + EVEN * Math.max(v / mean, 1.1 * busy(i / N * total))))
  const all = sums[N], find = (from, to) => v => {
    let lo = 0, hi = N
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (from(m) <= v) lo = m; else hi = m }
    return to(lo) + (to(hi) - to(lo)) * clamp((v - from(lo)) / (from(hi) - from(lo)))
  }
  const scroll = i => sums[i] / all * total, beat = i => i / N * total
  return { beatAt: find(scroll, beat), scrollAt: find(beat, scroll) }
}
