// The idea: a small light bulb. It travels through the whole film and leaves a tail of light.
import { AdditiveBlending, Color, Group, InstancedMesh, LatheGeometry, Matrix4, Mesh, MeshBasicMaterial, PlaneGeometry, ShaderMaterial, SphereGeometry, Vector2, Vector3 } from 'three'
import { sin } from './ease.js'

const TAIL = 40 // beads, so close that they look like one stroke
const GLASS = [[.108, -.2], [.118, -.15], [.16, -.07], [.215, .01], [.25, .09], [.262, .165], [.25, .245], [.21, .32], [.145, .378], [.07, .408], [0, .415]]
const SOCKET = [[0, -.37], [.05, -.37], [.07, -.345], [.1, -.33], [.1, -.305], [.088, -.295], [.1, -.28], [.1, -.255], [.088, -.245], [.108, -.23], [.112, -.2], [.108, -.19]]

const basic = (r, g, b) => new MeshBasicMaterial({ color: new Color(r, g, b) })

/** Bright in the middle, honey at the rim: light that shines through something soft. `uDay`: deeper colours in front of a light wall. `metal` is for the socket. */
const skin = (uDay, metal = false) => new ShaderMaterial({
  defines: metal ? { METAL: '' } : {}, uniforms: { uDay },
  vertexShader: 'varying vec3 n, e; varying float h; void main() { h = position.y; n = normalize(normalMatrix * normal); vec4 p = modelViewMatrix * vec4(position, 1.); e = normalize(-p.xyz); gl_Position = projectionMatrix * p; }',
  fragmentShader: `varying vec3 n, e; varying float h; uniform float uDay;
    void main() {
      float f = max(0., dot(normalize(n), e));
      vec3 c = mix(mix(vec3(1., .5, .1), vec3(.86, .3, .02), uDay), mix(vec3(1.5, 1.08, .42), vec3(1., .58, .07), uDay), smoothstep(0., .8, f));
      c = mix(c, mix(vec3(1.9, 1.6, 1.), vec3(1.25, .98, .46), uDay), smoothstep(.72, 1., f) * .8);
      c = mix(c, mix(vec3(1.75, 1.45, .8), vec3(1.05, .74, .2), uDay), smoothstep(.2, -.2, h) * .55 * f);
      #ifdef METAL
      c = mix(vec3(.1, .12, .26), vec3(.5, .56, .78), smoothstep(.1, .95, f));
      #endif
      c += vec3(1.1) * smoothstep(.965, .985, dot(normalize(n), normalize(vec3(-.42, .62, .66))));
      gl_FragColor = vec4(c, 1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
})

export function ideaOf() {
  const group = new Group(), uDay = { value: 0 }, night = new Color(1.7, 1.02, .34), noon = new Color(1, .56, .08)
  const turned = shape => new LatheGeometry(shape.map(p => new Vector2(...p)), 40)
  const bulb = new Mesh(turned(GLASS), skin(uDay)), socket = new Mesh(turned(SOCKET), skin(uDay, true))
  const halo = new Mesh(new PlaneGeometry(1, 1), new ShaderMaterial({
    transparent: true, depthWrite: false, blending: AdditiveBlending, uniforms: { uPower: { value: 1 } },
    vertexShader: 'varying vec2 at; void main() { at = uv * 2. - 1.; gl_Position = projectionMatrix * (modelViewMatrix * vec4(0., 0., 0., 1.) + vec4(position.xy * 3.1, -.3, 0.)); }',
    fragmentShader: 'varying vec2 at; uniform float uPower; void main() { float d = length(at); gl_FragColor = vec4(1., .74, .34, pow(max(0., 1. - d), 2.4) * uPower); }',
  }))
  const tail = new InstancedMesh(new SphereGeometry(.13, 10, 8), basic(1.7, 1.02, .34), TAIL)
  tail.frustumCulled = false
  group.add(bulb, socket, halo)

  const m = new Matrix4(), V = new Vector3()
  return {
    group, tail,
    /** `lit` from 0 to 1, `size` of the whole, `glow` the strength of its halo, `day` how light the wall behind it is, `way(back)` where it was a little earlier. */
    update({ lit, size, glow, day, clock, dt, way }) {
      group.visible = tail.visible = lit > .01
      if (!group.visible) return
      way(0, group.position)
      const s = Math.max(.001, lit) * size
      group.position.y += .035 * sin(clock * 1.6) * s
      group.scale.setScalar(s)
      halo.material.uniforms.uPower.value = lit * glow
      uDay.value += (day - uDay.value) * Math.min(1, dt * 4)
      tail.material.color.lerpColors(night, noon, uDay.value)
      for (let i = 0; i < TAIL; i++) {
        way((i + 1) * .0032, V)
        const r = Math.max(.001, lit * (1 - (i + 1) / (TAIL + 1)) ** 1.5) * s
        tail.setMatrixAt(i, m.makeScale(r, r, r).setPosition(V.x, V.y, V.z))
      }
      tail.instanceMatrix.needsUpdate = true
    },
  }
}
