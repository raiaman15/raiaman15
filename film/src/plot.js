// The order of the film: which layer when, where the camera looks, how light it is.
// One unit is one beat. `at` is what the camera looks at (right, up, towards the viewer), `size` how wide a piece it shows,
// `turn` and `tilt` where it stands, in degrees. `spark` is where the travelling light, the idea, waits.
// `parts` names the things that a beat puts on the plate. Words and products come from the page, see templates/index.html.jinja.
const cam = (at, size, turn, tilt) => ({ at, size, turn, tilt })

export const LAYERS = [
  {
    name: 'foundations', back: ['#3a4175', '#14152f'], dark: true, sky: '#aab6ee', soft: .5, sun: '#d3dcff', power: 1.9, glow: 1.9,
    beats: [
      { parts: ['career'], ...cam([0, 3, -3.7], 13.6, 24, 16), spark: [4.2, 6.6, -3.6] },
      { parts: ['board', 'net'], ...cam([-.2, 1.7, -.1], 10.2, 30, 19), spark: [-4.7, 1.7, .1], roll: [4.2, 2.3, -.1] },
      { parts: ['learning'], ...cam([.1, 1.3, 3.8], 10, 26, 23), spark: [-1.6, 3.6, 3.9], roll: [3.8, 4, 3.9] },
    ],
  },
  {
    name: 'workshop', back: ['#7d4560', '#2b1732'], dark: true, sky: '#f0c3d2', soft: .56, sun: '#ffd2ae', power: 2.1, glow: 1.6,
    beats: [
      { parts: ['brief', 'me'], ...cam([-3, 1.5, 2.3], 7.8, 24, 27), spark: [-3.4, 3, 3.1] },
      { parts: ['context'], ...cam([-2.9, 1.7, -2.6], 8, 38, 24), spark: [-3.05, 4.4, -4] },
      { parts: ['crew'], ...cam([2.9, 1.8, -2.4], 8.6, 32, 22), spark: [3, 4.9, -3.4] },
      { parts: ['gate'], ...cam([2.6, 1.3, 2.3], 8.2, 27, 21), spark: [.3, 2, 2.7], roll: [5.5, 1.9, 1.95] },
    ],
  },
  {
    name: 'intelligence', back: ['#a9c3ee', '#5f86c9'], sky: '#dfeaff', soft: .74, sun: '#ffdcb4', power: 2.3, glow: 1.25,
    beats: [
      { parts: ['words'], ...cam([.5, 1.75, -3.8], 11.9, 20, 16), spark: [-5, 2, -4], roll: [3.7, 4.3, -4] },
      { parts: ['search'], ...cam([-2.4, 2.1, .7], 8.4, 34, 20), spark: [-2.9, 2.55, .75] },
      { parts: ['laptop'], ...cam([2.8, 2, 2.1], 8, 25, 17), spark: [4.8, 4.2, 1.2] },
    ],
  },
  {
    name: 'data', back: ['#e3f3e6', '#a5d2b6'], sky: '#f3fff6', soft: .84, sun: '#fff0d2', power: 2.5, glow: 1.05,
    beats: [
      { parts: ['pipeline'], ...cam([.1, 1.5, -3.8], 11, 25, 21), spark: [-4, 3.7, -4], roll: [4.1, 3.2, -4] },
      { parts: ['cabinet'], ...cam([-2.9, 1.9, .5], 7.8, 30, 15), spark: [-3, 4.8, -.2] },
      { parts: ['assistants'], ...cam([2.6, 1.3, .3], 8.2, 26, 28), spark: [2.75, 3.4, 0] },
      { parts: ['actions'], ...cam([.1, 1.5, 4], 11, 22, 17), spark: [-4.4, .75, 5], roll: [4.6, .75, 5] },
    ],
  },
  {
    name: 'interface', back: ['#fff3d3', '#f3dca0'], sky: '#fffaf0', soft: .9, sun: '#fff3dc', power: 2.7, glow: 1,
    beats: [
      { parts: ['web'], ...cam([-1.1, 2.9, -3.6], 10, 25, 13), spark: [-.1, 2.95, -3.2] },
      { parts: ['home'], ...cam([-2.6, 1.3, 1.2], 8.2, 34, 34), spark: [-2.7, 2.5, 1.2] },
      { parts: ['phones'], ...cam([2.3, 1.5, 3.1], 8, 24, 16), spark: [2.3, 1.5, 4.9] },
      { parts: ['tray'], ...cam([2.5, .9, .9], 9, 20, 46), spark: [3.6, 1.4, -1.4], roll: [2.3, 3.4, 3] },
    ],
  },
  {
    name: 'live', back: ['#e2f4f6', '#9fd0d8'], sky: '#f4fdff', soft: .88, sun: '#fff4e0', power: 2.6, glow: 1.05,
    beats: [
      { parts: ['release'], ...cam([-.2, 1.4, 4.3], 10.4, 26, 20), spark: [-4, 2.3, 4.4], roll: [4.4, 2.3, 4.4] },
      { parts: ['security'], ...cam([-2.5, 1.5, 1.9], 9.4, 6, 30), spark: [-3.05, 2.9, 1.35] },
      { parts: ['recovery', 'backups'], ...cam([-.2, 3.1, -2.6], 13.4, 20, 18), spark: [-.6, 1.6, -1.4] },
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

export const APART = 5.6, SHUT = .8 // from plate to plate, when the stack is open and when it is shut
export const NAMING = .95, AFTER = .4, SHOWN = .8 // beats for a layer's name, for a look back at it, and for one product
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
