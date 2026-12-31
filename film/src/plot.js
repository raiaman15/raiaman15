// The order of the film: which layer when, where the camera looks, how light it is.
// One unit is one beat. `at` is what the camera looks at (right, up, towards the viewer), `size` how wide a piece it shows,
// `turn` and `tilt` where it stands, in degrees. `spark` is where the travelling light, the idea, waits.
// `parts` names the things that a beat puts on the plate. Words and products come from the page, see templates/index.html.jinja.
const cam = (at, size, turn, tilt) => ({ at, size, turn, tilt })

export const LAYERS = [
  {
    name: 'foundations', back: ['#434a5e', '#191c29'], dark: true, sky: '#c4cadb', soft: .5, sun: '#ffe3c2', power: 2.2, glow: 1.7,
    beats: [
      { parts: ['career'], ...cam([.7, 3, -3.6], 14.6, 22, 13), spark: [4.2, 7, -3.6] },
      { parts: ['board', 'net'], ...cam([0, 1.55, -.1], 10.6, 30, 18), spark: [-4.7, 1.7, .1], roll: [3.1, 2.2, -.1] },
      { parts: ['learning'], ...cam([.9, 1.4, 3.6], 11.6, 24, 21), spark: [-1.6, 3.6, 3.9], roll: [3.8, 4, 3.9] },
    ],
  },
  {
    name: 'workshop', back: ['#6f5350', '#2a1d20'], dark: true, sky: '#ecd3c9', soft: .54, sun: '#ffd9b0', power: 2.2, glow: 1.5,
    beats: [
      { parts: ['brief', 'me'], ...cam([-2.9, 1.55, 2.4], 8.4, 24, 25), spark: [-3.4, 3, 3.1] },
      { parts: ['context'], ...cam([-2.9, 1.75, -2.4], 8.8, 58, 21), spark: [-3.05, 4.6, -4] },
      { parts: ['crew'], ...cam([2.8, 1.8, -2.5], 9.6, 27, 22), spark: [3, 4.9, -3.4] },
      { parts: ['gate'], ...cam([1.9, 1.45, 2.7], 10.6, 14, 19), spark: [.3, 2, 2.7], roll: [4.9, 1.9, 1.95] },
    ],
  },
  {
    name: 'intelligence', back: ['#b7c6df', '#7893c0'], sky: '#e2e9f6', soft: .76, sun: '#ffe0bd', power: 2.4, glow: 1.2,
    beats: [
      { parts: ['words'], ...cam([.55, 1.75, -3.8], 13.6, 17, 15), spark: [-5, 2, -4], roll: [3.7, 4.3, -4] },
      { parts: ['search'], ...cam([-2.3, 1.95, .8], 8.8, 34, 19), spark: [-2.9, 2.55, .75] },
      { parts: ['laptop'], ...cam([3.05, 2, 2], 8.8, 21, 16), spark: [5, 4.4, 1.2] },
    ],
  },
  {
    name: 'data', back: ['#e7f0e6', '#b4d0be'], sky: '#f5fcf5', soft: .84, sun: '#fff0d6', power: 2.5, glow: 1.05,
    beats: [
      { parts: ['pipeline'], ...cam([.35, 1.7, -3.9], 14, 20, 19), spark: [-4, 3.7, -4], roll: [4.1, 4.4, -4] },
      { parts: ['cabinet'], ...cam([-3, 2.05, -.3], 9, 28, 14), spark: [-3.3, 5, -.2] },
      { parts: ['assistants'], ...cam([2.8, 1.25, .1], 8.8, 24, 27), spark: [2.75, 3.6, -1] },
      { parts: ['actions'], ...cam([.35, 1.45, 4.2], 13, 16, 16), spark: [-4.4, .75, 5.4], roll: [5.2, .75, 5.4] },
    ],
  },
  {
    name: 'interface', back: ['#f8f1e3', '#e7d8bb'], sky: '#fffaf2', soft: .9, sun: '#fff1da', power: 2.6, glow: 1,
    beats: [
      { parts: ['web'], ...cam([-1.3, 2.75, -3.7], 10.4, 22, 11), spark: [-1.1, 5.3, -3.9] },
      { parts: ['home'], ...cam([-2.75, 1.1, 1.4], 8.8, 32, 34), spark: [-2.7, 2.9, 1.2] },
      { parts: ['phones'], ...cam([2.7, 1.45, 3.2], 8.4, 20, 16), spark: [2.75, 2.6, 2.6] },
      { parts: ['tray'], ...cam([2.75, .9, 1.35], 10.4, 16, 42), spark: [5, 1.4, -1.6], roll: [2.75, 2.8, 2.6] },
    ],
  },
  {
    name: 'live', back: ['#e6f1f2', '#afced4'], sky: '#f5fdff', soft: .88, sun: '#fff4e2', power: 2.6, glow: 1.05,
    beats: [
      { parts: ['release'], ...cam([1.2, 1.5, 4.2], 12.6, 16, 18), spark: [-4, 2.3, 4.4], roll: [4.7, 2.5, 4.4] },
      { parts: ['security'], ...cam([-2.75, 1.45, .8], 9, -10, 25), spark: [-2.85, 3.2, .75] },
      { parts: ['recovery', 'backups'], ...cam([.1, 2.2, -2.7], 14, 16, 20), spark: [-.6, 1.6, -1.4] },
    ],
  },
]

export const DAY = { back: ['#fbf7ee', '#e9dfcb'], sky: '#fbfbff', soft: .95, sun: '#fff1dc', power: 2.7, glow: 1 }
/** The plate with the finished products. Each one comes forward in its turn. */
export const TOP_PLATE = { ...DAY, name: 'products' }
const said = [...document.querySelectorAll('.say[data-product]')]
export const PRODUCTS = said.map(el => ({ slug: el.dataset.product, uses: el.dataset.uses.split(' ').map(id => LAYERS.findIndex(l => l.name === id)) }))

/** The maker's own plate, half as large, next to the stack. The second place is for upright windows. */
export const MAKER = { name: 'maker', scale: .5, places: [[-2.4, 9.6], [4.4, 7.6]] }

export const APART = 5, SHUT = .8 // from plate to plate, when the stack is open and when it is shut
export const NAMING = .62, AFTER = .1, SHOWN = .8 // beats for a layer's name, for closing it, and for one product
export const NIGHT = 1.75, OPENING = 3 // the finished stack is gone; the first plate lands
const CLOSING = 4.4

let u = OPENING
/** Every plate with the moments at which its parts of the film start. */
export const acts = [...LAYERS, TOP_PLATE].map((layer, i) => {
  const enter = u, start = enter + NAMING, many = layer.beats ? layer.beats.length : PRODUCTS.length * SHOWN, end = start + many + AFTER
  u = end
  return { ...layer, i, enter, start, end }
})
export const top = acts.at(-1), finale = u, total = u + CLOSING

export const REST = .86 // of a beat: here the thing is done, and the film stops on it
/** The moments at which the film stops: the title, the idea, every part of every layer, every product, the open stack, the end. */
export const STOPS = [
  { u: 0 }, { u: NIGHT + .6 },
  ...acts.flatMap(a => a.beats ? a.beats.map((_, k) => ({ u: a.start + k + REST, act: a.i })) : PRODUCTS.map((_, k) => ({ u: a.start + (k + .55) * SHOWN, act: a.i }))),
  { u: finale + 1.25 }, { u: total - .1 },
]
