// Small motions that people and robots share.
import { hop, sin } from '../ease.js'

/** Looks around and works with its hands. `busy` from 0 to 1. */
export function robot(L, name, s, seed, look = 0, busy = 0) {
  L.set(`${name}/head`, { ry: look + .1 * sin(s * .9 + seed), rx: .05 * sin(s * 1.3 + seed) + busy * .16, y: .02 * sin(s * 2 + seed) })
  L.set(`${name}/left`, { rx: busy * .22 * sin(s * 11 + seed) })
  L.set(`${name}/right`, { rx: busy * .22 * sin(s * 12.3 + seed + 2) })
}

/** Breathes, looks somewhere, and lifts the right arm (0 down, 1 straight up). */
export function person(L, name, s, { look = 0, down = 0, lift = 0, left = 0 } = {}) {
  L.set(`${name}/head`, { ry: look + .05 * sin(s * .8), rx: down + .03 * sin(s * 1.1), y: .012 * sin(s * 1.6) })
  L.set(`${name}/right`, { rx: -2.5 * lift + .04 * sin(s * 1.6), rz: .25 * lift })
  L.set(`${name}/left`, { rx: -2.5 * left + .04 * sin(s * 1.6 + 1) })
}

/** Scale for something that is not there before `k` starts. */
export const there = k => Math.max(.001, k)
/** A soft jump by `far` with a leap of `high` between a and b. */
export const leap = (a, b, t, high) => high * hop(a, b, t)
