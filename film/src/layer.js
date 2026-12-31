// One layer of the stack: a plate whose parts can be moved by name.
import { Euler, Matrix4, Mesh, Quaternion, Sphere, Vector3 } from 'three'
import { load, picture } from './load.js'
import { materials, table } from './look.js'

const REST = { x: 0, y: 0, z: 0, rx: 0, ry: 0, rz: 0, sx: 1, sy: 1, sz: 1, glow: 1, fade: 0 }
const turn = new Quaternion(), extra = new Quaternion(), angle = new Euler(0, 0, 0, 'YXZ'), place = new Vector3(), size = new Vector3(), local = new Matrix4()
const clamp = v => Math.min(1, Math.max(0, v))
const pop = t => { const x = clamp(t) - 1; return 1 + 2.3 * x * x * x + 1.3 * x * x } // grows a little too far, then settles

export class Layer {
  static async open(base, name, version) {
    const [{ head, shape }, ground] = await Promise.all([load(`${base}${name}.bin?v=${version}`), picture(`${base}${name}.webp?v=${version}`)])
    return new Layer(name, head, shape, ground)
  }

  constructor(name, head, shape, ground) {
    this.name = name
    this.parts = head.parts.map((p, i) => ({
      ...p, i, at: new Vector3(...p.at), turn: new Quaternion(...p.turn), world: new Matrix4(), now: { ...REST },
      reach: Math.hypot(p.at[0] + 5, p.at[2] + 5) / 16, // far corner first, so that a scene rises towards the viewer
    }))
    this.byName = new Map(this.parts.map(p => [p.name, p]))
    this.order = []
    const add = p => { if (this.order.includes(p)) return; if (p.up >= 0) add(this.parts[p.up]); this.order.push(p) }
    this.parts.forEach(add)
    this.rows = table(4, this.parts.length)
    const looks = table(2, head.looks.length)
    head.looks.forEach(([r, g, b, rough, metal, glow, glass], i) => looks.image.data.set([r, g, b, rough, metal, glow, glass, 0], i * 8))
    this.own = {
      uParts: { value: this.rows }, uLooks: { value: looks }, uGround: { value: ground }, uRange: { value: head.unit * 32767 },
      uOpen: { value: 1 }, uCover: { value: 1 }, uBright: { value: head.bright },
    }
    const m = materials(this.own)
    // The same numbers under a second name: the shader reads the part from the fourth value.
    shape.setAttribute('partPlace', shape.attributes.position)
    shape.setAttribute('facing', shape.attributes.normal)
    shape.boundingSphere = new Sphere(new Vector3(0, 3, 0), 12)
    this.mesh = new Mesh(shape, [m.solid, m.glass])
    this.mesh.customDepthMaterial = m.shadow
    this.mesh.castShadow = this.mesh.receiveShadow = true
    this.open = 1
  }

  /** Every part back to its place. */
  rest() { for (const p of this.parts) Object.assign(p.now, REST) }

  /** Move a part from its place. `s` scales it as a whole. */
  set(name, change) {
    const p = this.byName.get(name)
    if (!p) throw new Error(`${this.name} has no part ${name}`)
    const { s, ...other } = change
    Object.assign(p.now, other)
    if (s !== undefined) p.now.sx = p.now.sy = p.now.sz = s
  }

  /** The same change for all parts whose name starts with one of `heads`. */
  each(heads, change) {
    for (const p of this.parts) if (heads.some(h => p.name === h || p.name.startsWith(`${h}/`))) Object.assign(p.now, change)
  }

  update() {
    const data = this.rows.image.data, open = this.open
    this.own.uOpen.value = open
    for (const p of this.order) {
      const n = p.now
      let grow = 1
      if (p.up === 0 && open < 1) grow = Math.max(.0001, pop(open * 1.9 - p.reach * .9))
      place.set(p.at.x + n.x, p.at.y + n.y, p.at.z + n.z)
      turn.copy(p.turn).multiply(extra.setFromEuler(angle.set(n.rx, n.ry, n.rz)))
      size.set(n.sx * p.scale * grow, n.sy * p.scale * grow, n.sz * p.scale * grow)
      local.compose(place, turn, size)
      if (p.up >= 0) p.world.multiplyMatrices(this.parts[p.up].world, local); else p.world.copy(local)
      const e = p.world.elements, o = p.i * 16
      for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) data[o + r * 4 + c] = e[c * 4 + r]
      data[o + 12] = n.glow; data[o + 13] = n.fade
    }
    this.rows.needsUpdate = true
  }

  /** Where the top of a part is now, in the world. */
  topOf(name, out) {
    const p = this.byName.get(name)
    const inside = this.parts.filter(q => q === p || q.name.startsWith(`${name}/`))
    let high = -Infinity, x = 0, z = 0, n = 0
    for (const q of inside) {
      if (!q.box) continue
      out.set((q.box[0][0] + q.box[1][0]) / 2, q.box[1][1], (q.box[0][2] + q.box[1][2]) / 2).applyMatrix4(q.world)
      high = Math.max(high, out.y); x += out.x; z += out.z; n++
    }
    return out.set(x / n, high + this.mesh.position.y, z / n)
  }
}
