// One flick of the wheel, one swipe or one key takes the film one stop on. At the last stop the page scrolls on as usual.
const GAP = 170, SWIPE = 34, AGAIN = 700 // ms between two flicks, pixels of a swipe, ms that a stop shows before a long scroll goes on

/** `film` has: at() the stop it goes to, last, rested() how long it stands still in ms, step(by), jump(stop). */
export function steps(stage, film) {
  const away = down => scrollY > 1 || (down && film.at() === film.last) || (!down && film.at() === 0) // then the page itself scrolls
  let seen = 0, size = 0, stepped = 0

  stage.addEventListener('wheel', e => {
    if (e.ctrlKey || !e.deltaY) return // zooming, or sideways
    const now = e.timeStamp, much = Math.abs(e.deltaY) * (e.deltaMode ? 24 : 1), down = e.deltaY > 0
    const fresh = now - seen > GAP || (much > size * 1.7 + 6 && now - stepped > 420)
    seen = now; size = much
    if (scrollY > 1) return
    if (away(down)) { if (!down || (!fresh && film.rested() < AGAIN)) e.preventDefault(); return }
    e.preventDefault()
    if (fresh || (much > 14 && film.rested() > AGAIN)) { stepped = now; film.step(down ? 1 : -1) }
  }, { passive: false })

  let from = null, ours = null
  stage.addEventListener('touchstart', e => { from = e.touches.length === 1 ? { x: e.touches[0].clientX, y: e.touches[0].clientY } : null; ours = null }, { passive: true })
  stage.addEventListener('touchmove', e => {
    if (!from || e.touches.length > 1) return
    const up = from.y - e.touches[0].clientY
    if (ours === null) ours = Math.abs(up) >= Math.abs(from.x - e.touches[0].clientX) && !away(up > 0)
    if (!ours) return
    e.preventDefault()
    if (ours === 'done' || Math.abs(up) < SWIPE) return
    film.step(up > 0 ? 1 : -1)
    ours = 'done'
  }, { passive: false })

  addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey || scrollY > 1 || (e.key === ' ' && e.target.closest('a, button'))) return
    const by = { ArrowDown: 1, PageDown: 1, ArrowRight: 1, ' ': e.shiftKey ? -1 : 1, ArrowUp: -1, PageUp: -1, ArrowLeft: -1 }[e.key]
    if (e.key === 'Home') film.jump(0)
    else if (e.key === 'End' && film.at() < film.last) film.jump(film.last)
    else if (by && !away(by > 0)) film.step(by)
    else return
    e.preventDefault()
  })
}
