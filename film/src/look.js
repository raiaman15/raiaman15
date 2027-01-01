// Materials, light and the room that things reflect. One draw call for each layer: the parts are moved in the shader.
import {
  BackSide, BoxGeometry, Color, DataTexture, DirectionalLight, FloatType, Mesh, MeshBasicMaterial, MeshDepthMaterial,
  MeshStandardMaterial, NearestFilter, PMREMGenerator, RGBAFormat, Scene, ShaderChunk, Vector3, Vector4,
} from 'three'

export const TOP = .62, SIDE = 11.5 // height and side of a plate's surface, as in art/

/** Values that every layer shares. */
export const shared = {
  uSky: { value: new Color(1, 1, 1) }, // colour and strength of the soft light
  uGlow: { value: 1 }, // how strongly lamps shine
  uBack: { value: new Color('#f3efe6') }, // things that step back take this colour
  uSpark: { value: new Vector4(0, 0, 0, 0) }, // place and strength of the travelling light
}

/* Colours stay as they were painted, and whites stay white: three's neutral tone mapping with a little more colour in the shade. */
const neutral = ShaderChunk.tonemapping_pars_fragment.match(/vec3 NeutralToneMapping[\s\S]*?\n\}/)[0]
ShaderChunk.tonemapping_pars_fragment = ShaderChunk.tonemapping_pars_fragment.replace(/vec3 CustomToneMapping[^\n]*/, neutral
  .replace('NeutralToneMapping', 'CustomToneMapping')
  .replace('color *= toneMappingExposure;', 'color *= toneMappingExposure; { float grey = dot( color, vec3( .2126, .7152, .0722 ) ); color = max( vec3( 0. ), mix( vec3( grey ), color, 1. + .22 * ( 1. - smoothstep( .0, .7, grey ) ) ) ); }'))

export function table(width, height) {
  const map = new DataTexture(new Float32Array(width * height * 4), width, height, RGBAFormat, FloatType)
  map.minFilter = map.magFilter = NearestFilter
  map.needsUpdate = true
  return map
}

const MOVE = /* glsl */`
attribute vec4 facing;
uniform highp sampler2D uParts;
uniform float uRange;
vec4 partRow(int row) { return texelFetch(uParts, ivec2(row, int(aPart.w * 32767. + .5)), 0); }
vec3 inPart(vec3 p) { vec4 q = vec4(p, 1.); return vec3(dot(partRow(0), q), dot(partRow(1), q), dot(partRow(2), q)); }
vec3 ownPlace() { return aPart.xyz * uRange; }
`

const PAINT_HEAD = /* glsl */`
attribute vec4 light;
uniform highp sampler2D uLooks;
varying vec3 vTint, vLight, vGround, vPlace;
varying vec4 vLook;
varying vec2 vPrint;
flat varying float vPicture;
`

const PAINT = /* glsl */`
int lookRow = int(facing.w * 127. + .5);
vec4 lookA = texelFetch(uLooks, ivec2(0, lookRow), 0), lookB = texelFetch(uLooks, ivec2(1, lookRow), 0);
vec4 state = partRow(3);
vTint = lookA.rgb; vLook = vec4(lookA.a, lookB.x, lookB.y * state.x, state.y);
vLight = light.rgb * light.rgb * uBright;
vec3 own = aPart.xyz * uRange;
vPrint = uv; vPicture = lookB.w;
vGround = vec3(own.x / ${SIDE.toFixed(1)} + .5, own.z / ${SIDE.toFixed(1)} + .5, aPart.w < .00001 && abs(own.y - ${TOP}) < .012 && facing.y > .9 ? 1. : 0.);
vPlace = (modelMatrix * vec4(transformed, 1.)).xyz;
`

const SHADE_HEAD = /* glsl */`
varying vec3 vTint, vLight, vGround, vPlace;
varying vec4 vLook;
varying vec2 vPrint;
flat varying float vPicture;
uniform sampler2D uGround, uPrints;
uniform vec3 uSky, uBack;
uniform vec4 uSpark;
uniform vec4 uSpots[4], uOpens;
uniform float uGlow, uCover, uBright;
/** How far the things around a place on the plate have come up: their shade comes up with them. */
float openAt(vec2 p) {
  float sum = 0., all = 0.;
  for (int i = 0; i < 4; i++) {
    vec2 d = max(abs(p - uSpots[i].xy) - uSpots[i].zw, 0.);
    float w = 1. / (.02 + dot(d, d)); w *= w;
    sum += w * clamp(uOpens[i], 0., 1.); all += w;
  }
  return sum / all;
}
`

const SURFACE = /* glsl */`
vec3 tint = vPicture > .5 ? texture2D(uPrints, vPrint).rgb : vTint;
diffuseColor.rgb = tint;
`

const GLASS = /* glsl */`
float rim = pow(1. - abs(dot(normal, normalize(vViewPosition))), 2.5), shine = dot(reflectedLight.directSpecular + reflectedLight.indirectSpecular, vec3(.33));
diffuseColor.a = clamp(mix(.07, .55, rim) + shine * .5 + vLook.z * .3, 0., .95);
`

