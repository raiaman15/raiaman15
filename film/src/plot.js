// The order of the film: which layer when, where the camera looks, how light it is.
// One unit is one beat. `at` is what the camera looks at (right, up, towards the viewer), `size` how wide a piece it shows,
// `turn` and `tilt` where it stands, in degrees. `spark` is where the travelling light waits.
const cam = (at, size, turn, tilt = 28) => ({ at, size, turn, tilt })

export const LAYERS = [
  {
    name: 'interface', back: ['#fff3d3', '#f3dca0'], sky: '#fffaf0', soft: .9, sun: '#fff3dc', power: 2.7, glow: 1,
    whole: cam([0, .7, 0], 21.5, 45, 30),
    beats: [
      { ...cam([-.7, 3, -3.4], 9.4, 24, 16), spark: [0, 2.95, -2.75] },
      { ...cam([4.6, 2.5, .9], 6.4, 33, 14), spark: [4.45, 1.15, 1.15] },
      { ...cam([-1.2, 1.8, 3], 10.4, 36, 24), spark: [-3.4, 1.1, 4.1] },
      { ...cam([.6, .9, .4], 5.4, 30, 42), spark: [2, 1.2, 1.5] },
    ],
    shows: [['home', 'tree0', 'tree1', 'tree2', 'listing', 'card0', 'card1', 'card2', 'card3', 'button'], ['phone'], ['lesson', 'video']],
    pins: ['home', 'phone', 'lesson'],
  },
  {
    name: 'agents', back: ['#ffe3da', '#f0ab9a'], sky: '#fff1ea', soft: .84, sun: '#ffe2c4', power: 2.6, glow: 1.05,
    whole: cam([0, .9, 0], 21.5, 45, 30),
    beats: [
      { ...cam([-.9, 2.8, -2.9], 10.6, 53, 20), spark: [-.6, 5, -.7] },
      { ...cam([-.5, 1.4, -.3], 13.4, 48, 36), spark: [-.6, 5, -.7] },
      { ...cam([4.2, 1.7, 1.2], 6.8, 30, 20), spark: [5.6, 2.4, 1.6] },
      { ...cam([1.9, 1.3, 3.6], 7.2, 32, 20), spark: [1.3, 1.15, 3.1], roll: [4.7, 1.15, 3.1] },
    ],
    shows: [['notebook', 'checker', 'papers'], ['planner', 'worker0', 'worker1', 'worker2', 'worker3', 'worker4'], ['task00', 'task01', 'task02', 'task10', 'task11', 'task20', 'task21', 'task22']],
    pins: ['notebook', 'planner', 'task20'],
  },
  {
    name: 'services', back: ['#cfe0fa', '#86a9de'], sky: '#dfeaff', soft: .74, sun: '#ffdcb4', power: 2.3, glow: 1.25,
    whole: cam([0, .8, 0], 21.5, 45, 30),
    beats: [
      { ...cam([-3, 1.9, -3.4], 9.6, -14, 27), spark: [-2.7, 4, -3.7] },
      { ...cam([-.1, 2.9, -.8], 9.8, 40, 20), spark: [-.1, 5.1, -.9] },
      { ...cam([-3.3, .8, 3.2], 7.4, 33, 40), spark: [-3.4, 2.1, 3.3] },
      { ...cam([3.7, 1.7, 2.2], 7, 34, 20), spark: [3.95, 3.9, 1.5] },
    ],
    shows: [['tools', 'lock', 'key'], ['globe'], ['mail0', 'mail1', 'mail2']],
    pins: ['tools', 'globe', 'mail1'],
  },
  {
    name: 'data', back: ['#2d6b52', '#123629'], dark: true, sky: '#cfe6da', soft: .5, sun: '#e9f3dd', power: 1.9, glow: 1.6,
    whole: cam([0, .8, 0], 21.5, 45, 30),
    beats: [
      { ...cam([-3.8, 2.6, .6], 8.6, 40, 20), spark: [-4.1, 4.6, .5] },
      { ...cam([1, 1.3, .5], 9.6, 30, 26), spark: [-.4, 3.1, .4], roll: [4.6, 2, .7] },
      { ...cam([2.4, 1.2, 3.7], 8.4, 38, 30), spark: [5.6, 2.7, 3.2] },
      { ...cam([2.6, 2.7, -4.2], 9, 22, 14), spark: [.4, 2.25, -3.72], roll: [2.9, 3.5, -3.72] },
    ],
    shows: [['dashboard', 'store0', 'store1'], ['step0', 'step1', 'step2', 'step3', 'step4'], ['machine', 'hopper', 'block0', 'block1', 'block2', 'block3']],
    pins: ['dashboard', 'step1', 'machine'],
  },
  {
    name: 'infra', back: ['#343b69', '#12142b'], dark: true, sky: '#a9b6ee', soft: .42, sun: '#cfd9ff', power: 1.7, glow: 2.1,
    whole: cam([0, 1.8, 0], 21.5, 45, 28),
    beats: [
      { ...cam([.4, 1.4, 4], 10.4, 27, 24), spark: [-3.4, 2.6, 4.1], roll: [3.6, 2.6, 4.1] },
      { ...cam([2.9, 3.1, -.5], 12, 44, 18), spark: [3.1, 6.9, -2.75] },
      { ...cam([-2.1, 2.9, -3.9], 11, 12, 16), spark: [-1.95, 6, -3.2] },
      { ...cam([-1.7, 2.4, -1.4], 12, 30, 22), spark: [.25, 3.9, 1.2] },
    ],
    shows: [['rack0', 'rack1', 'rack2', 'fan'], ['parcel0', 'parcel1', 'parcel2', 'parcel3', 'crane', 'cargo'], ['copy0', 'copy1', 'copy2', 'shield']],
    pins: ['rack0', 'parcel2', 'copy2'],
  },
]

export const OWNER = { name: 'owner', whole: cam([0, 1.6, .2], 15, 40, 24) }
export const DAWN = { back: ['#fbf7ee', '#e9dfcb'], sky: '#fbfbff', soft: .95, sun: '#fff1dc', power: 2.7, glow: 1 }

export const OPENING = 2.6, SHOW = 2.1, PEEL = .8, ENDING = 4.2 // lengths in beats
export const SHUT = .8, APART = 7.6 // from plate to plate when the stack is shut and when it is open

let u = OPENING
/** Every layer with the moments at which its parts of the film start. */
export const acts = LAYERS.map((layer, i) => {
  const start = u, show = start + layer.beats.length, end = show + SHOW
  u = end + (i < LAYERS.length - 1 ? PEEL : 0)
  return { ...layer, i, start, show, end }
})
export const finale = u
export const total = u + ENDING
