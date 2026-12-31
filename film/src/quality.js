// Keeps the film at the speed of the screen: fewer pixels first, then shadows that follow a little later.
const PIXELS = 3.4e6 // to start with, enough for a sharp picture on a laptop
const LATE = 1 / 52 // seconds for one picture, above which something has to give

export function quality(width, height, phone) {
  const most = Math.min(devicePixelRatio || 1, phone ? 1.75 : 2, Math.max(1, Math.sqrt(PIXELS / (width * height))))
  const steps = [...[1, .8, .64].map(k => ({ sharp: Math.max(1, most * k), shadow: 1 })), { sharp: 1, shadow: 2 }, { sharp: .8, shadow: 3 }]
  let at = 0, times = [], before = 0, useless = 0
  return {
    get now() { return steps[at] },
    /** Give it the time of each picture. Says true when the settings changed. */
    saw(dt) {
      if (dt > .2 || times.push(dt) < 40) return false
      const middle = times.sort((a, b) => a - b)[20]
      times = []
      if (before) { // did the last step help? If not, the device keeps to a slower beat by itself, for example to save power
        useless = middle > before * .93 ? useless + 1 : 0
        before = 0
        if (useless === 2) { at = Math.max(0, at - 2); useless = Infinity; return true }
      }
      if (middle < LATE || at === steps.length - 1 || useless === Infinity) return false
      before = middle; at++
      return true
    },
  }
}