const LIGHT = /* glsl */`
vec3 soft = vLight;
if (vGround.z > .5) { vec3 g = texture2D(uGround, vGround.xy).rgb; soft = mix(vec3(.98), max(g * g * uBright, vec3(.3)), openAt((vGround.xy - .5) * ${SIDE.toFixed(1)})); }
soft *= uSky * uCover;
vec3 toSpark = uSpark.xyz - vPlace; float far = dot(toSpark, toSpark);
vec3 facingWorld = inverseTransformDirection(geometryNormal, viewMatrix);
soft = mix(vec3(dot(soft, vec3(.33))), soft, .72);
soft += vec3(1., .74, .34) * uSpark.w * (.35 + .65 * max(0., dot(facingWorld, toSpark / sqrt(far + .01)))) / (.6 + far * 1.3);
irradiance = soft * PI;
float open = min(1., dot(soft, vec3(.34)));
radiance *= open;
// A clear coat over everything that is not cloth or paper: crisp soft boxes at the edges, like on glazed clay.
float edge = 1. - saturate(dot(geometryNormal, geometryViewDir)), coat = smoothstep(.62, .3, vLook.x) * (1. - .6 * vPicture);
reflectedLight.indirectSpecular += getIBLRadiance(geometryViewDir, geometryNormal, .16) * (.035 + .4 * pow(edge, 4.)) * coat * open;
// Light that wanders through the rim makes things look soft.
irradiance += tint * soft * (.55 * pow(edge, 3.)) * (1. - vPicture);
`

/** Adds the moving parts, and the light computed beforehand, to one of three's own materials. */
function patch(material, own, painted, glass) {
  material.onBeforeCompile = shader => {
    Object.assign(shader.uniforms, shared, own)
    let v = shader.vertexShader.replace('#include <common>', `#include <common>\n#define aPart partPlace\nattribute vec4 partPlace;\n${MOVE}\n${painted ? `uniform float uBright;\n${PAINT_HEAD}` : ''}`)
    v = v.replace('#include <begin_vertex>', `vec3 transformed = inPart(ownPlace());\n${painted ? PAINT : ''}`)
    v = v.replace('#include <beginnormal_vertex>', 'vec3 objectNormal = normalize(vec3(dot(partRow(0).xyz, facing.xyz), dot(partRow(1).xyz, facing.xyz), dot(partRow(2).xyz, facing.xyz)));')
    shader.vertexShader = v
    if (!painted) return
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <common>', `#include <common>\n${SHADE_HEAD}`)
      .replace('#include <color_fragment>', SURFACE)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = vLook.x;')
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor = vLook.y;')
      .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance = tint * vLook.z * uGlow;')
      .replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>\n${LIGHT}`)
      .replace('#include <opaque_fragment>', `outgoingLight = mix(outgoingLight, uBack * (.25 + .75 * dot(outgoingLight, vec3(.33))), vLook.w * .82);\n${glass ? GLASS : ''}\n#include <opaque_fragment>`)
  }
  material.customProgramCacheKey = () => painted ? `stack${+!!glass}` : 'stack-shadow'
  return material
}

export function materials(own) {
  return {
    solid: patch(new MeshStandardMaterial({ envMapIntensity: 1 }), own, true),
    glass: patch(new MeshStandardMaterial({ transparent: true, depthWrite: false }), own, true, true),
    shadow: patch(new MeshDepthMaterial(), own, false),
  }
}

/** A photo studio with soft boxes, only ever seen as a reflection. */
export function studio(renderer) {
  const room = new Scene(), box = new BoxGeometry()
  const wall = new Mesh(box, new MeshBasicMaterial({ color: new Color(.42, .43, .46), side: BackSide }))
  wall.scale.set(20, 12, 20)
  room.add(wall)
  for (const [x, y, z, w, h, d, power] of [[-6, 5.5, 3, 7, .2, 5, 5], [6, 3, 6, .2, 4, 6, 2.2], [0, 5.8, -5, 10, .1, 3, 2.4], [-9, 1, -2, .2, 6, 3, 1.6]]) {
    const lamp = new Mesh(box, new MeshBasicMaterial({ color: new Color(power, power, power) }))
    lamp.position.set(x, y, z)
    lamp.scale.set(w, h, d)
    room.add(lamp)
  }
  const maker = new PMREMGenerator(renderer), map = maker.fromScene(room, .035).texture
  maker.dispose()
  return map
}

const SUN = new Vector3(-.428, .719, .548) // where the sun stands, as in art/export.py

export function sun(size) {
  const lamp = new DirectionalLight('#fff', 2.8)
  lamp.castShadow = true
  lamp.shadow.mapSize.set(size, size)
  lamp.shadow.radius = 3.2
  lamp.shadow.bias = -.0004
  lamp.shadow.normalBias = .035
  /** Aim at a place and cover `reach` units around it. */
  lamp.aim = (x, y, z, reach) => {
    const cam = lamp.shadow.camera, step = reach * 2 / size
    lamp.target.position.set(Math.round(x / step) * step, Math.round(y / step) * step, Math.round(z / step) * step)
    lamp.position.copy(lamp.target.position).addScaledVector(SUN, 60)
    if (cam.right !== reach) {
      cam.left = cam.bottom = -reach; cam.right = cam.top = reach; cam.near = 1; cam.far = 120
      cam.updateProjectionMatrix()
    }
    lamp.target.updateMatrixWorld()
  }
  return lamp
}
