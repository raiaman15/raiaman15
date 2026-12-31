// Reads the files that art/export.py writes: one mesh per layer, whose vertices know their part.
import { BufferAttribute, BufferGeometry, TextureLoader, LinearFilter } from 'three'

/** Columns of differences, low bytes first, back to numbers. */
function columns(bytes, start, count, wide, size, into, places) {
  let at = start
  for (const place of places) {
    let value = 0
    for (let i = 0; i < count; i++) {
      value += bytes[at + i] | (size === 2 ? bytes[at + count + i] << 8 : 0)
      into[i * wide + place] = value
    }
    at += count * size
  }
  return at
}

/** Triangles are stored as the distance of each corner to the next new vertex. */
function corners(bytes, start, count) {
  const index = new Uint32Array(count)
  let next = 0
  for (let i = 0; i < count; i++) {
    const back = bytes[start + i] | bytes[start + count + i] << 8 | bytes[start + count * 2 + i] << 16
    index[i] = next - back
    if (!back) next++
  }
  return index
}

export async function load(url) {
  const answer = await fetch(url)
  if (!answer.ok) throw new Error(`${url}: ${answer.status}`)
  const open = answer.body.pipeThrough(new DecompressionStream('gzip'))
  const bytes = new Uint8Array(await new Response(open).arrayBuffer())
  const long = new DataView(bytes.buffer).getUint32(0, true)
  const head = JSON.parse(new TextDecoder().decode(bytes.subarray(4, 4 + long)))
  const n = head.vertices, place = new Int16Array(n * 4), facing = new Int8Array(n * 4), light = new Uint8Array(n * 4)
  let at = 4 + long
  at = columns(bytes, at, n, 4, 2, place, [0, 1, 2])
  at = columns(bytes, at, n, 4, 2, place, [3])
  at = columns(bytes, at, n, 4, 1, facing, [0, 1, 2])
  at = columns(bytes, at, n, 4, 1, facing, [3])
  at = columns(bytes, at, n, 4, 1, light, [0, 1, 2])
  const shape = new BufferGeometry()
  shape.setAttribute('position', new BufferAttribute(place, 4, true))
  shape.setAttribute('normal', new BufferAttribute(facing, 4, true))
  shape.setAttribute('light', new BufferAttribute(light, 4, true))
  shape.setIndex(new BufferAttribute(corners(bytes, at, head.corners), 1))
  shape.addGroup(0, head.solid, 0)
  if (head.corners > head.solid) shape.addGroup(head.solid, head.corners - head.solid, 1)
  return { head, shape }
}

export async function picture(url) {
  const map = await new TextureLoader().loadAsync(url)
  map.flipY = false
  map.generateMipmaps = false
  map.minFilter = LinearFilter
  return map
}
