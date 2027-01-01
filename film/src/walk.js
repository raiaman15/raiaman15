// The place on the page is the clock of the film. The film follows the hand softly, and it holds at every stop:
// no gesture runs past one before its card was on screen for a moment. A scroll that ends between two stops glides on to the next one.
import { clamp } from './ease.js'

const LONG = matchMedia('(pointer: coarse)').matches ? 250 : 300 // pixels of scroll for one unit of the way
const SEEN = [700, 950], KEEPS = [1300, 2500] // ms that a stop shows before a new gesture leads on, and before the same one does: without and with a text to read
const QUIET = 170, CALM = 600 // ms without scrolling until the film glides on by itself, and until a gesture counts as over
const SPRING = 9, FAST = 1.9 // how closely the film follows, and how many units it makes in a second at most
const NEAR = .05, SLIP = [.07, .13] // units: as good as at a stop, and a scroll so small that the stop pulls it back, without and with a text
const AFTER = 180 // pixels below the last stop in which the picture still stands

/** `places()` gives the stops in units of the way, from 0 on. `limit()` is the last stop that can be shown by now. `reads(k)`: has the stop a text to read? */
export function walk({ film, stage, places, limit, reads, moved }) {
  let stops = [], end = 0, at = 0, goal = 0, speed = 0, lastY = 0
  let kind = '', lastHand = 0, gesture = 0, mean = 0, peak = 0, strong = true, finger = false // the hand
  let pin = -1, pinAt = 0, seat = 0, seatAt = 0, passed = 0 // the stop that holds the scroll, the one that shows, the last one that let go
  let free = true, apart = false, still = 0, way = 1, glide = null, cut = null, wish = -1 // `wish`: a stop that was asked for before its models were here

  const yOf = v => film.offsetTop + v * LONG, inFilm = () => scrollY < yOf(end) + AFTER
  const put = () => { scrollTo({ top: yOf(goal), behavior: 'instant' }); lastY = scrollY }

  function measure() {
    stops = places(); end = stops.at(-1)
    film.style.height = `${end * LONG + AFTER + stage.offsetHeight}px`
  }

  /** Was the stop on screen long enough to go on? */
  function seen(k, now) {
    if (k === passed) return true
    if (k !== seat || Math.abs(at - goal) > NEAR * 2 || now - seatAt < SEEN[+reads(k)]) return false
    return pin !== k || gesture > pinAt || ((kind === 'touch' ? finger : strong) && now - pinAt > KEEPS[+reads(k)])
  }

  /** How far the scroll leads from `goal` towards `to`. */
  function bound(to, now) {
    const down = to > goal, most = stops[limit()]
    for (let n = 0; n < stops.length; n++) {
      const k = down ? n : stops.length - 1 - n, place = stops[k], ahead = down ? place - goal : goal - place
      if (ahead < -.004 || (down ? to <= place : to >= place)) continue // behind us, or not reached yet
      if (down && k === limit() && most < end) { if (seen(k, now)) wish = k + 1; return place } // the models of the next plate are on their way
      if (k === 0 || (!down && place === end) || seen(k, now)) { passed = k; continue }
      if (pin !== k) { pin = k; pinAt = now }
      return place
    }
    return to
  }

  function touched(what, now, fresh) {
    if (fresh) { gesture = now; if (seat >= 0 && now - seatAt > SEEN[+reads(seat)] && Math.abs(at - goal) < NEAR) passed = seat; else if (passed !== seat) passed = -1 }
    kind = what; lastHand = now; glide = null; wish = -1
  }

  addEventListener('wheel', e => {
    if (e.ctrlKey || !e.deltaY) return
    const now = performance.now(), much = Math.abs(e.deltaY) * (e.deltaMode ? 30 : 1)
    const fresh = kind !== 'wheel' || now - lastHand > 180 || (now - gesture > 300 && much > mean * 2.4 + 14) // or the same one runs out
    mean = fresh ? much : mean + (much - mean) * .2; peak = fresh ? much : Math.max(peak, much); strong = much > peak * .5
    moved()
    touched('wheel', now, fresh)
  }, { passive: true })
  addEventListener('touchstart', () => { finger = true; touched('touch', performance.now(), true) }, { passive: true })
  addEventListener('touchmove', moved, { passive: true })
  for (const name of ['touchend', 'touchcancel']) addEventListener(name, () => { finger = false; lastHand = still = performance.now(); if (apart) { apart = false; put() } }, { passive: true })
  addEventListener('click', e => { if (e.target.closest?.('a[href]')) kind = '' }) // a link to a place on the page goes there at once

  addEventListener('scroll', () => {
    const now = performance.now(), y = scrollY, by = (y - lastY) / LONG
    lastY = y
    if (Math.abs(by) < .002) return
    const to = Math.max(0, (y - film.offsetTop) / LONG)
    free = kind === '' || now - lastHand > CALM // the scroll bar, a link or a search on the page
    if (free) { goal = Math.min(to, end); apart = false; if (kind) kind = ''; still = now; way = Math.sign(by); return }
    lastHand = still = now; way = Math.sign(by)
    const far = apart ? goal + by : to, want = by > 0 ? far : Math.min(far, end), held = bound(want, now)
    apart = Math.abs(held - (by > 0 ? to : Math.min(to, end))) > .004
    goal = clamp(held, 0, end)
    if (apart && (!finger || !inFilm())) { apart = false; put() }
  }, { passive: true })

  const nearest = v => stops.reduce((best, p, k) => Math.abs(p - v) < Math.abs(stops[best] - v) ? k : best, 0)

  /** Goes to a stop by itself. Far away the picture goes out for a moment and comes back there. */
  function go(k, slow = 1) {
    k = clamp(k, 0, limit())
    const to = stops[k], far = Math.abs(to - at), now = performance.now()
    kind = ''; passed = -1; apart = false
    if (far > 3.6) { stage.classList.add('cut'); glide = null; cut = { to, at: now } } else glide = { from: goal, to, at: now, long: (380 + Math.abs(to - goal) * 640) * slow }
  }

  /** When the hand rests between two stops, the film goes on to the next one. */
  function settle(now) {
    if (glide || cut || finger || now - still < QUIET || !inFilm() || scrollY > yOf(end) + 2) return
    const last = nearest(goal)
    if (Math.abs(stops[last] - goal) < .004) return
    const back = Math.abs(stops[last] - goal) < SLIP[+reads(last)] ? last : way > 0 ? stops.findIndex(p => p > goal) : stops.findLastIndex(p => p < goal)
    if (back >= 0) glide = { from: goal, to: stops[Math.min(back, limit())], at: now, long: 380 + Math.abs(stops[back] - goal) * 640 }
  }

  /** Called for every picture. Gives the place on the way that the film shows. */
  function step(dt, now) {
    if (wish > 0 && limit() >= wish && !finger) { const k = wish; wish = -1; go(k) }
    if (cut) {
      if (now - cut.at > 200) { at = goal = cut.to; speed = 0; cut = null; put(); stage.classList.remove('cut') }
    } else if (glide) {
      const t = clamp((now - glide.at) / glide.long), soft = t * t * t * (t * (6 * t - 15) + 10)
      goal = glide.from + (glide.to - glide.from) * soft
      if (t >= 1) { glide = null; still = now }
      put()
    } else settle(now)
    // A spring that never swings back. In the hand it is held to a speed at which the things can still be seen moving.
    const w = glide ? 24 : SPRING, most = glide || free ? Infinity : 2 / w * FAST
    const aim = at + clamp(goal - at, -most, most), e = Math.exp(-w * dt), d = at - aim, q = (speed + w * d) * dt
    at = clamp(aim + (d + q) * e, 0, end); speed = (speed - w * q) * e
    const k = nearest(at), here = Math.abs(stops[k] - at) < NEAR ? k : -1
    if (here !== seat) { seat = here; seatAt = now }
    return at
  }

  measure()
  goal = at = clamp((scrollY - film.offsetTop) / LONG, 0, end); lastY = scrollY
  return {
    step, go, inFilm,
    /** The stop that shows or that it is on its way to. */
    get stop() { return nearest(cut ? cut.to : glide ? glide.to : goal) },
    /** For how long it has been resting at its stop, in ms. */
    rested: now => seat >= 0 && !glide && !cut && Math.abs(goal - at) < NEAR ? now - seatAt : 0,
    get at() { return at },
    /** Puts the film at a place at once. */
    set(v) { at = goal = v; speed = 0; glide = cut = null; put() },
    /** The window changed between upright and wide: the same moment `v` lies elsewhere now. */
    fit(v) { measure(); if (inFilm()) { at = goal = v; put() } },
    measure,
    log: () => ({ at, goal, seat, pin, passed, kind, free, apart, glide: !!glide }),
  }
}
