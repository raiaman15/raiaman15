import { hop, mix, PI, ramp, sin, spring } from '../ease.js'
import { there } from './figures.js'

export function interfaces(L, [web, home, phones, parts], s) {
  // A real page puts itself together, its keys come out of the screen, and someone taps the button.
  const piece = (name, a) => { const t = ramp(a, a + .2, web); L.set(`web/screen/${name}`, { z: 1.5 * (1 - t), y: .5 * (1 - t), s: there(spring(a, a + .2, web)) }) }
  piece('words', .02); piece('bar', .14); piece('ask', .24); piece('say0', .32); piece('say1', .38)
  const tap = hop(.88, .97, web), button = ramp(.2, .38, web), come = ramp(.66, .86, web)
  L.set('web/screen/button', { z: 1.5 * (1 - button) - .05 * tap, s: there(spring(.2, .38, web)) })
  for (let i = 0; i < 2; i++) {
    const a = .44 + i * .1, t = ramp(a, a + .26, web)
    L.set(`web/screen/key${i}`, { s: there(spring(a, a + .24, web)), z: .5 * hop(a, a + .4, web) + .03 * sin(s * 1.4 + i), rx: -1.6 * (1 - t), rz: .02 * sin(s * 1.1 + i * 2) })
  }
  L.set('web/screen/pointer', { x: mix(1.1, 0, come), y: mix(-1.2, 0, come), z: .5 * (1 - come) - .06 * tap, s: there(ramp(.62, .7, web)) })

  // One codebase opens like a hand of cards into five apps.
  L.set('phones/code', { y: .3 * hop(.02, .3, phones) + .03 * sin(s * 1.2), glow: 1 + 1.2 * hop(0, .4, phones), s: there(spring(0, .18, phones)) })
  for (let i = 0; i < 5; i++) {
    const a = .18 + Math.abs(i - 2) * .08, t = ramp(a, a + .3, phones), fan = i - 2
    L.set(`phones/phone${i}`, { x: -fan * .8 * (1 - t), z: -1.3 * (1 - t), y: .7 * hop(a, a + .3, phones), ry: 1.4 * fan * (1 - t), s: there(spring(a, a + .26, phones)) })
  }

  // The roof lifts, two walls fold down, and the devices light up room by room.
  const open = ramp(.05, .34, home), fold = ramp(.22, .42, home)
  L.set('home/roof', { y: 3 * open, rx: -.12 * open, s: there(1 - ramp(.26, .42, home)) })
  L.set('home/front', { rx: 1.5 * fold }); L.set('home/side', { rz: -1.5 * fold })
  for (let i = 0; i < 6; i++) {
    const a = .44 + i * .075, on = ramp(a, a + .08, home)
    L.set(`home/device${i}`, { glow: .08 + .92 * on + 1.1 * hop(a, a + .24, home) + .1 * sin(s * 2 + i * 1.4) * on, y: .1 * hop(a, a + .2, home), x: i === 5 ? .45 * sin(s * .5) * on : 0, z: i === 5 ? .25 * sin(s * .8) * on : 0 })
  }

  // Controls move, and the same button, in five colours, drops into all five apps.
  L.set('tray/knob', { x: -.36 * (1 - ramp(.06, .2, parts)) })
  const pulled = ramp(.12, .4, parts)
  L.set('tray/slider', { x: 1.35 * pulled + .1 })
  L.set('tray/fill', { sx: 1.35 * pulled + .1 })
  L.set('tray/press', { y: -.05 * hop(.36, .5, parts) })
  for (let i = 0; i < 6; i++) L.set(`tray/swatch${i}`, { ry: (i - 2.5) * -.3 * (1 - ramp(.16, .46, parts)) })
  for (let i = 0; i < 5; i++) {
    const a = .4 + i * .08, t = ramp(a, a + .24, parts)
    L.set(`phones/phone${i}/snap`, { z: -3.2 * (1 - t), y: 1.6 * hop(a, a + .24, parts), x: (.4 - (i - 2) * .6) * (1 - t), s: parts > a ? there(spring(a, a + .16, parts)) : .001 })
  }
}
