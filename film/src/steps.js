// The keys: one press takes the film one stop on. At the first and the last stop the page scrolls as usual.
const BY = { ArrowDown: 1, PageDown: 1, ArrowRight: 1, ' ': 1, ArrowUp: -1, PageUp: -1, ArrowLeft: -1 }

/** `road` is the walk in walk.js, `by(n)` goes n stops on. */
export function steps(road, last, by) {
  addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey || !road.inFilm() || (e.key === ' ' && e.target.closest('a, button'))) return
    const n = e.key === ' ' && e.shiftKey ? -1 : BY[e.key]
    if (!n || (n > 0 && road.stop === last) || (n < 0 && road.stop === 0)) return
    e.preventDefault()
    if (!e.repeat || road.rested(performance.now()) > 250) by(n)
  })
}
