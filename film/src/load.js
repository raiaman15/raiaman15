// Reads the files that art/export.py writes: one mesh per layer, whose vertices know their part.
import { BufferAttribute, BufferGeometry, DataArrayTexture, ImageBitmapLoader, LinearFilter, LinearMipmapLinearFilter, RepeatWrapping, SRGBColorSpace, TextureLoader } from 'three'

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
  const n = head.vertices, place = new Int16Array(n * 4), facing = new Int8Array(n * 4), light = new Uint8Array(n * 4), print = new Uint16Array(n * 2)
  let at = 4 + long
  at = columns(bytes, at, n, 4, 2, place, [0, 1, 2])
  at = columns(bytes, at, n, 4, 2, place, [3])
  at = columns(bytes, at, n, 4, 1, facing, [0, 1, 2])
  at = columns(bytes, at, n, 4, 1, facing, [3])
  at = columns(bytes, at, n, 4, 1, light, [0, 1, 2])
  at = columns(bytes, at, n, 2, 2, print, [0, 1])
  const shape = new BufferGeometry()
  shape.setAttribute('position', new BufferAttribute(place, 4, true))
  shape.setAttribute('normal', new BufferAttribute(facing, 4, true))
  shape.setAttribute('light', new BufferAttribute(light, 4, true))
  shape.setAttribute('uv', new BufferAttribute(print, 2, true))
  shape.setIndex(new BufferAttribute(corners(bytes, at, head.corners), 1))
  shape.addGroup(0, head.solid, 0)
  shape.addGroup(head.solid, head.corners - head.solid, 1)
  return { head, shape }
}

/** The light on a plate. */
export async function picture(url) {
  const map = await new TextureLoader().loadAsync(url)
  map.flipY = false
  map.generateMipmaps = false
  map.minFilter = LinearFilter
  return map
}

/** Screens, labels and papers of a plate, drawn in art/prints/. */
export async function prints(url, sharp) {
  const map = await new TextureLoader().loadAsync(url)
  map.flipY = false
  map.colorSpace = SRGBColorSpace
  map.minFilter = LinearMipmapLinearFilter
  map.anisotropy = sharp
  return map
}

/** Wood, linen, stone and so on, one below the other in a single picture. */
export async function surfaces(url, sharp) {
  const image = await new ImageBitmapLoader().setOptions({ colorSpaceConversion: 'none' }).loadAsync(url), side = image.width, many = image.height / side
  const paper = Object.assign(document.createElement('canvas'), { width: side, height: image.height }), pen = paper.getContext('2d', { willReadFrequently: true })
  pen.drawImage(image, 0, 0)
  const map = new DataArrayTexture(new Uint8Array(pen.getImageData(0, 0, side, image.height).data.buffer), side, side, many)
  map.wrapS = map.wrapT = RepeatWrapping
  map.magFilter = LinearFilter
  map.minFilter = LinearMipmapLinearFilter
  map.generateMipmaps = true
  map.anisotropy = sharp
  map.needsUpdate = true
  return map
}
