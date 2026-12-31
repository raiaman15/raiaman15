import { hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { there } from './figures.js'

export function interfaces(L, [web, home, phones, parts], s) {
  // The page puts itself together, the house steps out, and someone taps the button.
  const piece = (name, a, high = 0) => { const t = ramp(a, a + .2, web); L.set(`web/${name}`, { z: 3.4 * (1 - t), y: high * (1 - t), s: there(spring(a, a + .2, web)) }) }
  piece('hero', .02, 1); piece('words', .1, 1); piece('second', .24)
  for (let i = 0; i < 4; i++) piece(`card${i}`, .2 + i * .06, -.6)
  const tap = hop(.84, .94, web), button = ramp(.18, .38, web)
  L.set('web/button', { z: 3.4 * (1 - button) - .13 * tap, s: there(spring(.18, .38, web)) * (1 - .06 * tap) })
  L.set('web/listing', { s: there(spring(.44, .66, web)) * 1.12, z: .35 * ramp(.44, .66, web) })
  L.set('web/listing/door', { ry: -1.8 * ramp(.9, 1, web) })
  const come = ramp(.6, .82, web)
  L.set('web/pointer', { x: mix(3.4, .2, come), y: mix(-1.6, 0, come), z: mix(1.6, 0, come) - .16 * tap, s: there(ramp(.56, .64, web)) })

  // One codebase opens like a hand of cards into five apps.
  L.set('phones/code', { y: .5 * hop(.02, .3, phones), s: 1 + .12 * hop(.02, .34, phones), glow: 1 + 2 * hop(0, .4, phones), ry: 2 * PI * ramp(.02, .34, phones) })
  for (let i = 0; i < 5; i++) {
    const a = .16 + Math.abs(i - 2) * .07, t = ramp(a, a + .3, phones), fan = i - 2
    L.set(`phones/phone${i}`, {
      x: -fan * 1.25 * (1 - t), z: 1.7 * (1 - t), y: 1.5 * hop(a, a + .3, phones) + .14 * Math.max(0, sin(s * 1.6 - i * .8)) * t,
      ry: 2 * PI * t, s: there(spring(a, a + .24, phones)),
    })
  }

  // The roof lifts, two walls fold down, and the devices light up room by room.
  const open = ramp(.05, .36, home), fold = ramp(.24, .46, home)
  L.set('home/roof', { y: 4.6 * open, rx: -.2 * open, s: there(1 - ramp(.3, .48, home)) })
  L.set('home/front', { rx: 1.5 * fold }); L.set('home/side', { rz: -1.5 * fold })
  for (let i = 0; i < 6; i++) {
    const a = .46 + i * .07, on = spring(a, a + .12, home)
    L.set(`home/device${i}`, { s: there(on) * (1 + .5 * hop(a, a + .24, home) + .14 * sin(s * 3 + i * 1.4)), glow: 1 + 2.5 * hop(a, a + .3, home) })
  }

  // Controls move, and copies of one part snap into all five phones.
  L.set('tray/knob', { x: -.6 * (1 - ramp(.06, .2, parts)) })
  L.set('tray/slider', { x: mix(-1.5, 1.1, ramp(.12, .4, parts)), s: 1 + .2 * hop(.12, .4, parts) })
  L.set('tray/fill', { sx: (.6 + 2.6 * ramp(.12, .4, parts)) / 2.1 })
  L.set('tray/press', { y: -.08 * hop(.38, .5, parts) })
  for (let i = 0; i < 5; i++) {
    const a = .36 + i * .07, t = ramp(a, a + .26, parts)
    L.set(`tray/swatch${i}`, { y: .4 * hop(.2 + i * .05, .42 + i * .05, parts), ry: PI / 2 * ramp(.2 + i * .05, .42 + i * .05, parts) })
    L.set(`tray/snap${i}`, { x: (-1.45 + i * .5) * t, y: -.04 * t + 2.1 * hop(a, a + .26, parts), z: (3.24 + .096 * (i - 2) ** 2) * t, rx: PI / 2 * t, ry: 2 * PI * hop(a, a + .4, parts) * (t < 1 ? 1 : 0), s: parts > a ? mix(1, 1.45, t) : .001 })
  }
}
