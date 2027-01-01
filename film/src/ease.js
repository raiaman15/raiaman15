export const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v))
export const mix = (a, b, k) => a + (b - a) * k
/** 0 before a, 1 after b, soft at both ends. */
export const ramp = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t) }
/** Up and down again between a and b. */
export const hop = (a, b, v) => Math.sin(Math.PI * clamp((v - a) / (b - a)))
/** Goes a little too far, then settles. */
export const spring = (a, b, v) => { const x = clamp((v - a) / (b - a)) - 1; return 1 + 2.7 * x * x * x + 1.7 * x * x }
export const { sin, cos, PI } = Math
