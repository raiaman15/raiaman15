// One plate of the stack, with things on it that can be moved by name.
import { Euler, Matrix4, Mesh, Quaternion, Sphere, Vector3, Vector4 } from 'three'
import { clamp, hop } from './ease.js'
import { load, picture, prints } from './load.js'
import { materials, table } from './look.js'

const REST = { x: 0, y: 0, z: 0, rx: 0, ry: 0, rz: 0, sx: 1, sy: 1, sz: 1, glow: 1, fade: 0 }
const turn = new Quaternion(), extra = new Quaternion(), angle = new Euler(0, 0, 0, 'YXZ'), place = new Vector3(), size = new Vector3(), local = new Matrix4()
const pop = t => { const x = clamp(t) - 1; return 1 + 2.3 * x * x * x + 1.3 * x * x } // grows a little too far, then settles

export class Layer {
  /** `groups` lists the names of the things that come up together. A `bare` one has no pictures on it. */
  static async open(base, name, version, groups, sharp, bare = false) {
    const [{ head, shape }, ground, pictures] = await Promise.all([load(`${base}${name}.bin?v=${version}`), picture(`${base}${name}.webp?v=${version}`), bare ? null : prints(`${base}${name}-prints.webp?v=${version}`, sharp)])
    return new Layer(name, head, shape, ground, pictures, groups)
  }

  constructor(name, head, shape, ground, pictures, groups) {
    this.name = name
    this.parts = head.parts.map((p, i) => ({
      ...p, i, eyes: p.name.endsWith('eyes'), at: new Vector3(...p.at), turn: new Quaternion(...p.turn), world: new Matrix4(), now: { ...REST },
      group: p.up === 0 ? Math.max(0, groups.findIndex(g => g.includes(p.name))) : -1,
      late: groups.length === 1 ? Math.hypot(p.at[0] + 5, p.at[2] + 5) / 15 * .45 : 0, // far corner first, if all come up together
    }))
    this.byName = new Map(this.parts.map(p => [p.name, p]))
    this.order = []
    const add = p => { if (this.order.includes(p)) return; if (p.up >= 0) add(this.parts[p.up]); this.order.push(p) }
    this.parts.forEach(add)
    this.rows = table(4, this.parts.length)
    const looks = table(2, head.looks.length)
    head.looks.forEach((look, i) => looks.image.data.set(look, i * 8))
    this.plate = head.plate
    this.counts = [[head.solid, head.corners - head.solid], head.far] // corners to draw from near, and from afar without the small pieces
    this.opens = [1, 1, 1, 1]
    this.own = {
      uParts: { value: this.rows }, uLooks: { value: looks }, uGround: { value: ground }, uPrints: { value: pictures }, uRange: { value: head.unit * 32767 },
      uOpens: { value: new Vector4(1, 1, 1, 1) }, uSpots: { value: this.spots(groups) }, uCover: { value: 1 }, uBright: { value: head.bright },
    }
    const m = materials(this.own)
    // The same numbers under a second name: the shader reads the part from the fourth value.
    shape.setAttribute('partPlace', shape.attributes.position)
    shape.setAttribute('facing', shape.attributes.normal)
    shape.boundingSphere = new Sphere(new Vector3(0, 3, 0), 14)
    this.mesh = new Mesh(shape, [m.solid, m.glass])
    this.mesh.customDepthMaterial = m.shadow
    this.mesh.castShadow = this.mesh.receiveShadow = true
  }

  /** Middle and half size of the ground that each group stands on. */
  spots(groups) {
    this.place()
    return [0, 1, 2, 3].map(g => {
      let x0 = 1e3, x1 = 1e3, z0 = 1e3, z1 = 1e3
      if (g < groups.length) {
        x0 = z0 = Infinity; x1 = z1 = -Infinity
        for (const p of this.parts) {
          if (!p.box || !groups[g].some(n => p.name === n || p.name.startsWith(`${n}/`))) continue
          for (const x of [p.box[0][0], p.box[1][0]]) for (const z of [p.box[0][2], p.box[1][2]]) {
            place.set(x, p.box[0][1], z).applyMatrix4(p.world)
            x0 = Math.min(x0, place.x); x1 = Math.max(x1, place.x); z0 = Math.min(z0, place.z); z1 = Math.max(z1, place.z)
          }
        }
      }
      return new Vector4((x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2, (z1 - z0) / 2)
    })
  }

  /** Every part back to its place. Whoever has eyes blinks now and then. */
  rest(s = 0) {
    for (const p of this.parts) {
      Object.assign(p.now, REST)
      if (p.eyes) p.now.sy = 1 - .9 * hop(0, .17, (s + p.i * 1.37) % (3.4 + p.i % 5 * .5))
    }
  }

  /** Move a part from its place. `s` scales it as a whole. */
  set(name, change) {
    const p = this.byName.get(name)
    if (!p) throw new Error(`${this.name} has no part ${name}`)
    const { s, ...other } = change
    if (s !== undefined) p.now.sx = p.now.sy = p.now.sz = s
    Object.assign(p.now, other)
  }

  /** Only the plate, without the things on it. */
  get shut() { return this.opens.every(o => o <= 0) }

  place() {
    for (const p of this.order) {
      const n = p.now, grow = p.group < 0 || !this.opens ? 1 : Math.max(.0001, pop(this.opens[p.group] * (1 + p.late) - p.late))
      place.set(p.at.x + n.x, p.at.y + n.y, p.at.z + n.z)
      turn.copy(p.turn).multiply(extra.setFromEuler(angle.set(n.rx, n.ry, n.rz)))
      size.set(n.sx * p.scale * grow, n.sy * p.scale * grow, n.sz * p.scale * grow)
      local.compose(place, turn, size)
      if (p.up >= 0) p.world.multiplyMatrices(this.parts[p.up].world, local); else p.world.copy(local)
    }
  }

  /** `far` leaves out small pieces. */
  update(far = false) {
    const data = this.rows.image.data
    this.mesh.geometry.groups.forEach((g, i) => { g.count = this.counts[+far][i] })
    this.own.uOpens.value.fromArray(this.opens)
    this.mesh.geometry.setDrawRange(0, this.shut ? this.plate : Infinity)
    this.place()
    for (const p of this.parts) {
      const e = p.world.elements, o = p.i * 16
      for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) data[o + r * 4 + c] = e[c * 4 + r]
      data[o + 12] = p.now.glow; data[o + 13] = p.now.fade
    }
    this.rows.needsUpdate = true
  }
}
