// The idea: a small glowing drop with a face. It travels through the whole film and leaves a tail of light.
import { AdditiveBlending, Color, Group, InstancedMesh, LatheGeometry, Matrix4, Mesh, MeshBasicMaterial, PlaneGeometry, ShaderMaterial, SphereGeometry, Vector2, Vector3 } from 'three'
import { clamp, hop, sin } from './ease.js'

const TAIL = 40 // beads, so close that they look like one stroke
const SHAPE = [[0, -.3], [.1, -.292], [.19, -.25], [.255, -.18], [.285, -.09], [.28, 0], [.245, .09], [.19, .17], [.13, .24], [.08, .305], [.045, .36], [.018, .4], [0, .41]]

const basic = (r, g, b) => new MeshBasicMaterial({ color: new Color(r, g, b) })

/** Bright in the middle, honey at the rim: light that shines through something soft. `uDay`: deeper colours in front of a light wall. */
const skin = uDay => new ShaderMaterial({
  uniforms: { uDay },
  vertexShader: 'varying vec3 n, e; varying float h; void main() { h = position.y; n = normalize(normalMatrix * normal); vec4 p = modelViewMatrix * vec4(position, 1.); e = normalize(-p.xyz); gl_Position = projectionMatrix * p; }',
  fragmentShader: `varying vec3 n, e; varying float h; uniform float uDay;
    void main() {
      float f = max(0., dot(normalize(n), e));
      vec3 c = mix(mix(vec3(1., .5, .1), vec3(.86, .3, .02), uDay), mix(vec3(1.5, 1.08, .42), vec3(1., .58, .07), uDay), smoothstep(0., .85, f));
      c = mix(c, mix(vec3(1.75, 1.45, .8), vec3(1.05, .74, .2), uDay), smoothstep(.1, -.28, h) * .55 * f);
      c += vec3(1.1) * smoothstep(.965, .985, dot(normalize(n), normalize(vec3(-.42, .62, .66))));
      gl_FragColor = vec4(c, 1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
})

function face() {
  const group = new Group(), ball = new SphereGeometry(1, 18, 14), ink = basic(.022, .016, .03), white = basic(2, 2, 2), pink = basic(1.3, .32, .12), eyes = new Group()
  const put = (into, mat, x, y, z, w, h, d) => { const m = new Mesh(ball, mat); m.position.set(x, y, z); m.scale.set(w, h, d); into.add(m) }
  for (const s of [-1, 1]) {
    put(eyes, ink, s * .1, 0, .235, .036, .05, .03)
    put(eyes, white, s * .1 - .011, .02, .262, .0125, .0145, .006)
    put(eyes, white, s * .1 + .012, -.018, .262, .0055, .0065, .004)
    put(group, pink, s * .168, -.115, .206, .03, .018, .012)
  }
  for (let i = -4; i <= 4; i++) put(group, ink, i * .0092, -.108 + .0011 * i * i, .264 - .0004 * i * i, .0088, .0088, .008)
  eyes.position.y = -.055
  group.add(eyes)
  return { group, eyes }
}

export function ideaOf() {
  const group = new Group(), body = new Group(), { group: look, eyes } = face(), uDay = { value: 0 }, night = new Color(1.7, 1.02, .34), noon = new Color(1, .56, .08)
  const drop = new Mesh(new LatheGeometry(SHAPE.map(p => new Vector2(...p)), 36), skin(uDay))
  const halo = new Mesh(new PlaneGeometry(1, 1), new ShaderMaterial({
    transparent: true, depthWrite: false, blending: AdditiveBlending, uniforms: { uPower: { value: 1 } },
    vertexShader: 'varying vec2 at; void main() { at = uv * 2. - 1.; gl_Position = projectionMatrix * (modelViewMatrix * vec4(0., 0., 0., 1.) + vec4(position.xy * 3.1, -.3, 0.)); }',
    fragmentShader: 'varying vec2 at; uniform float uPower; void main() { float d = length(at); gl_FragColor = vec4(1., .74, .34, pow(max(0., 1. - d), 2.4) * uPower); }',
  }))
  const tail = new InstancedMesh(new SphereGeometry(.13, 10, 8), basic(1.7, 1.02, .34), TAIL)
  tail.frustumCulled = false
  body.add(drop, look)
  group.add(body, halo)

  const m = new Matrix4(), before = new Vector3(), pace = new Vector3(), V = new Vector3()
  return {
    group, tail,
    /** `lit` from 0 to 1, `size` of the whole, `glow` the strength of its halo, `day` how light the wall behind it is, `way(back)` where it was a little earlier. */
    update({ lit, size, glow, day, clock, dt, camera, way }) {
      group.visible = tail.visible = lit > .01
      if (!group.visible) return
      way(0, group.position)
      pace.lerp(V.subVectors(group.position, before).divideScalar(Math.max(dt, .008)), Math.min(1, dt * 8)); before.copy(group.position)
      if (pace.length() > 60) pace.setLength(0)
      const s = Math.max(.001, lit) * size, fast = clamp(pace.length() / 14), bob = sin(clock * 2.6)
      group.position.y += .05 * bob * s
      group.scale.setScalar(s)
      // It looks at the viewer, leans into its way, and grows longer as it gets faster.
      body.quaternion.copy(camera.quaternion)
      V.copy(pace).applyQuaternion(camera.quaternion.clone().invert())
      body.rotateZ(-clamp(V.x * .05, -.7, .7) + .06 * sin(clock * 1.7)); body.rotateY(clamp(V.x * .05, -.6, .6)); body.rotateX(.05 - clamp(V.y * .03, -.3, .3))
      body.scale.set(1 - .1 * fast + .025 * bob, 1 + .16 * fast - .025 * bob, 1 - .1 * fast + .025 * bob)
      const blink = clock % 3.7
      eyes.scale.y = 1 - .92 * hop(0, .16, blink)
      halo.material.uniforms.uPower.value = lit * glow
      uDay.value += (day - uDay.value) * Math.min(1, dt * 4)
      tail.material.color.lerpColors(night, noon, uDay.value)
      for (let i = 0; i < TAIL; i++) {
        way((i + 1) * .0032, V)
        const r = Math.max(.001, lit * (1 - (i + 1) / (TAIL + 1)) ** 1.5) * s
        tail.setMatrixAt(i, m.makeScale(r, r, r).setPosition(V.x, V.y - .05 * s, V.z))
      }
      tail.instanceMatrix.needsUpdate = true
    },
  }
}
