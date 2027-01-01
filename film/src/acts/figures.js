// Small motions that the helpers share.
import { hop, sin } from '../ease.js'

/** Looks around and works with its hands. `busy` from 0 to 1, `up` how far it looks up. */
export function robot(L, name, s, seed, look = 0, busy = 0, up = 0) {
  L.set(`${name}/head`, { ry: look + .1 * sin(s * .9 + seed), rx: up + .05 * sin(s * 1.3 + seed) + busy * .16, rz: .05 * sin(s * .7 + seed * 2), y: .02 * sin(s * 2 + seed) })
  L.set(`${name}/left`, { rx: busy * .22 * sin(s * 11 + seed) })
  L.set(`${name}/right`, { rx: busy * .22 * sin(s * 12.3 + seed + 2) })
}

/** Scale for something that is not there before `k` starts. */
export const there = k => Math.max(.001, k)
/** A soft jump by `far` with a leap of `high` between a and b. */
export const leap = (a, b, t, high) => high * hop(a, b, t)
