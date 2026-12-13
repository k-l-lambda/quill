// Crystal-ball cover for the home page.
//
// The picture is produced by one fullscreen analytic ray-tracing pass.
//
//   * The ball is an exact sphere centred on the origin, so every pixel is a
//     quadratic solve rather than a tessellated mesh.  The silhouette is a
//     conic, the falloff is a Fresnel curve, and nothing is ray marched.
//   * A ray that enters the glass is refracted analytically, walked to the far
//     wall, refracted again on the way out (with one internal total-internal-
//     reflection bounce when the exit is too oblique).  That double refraction
//     is what turns the ball into a lens: it inverts and magnifies whatever is
//     behind it and concentrates the sun onto the table.
//   * Colour is carried by 16 samples of the visible band, each with its own
//     index of refraction from a Cauchy fit, so the rainbow fringes are a
//     consequence of the geometry rather than a tint applied afterwards.
//   * The environment is a probe anchored at the ball.  Directions are looked
//     up procedurally (sky + sun), and any ray that turns downward is
//     intersected analytically with the table top, so the ball reflects and
//     transmits the actual surface it stands on.
//   * The caustic on the table is the same refraction model evaluated on the
//     CPU over the full pupil of the ball and stored as a radial profile; this
//     shader only samples it.  See buildCausticLut() in cover-webgpu.js.

struct Uniforms {
  res   : vec4f,   // xy pixel size, z seconds, w theme (0 dark .. 1 light)
  cam   : vec4f,   // xyz eye, w tan(fovY/2)
  sun   : vec4f,   // xyz unit vector toward the sun, w exposure
  misc0 : vec4f,   // x bloom, y caustic gain, z dispersion, w ball radius
  misc1 : vec4f,   // x table top y, y caustic profile radius, z shadow softness
  foot  : vec4f,   // xyz where the sun axis pierces the table
  m0    : vec4f,   // x light-mode ball contrast, y light-mode ball saturation,
                   // z contrast pivot, w spectral evenness
  m1    : vec4f,   // w = table roughness (cone half-angle, radians); xyz unused
  m2    : vec4f,   // x sun strength, y accumulation seed, z 1/sample count
  misc2 : vec4f,   // x caustic elevation slot, yzw 1/sum(CMF) per channel
};

@group(0) @binding(0) var<uniform> u : Uniforms;
@group(0) @binding(1) var lutTex : texture_2d<f32>;
@group(0) @binding(2) var lutSmp : sampler;
@group(0) @binding(3) var bloomSmp : sampler;
@group(0) @binding(4) var srcTex : texture_2d<f32>;
@group(0) @binding(5) var<uniform> bloomParams : vec4f;
@group(0) @binding(6) var bloomTex1 : texture_2d<f32>;
@group(0) @binding(7) var bloomTex2 : texture_2d<f32>;
@group(0) @binding(8) var histTex : texture_2d<f32>;

const PI      : f32 = 3.141592653589793;
const SPEC_N  : u32 = 16u;
const LAM_LO  : f32 = 400.0;
const LAM_HI  : f32 = 700.0;
const IOR_ND  : f32 = 1.5;      // index of refraction at the sodium line
const IOR_B   : f32 = 4200.0;   // Cauchy coefficient, nm^2
const ABSORB  : f32 = 0.022;    // bulk extinction inside the glass
// Sun strength is a uniform (m2.x) so it can be dialled without a rebuild.

// --------------------------------------------------------------------------
// small utilities
// --------------------------------------------------------------------------

fn hash21(p : vec2f) -> f32 {
  var p3 = fract(vec3f(p.x, p.y, p.x) * 0.1031);
  p3 = p3 + dot(p3, p3.yzx + 33.33);
  return fract((p3.x + p3.y) * p3.z);
}

fn valueNoise(p : vec2f) -> f32 {
  let i = floor(p);
  let f = fract(p);
  let w = f * f * (3.0 - 2.0 * f);
  let a = hash21(i);
  let b = hash21(i + vec2f(1.0, 0.0));
  let c = hash21(i + vec2f(0.0, 1.0));
  let d = hash21(i + vec2f(1.0, 1.0));
  return mix(mix(a, b, w.x), mix(c, d, w.x), w.y);
}

// Unpolarised Fresnel reflectance for a dielectric interface.  eta = n1 / n2.
fn fresnelDielectric(cosi : f32, eta : f32) -> f32 {
  let s2 = eta * eta * (1.0 - cosi * cosi);
  if (s2 >= 1.0) { return 1.0; }
  let cost = sqrt(1.0 - s2);
  let rs = (eta * cosi - cost) / (eta * cosi + cost);
  let rp = (cosi - eta * cost) / (cosi + eta * cost);
  return 0.5 * (rs * rs + rp * rp);
}

// I travels toward the surface, N opposes it (dot(I, N) < 0).
// w = 1 when the refracted direction exists, 0 on total internal reflection.
fn refractDir(I : vec3f, N : vec3f, eta : f32) -> vec4f {
  let cosi = -dot(N, I);
  let k = 1.0 - eta * eta * (1.0 - cosi * cosi);
  if (k < 0.0) { return vec4f(0.0, 0.0, 0.0, 0.0); }
  return vec4f(normalize(eta * I + (eta * cosi - sqrt(k)) * N), 1.0);
}

// Sphere at the origin.  xy = near/far roots, disc = discriminant.
fn sphereHit(ro : vec3f, rd : vec3f) -> vec3f {
  let r = u.misc0.w;
  let b = dot(ro, rd);
  let c = dot(ro, ro) - r * r;
  let h = b * b - c;
  if (h < 0.0) { return vec3f(-1.0, -1.0, h); }
  let s = sqrt(h);
  return vec3f(-b - s, -b + s, h);
}

// Dispersion, pinned to IOR_ND at 550 nm so the scale only widens or narrows the
// spread without shifting the mean colour.
//
// Real glass follows Cauchy, where the blue end deviates 2.33x further than the
// red end across 400-700 nm.  That is correct, and it is also why a physically
// exact sphere shows a red fringe about a third the width of its violet one --
// red reads as absent.  u.m0.w blends towards an even spread per nanometre,
// which is the familiar rainbow: the same angular budget for every hue.
// 0 is physically exact, 1 is evenly spread.
const IOR_REF : f32 = 0.012373;   // Cauchy deviation at 400 nm, for normalising

fn iorOf(lam : f32) -> f32 {
  let x = (lam - 550.0) / 150.0;                       // -1 at 400, +1 at 700
  let cauchy = (IOR_B / (lam * lam) - IOR_B / (550.0 * 550.0)) / IOR_REF;
  let shape = mix(cauchy, -x, clamp(u.m0.w, 0.0, 1.0));
  return IOR_ND + u.misc0.z * IOR_REF * shape;
}

// Feature switches (uniform so one build can be bisected from the page).
fn feat(mask : u32) -> bool {
  return (u32(u.misc1.w) & mask) != 0u;
}

// Volumetric shafts, in world space: they fan out from the sun's direction, so
// the ball picks them up in its reflection and transmission as well as the
// backdrop showing them.
fn beams(d : vec3f) -> vec3f {
  let s = u.sun.xyz;
  let a = select(vec3f(0.0, 1.0, 0.0), vec3f(1.0, 0.0, 0.0), abs(s.y) > 0.9);
  let uu = normalize(cross(a, s));
  let vv = cross(s, uu);
  let cd = clamp(dot(d, s), -1.0, 1.0);
  let theta = acos(cd);
  let phi = atan2(dot(d, vv), dot(d, uu));
  let b1 = 0.5 + 0.5 * sin(phi * 5.0 + 1.1);
  let b2 = 0.5 + 0.5 * sin(phi * 9.0 + 4.3);
  let b3 = 0.5 + 0.5 * sin(phi * 17.0 + 2.7);
  let b4 = 0.5 + 0.5 * sin(phi * 29.0 + 0.9);
  let beam = pow(b1, 14.0) * (0.55 + 0.45 * pow(b2, 3.0))
           + 0.45 * pow(b3, 20.0) * (0.5 + 0.5 * pow(b4, 3.0));
  let fall = exp(-theta * 2.1) * smoothstep(0.015, 0.20, theta);
  return vec3f(1.0, 0.83, 0.64) * beam * fall * 1.15;
}

fn lobe(x : f32, mu : f32, s1 : f32, s2 : f32) -> f32 {
  let s = select(s2, s1, x < mu);
  let t = (x - mu) / s;
  return exp(-0.5 * t * t);
}

// Weight sharpening.  The CIE match functions overlap heavily -- x-bar carries a
// second lobe at 442 nm worth 0.36 of its main one -- so a narrow spectral band
// still excites all three channels and the dispersion reads as a wash.  Raising
// the match functions to a power narrows each channel's response and is what
// turns the same physics into a visible saturated spectrum.  Must match
// CMF_SHARP in cover-webgpu.js, which builds the normalising sums.
const CMF_SHARP : f32 = 2.2;

// Wyman/Sloan multi-lobe fit of the CIE 1931 colour matching functions.
fn cieXYZ(lam : f32) -> vec3f {
  let x = 1.056 * lobe(lam, 599.8, 37.9, 31.0)
        + 0.362 * lobe(lam, 442.0, 16.0, 26.7)
        - 0.065 * lobe(lam, 501.1, 20.4, 26.2);
  let y = 0.821 * lobe(lam, 568.8, 46.9, 40.5)
        + 0.286 * lobe(lam, 530.9, 16.3, 31.1);
  let z = 1.217 * lobe(lam, 437.0, 11.8, 36.0)
        + 0.681 * lobe(lam, 459.0, 26.0, 13.8);
  return vec3f(x, y, z);
}

// The three probe rows are pre-multiplied on the CPU so that a spectrally flat
// radiance reconstructs to exactly itself.
fn spectralToRGB(xyz : vec3f) -> vec3f {
  return vec3f(dot(u.m0.xyz, xyz), dot(u.m1.xyz, xyz), dot(u.m2.xyz, xyz));
}

// --------------------------------------------------------------------------
// camera
// --------------------------------------------------------------------------

fn camForward() -> vec3f {
  return normalize(vec3f(0.0, 0.0, 0.0) - u.cam.xyz);
}

fn camRight() -> vec3f {
  return normalize(cross(camForward(), vec3f(0.0, 1.0, 0.0)));
}

fn camUp() -> vec3f {
  return cross(camRight(), camForward());
}

// frag comes from @builtin(position), whose y runs downward; flip it so +y is
// up in view space.
fn cameraRay(frag : vec2f) -> vec3f {
  let ndc = vec2f(frag.x - u.res.x * 0.5, u.res.y * 0.5 - frag.y) / u.res.y;
  let t = u.cam.w;
  return normalize(camForward() + camRight() * ndc.x * t + camUp() * ndc.y * t);
}

// --------------------------------------------------------------------------
// environment
// --------------------------------------------------------------------------

// Sky and sun.  Direction only: this is the "far" part of the probe.
fn atmos(d : vec3f) -> vec3f {
  let t = clamp(u.res.w, 0.0, 1.0);
  let up = clamp(d.y, -1.0, 1.0);

  // Backdrop: a quiet vertical gradient.  The dark version stays almost black
  // so the ball does the talking; the light version is an overcast studio.
  let skyDark  = mix(vec3f(0.0110, 0.0135, 0.0200), vec3f(0.0500, 0.0560, 0.0780),
                     smoothstep(-0.25, 0.95, up));
  let skyLight = mix(vec3f(0.5200, 0.5450, 0.5900), vec3f(0.8400, 0.8550, 0.8800),
                     smoothstep(-0.25, 0.90, up));
  var col = mix(skyDark, skyLight, t);

  // Warm haze piled up on the sun's side of the horizon; it is what makes the
  // table read as a room instead of a void.
  let azH = normalize(vec2f(d.x, d.z) + vec2f(1e-5, 1e-5));
  let sunH = normalize(u.sun.xz + vec2f(1e-5, 1e-5));
  let az = max(dot(azH, sunH), 0.0);
  let band = exp(-abs(d.y) * 5.5);
  if feat(4u) {
    col += mix(vec3f(0.040, 0.028, 0.018), vec3f(0.020, 0.018, 0.016), t)
         * band * (0.25 + 0.75 * az * az * az);
  }

  // A little structure near the horizon: without it the ball has nothing
  // interesting to refract and reads as a marble.
  let ang = atan2(d.z, d.x);
  let strip = 0.5 + 0.5 * sin(ang * 7.0) * sin(ang * 3.3 + 1.7) * sin(ang * 13.0 + 0.4);
  if feat(4u) {
    col += mix(vec3f(0.010, 0.011, 0.014), vec3f(0.030, 0.031, 0.034), t)
         * band * strip * (1.0 - t * 0.4);
  }

  // The sun itself.  A tiny disc with a long, layered halo: the halo is what
  // the bloom pass latches onto.
  let cd = dot(d, u.sun.xyz);
  if (cd > 0.0 && feat(2u)) {
    let disc = smoothstep(0.99993, 0.99999, cd);
    let halo = 14.0 * pow(cd, 2200.0)
             +  2.6 * pow(cd, 260.0)
             +  0.28 * pow(cd, 26.0);
    col += vec3f(1.0, 0.925, 0.815) * (disc * 620.0 + halo) * u.m2.x;
  }
  if feat(1u) { col += beams(d); }
  return col;
}

// Cheap stand-in used only for the ball reflected in the table, where a full
// second refraction is not affordable.
fn proxyEnv(d : vec3f) -> vec3f {
  var col = atmos(d);
  if (d.y < 0.0) {
    let g = mix(vec3f(0.020, 0.022, 0.028), vec3f(0.520, 0.530, 0.560), u.res.w);
    col = mix(col, g, smoothstep(0.0, -0.25, d.y));
  }
  return col;
}

// --------------------------------------------------------------------------
// table top
// --------------------------------------------------------------------------

// The ball as seen in the table.  Same optics as shadeBall -- Fresnel surface
// reflection, sixteen wavelengths, two refractions and the internal bounces --
// so the mirror image carries the refracted scene, the spectral fringes and the
// focused sun.  The only difference is where escaping rays look: shadeBall asks
// traceWorld, which reaches floorShade, which calls this; WGSL forbids that
// cycle, so here the exits read proxyEnv (sky, sun, shafts, a flat table).
//
// `phase` / `stride` select every stride-th wavelength starting at phase, and
// the surface term is scaled by 1/stride.  Calling it once per stratum over a
// set of directions therefore sums to exactly one full-spectrum shade, so the
// per-channel normalisation in u.misc2 still holds.
fn shadeBallMirror(ro : vec3f, rd : vec3f, tHit : f32, phase : u32, stride : u32) -> vec3f {
  let P = ro + rd * tHit;
  let N = normalize(P);
  let cosi = clamp(dot(N, -rd), 0.0, 1.0);
  let F = fresnelDielectric(cosi, 1.0 / IOR_ND);
  var col = proxyEnv(reflect(rd, N)) * F;

  var acc = vec3f(0.0);
  let eps = u.misc0.w * 1e-4;
  for (var i : u32 = phase; i < SPEC_N; i = i + stride) {
    let lam = mix(LAM_LO, LAM_HI, (f32(i) + 0.5) / f32(SPEC_N));
    let n = iorOf(lam);
    let w = pow(max(cieXYZ(lam), vec3f(0.0)), vec3f(CMF_SHARP));
    let enter = refractDir(rd, N, 1.0 / n);
    if (enter.w < 0.5) { continue; }
    var pos = P;
    var dir = enter.xyz;
    var path = 0.0;
    var rad = vec3f(0.0);
    var escaped = false;
    for (var bounce : u32 = 0u; bounce < 3u; bounce = bounce + 1u) {
      let h = sphereHit(pos + dir * eps, dir);
      if (h.y <= 0.0) { break; }
      let exitP = pos + dir * h.y;
      let exitN = normalize(exitP);
      path = path + h.y;
      let out = refractDir(dir, -exitN, n);
      if (out.w < 0.5) {
        dir = reflect(dir, exitN);
        pos = exitP;
        continue;
      }
      rad = proxyEnv(out.xyz);
      escaped = true;
      break;
    }
    if (!escaped) { continue; }
    let trans = exp(-ABSORB * path);
    acc = acc + vec3f(w.x * rad.r, w.y * rad.g, w.z * rad.b) * trans;
  }
  // The spectrum here is one stratum, so scale it up: the frame stays an
  // unbiased estimate of the full sum that the accumulation then averages.
  col += (1.0 - F) * acc * u.misc2.yzw * f32(stride);
  return col;
}

fn sunH2() -> vec2f {
  return normalize(u.sun.xz + vec2f(1e-5, 1e-5));
}

fn floorShade(P : vec3f, V : vec3f, allowBall : bool, footprint : f32) -> vec3f {
  let N = vec3f(0.0, 1.0, 0.0);
  let L = u.sun.xyz;
  let t = clamp(u.res.w, 0.0, 1.0);

  // Soft occlusion by the ball.  A glass sphere does not throw a black shadow,
  // it throws a brighter one, so this only trims the direct term.
  let oc = -P;
  let tca = dot(oc, L);
  var shadow = 1.0;
  if (tca > 0.0) {
    let d = sqrt(max(dot(oc, oc) - tca * tca, 0.0));
    let w = max(u.misc1.z, 1e-3);
    shadow = mix(0.30, 1.0, smoothstep(u.misc0.w * 0.80, u.misc0.w + w, d));
  }

  let albedo = mix(vec3f(0.0380, 0.0400, 0.0480), vec3f(0.3000, 0.3050, 0.3250), t);
  let ndl = max(dot(N, L), 0.0);
  var col = albedo * (u.m2.x * ndl * shadow + mix(0.010, 0.320, t));

  // Caustic: the radial profile built by the CPU from the same refraction model,
  // on the row matching the sun's current elevation.  A pixel covers
  // `footprint` units of table here; using that as the blur radius is what stops
  // the profile from aliasing into horizontal bands where the table is seen
  // edge-on, and it doubles as a stand-in for the sun's angular size and for a
  // surface that is not perfectly smooth.  (An explicit noise warp used to do
  // this job and was itself the banding.)
  let rel = P - u.foot.xyz;
  let r = length(rel.xz);
  let blur = clamp(max(footprint, u.misc0.w * 0.14), 0.0, u.misc1.y * 0.26);
  var cau = vec3f(0.0);
  var wsum = 0.0;
  for (var i : i32 = -2; i <= 2; i = i + 1) {
    let w = 3.0 - abs(f32(i));
    let rr = max(r + f32(i) * 0.5 * blur, 0.0);
    cau = cau + textureSampleLevel(lutTex, lutSmp,
              vec2f(rr / u.misc1.y, u.misc2.x), 0.0).rgb * w;
    wsum = wsum + w;
  }
  cau = cau / wsum;
  let dp = length(P.xz);
  let ao = mix(0.35, 1.0, smoothstep(u.misc0.w * 0.75, u.misc0.w * 2.6, dp));
  col = col * ao;

  let cfall = 1.0 - smoothstep(u.misc1.y * 0.55, u.misc1.y * 1.05, r);
  if feat(8u) { col += cau * u.misc0.y * u.m2.x * cfall; }

  // Glossy table: a tight sun glint plus a broad sheen, stretched across the
  // floor along the light direction the way a real polished top behaves.
  let H = normalize(L + V);
  let nh = clamp(dot(N, H), 0.0, 1.0);
  let stretch = 0.55 + 0.45 * abs(dot(normalize(V.xz + vec2f(1e-5, 1e-5)), sunH2()));
  if feat(16u) {
    col += vec3f(1.0, 0.95, 0.88) * u.m2.x * shadow
         * (pow(nh, 2600.0) * 26.0 + pow(nh, 120.0) * 0.10 * stretch);
  }

  // Semi-metallic top, glossy rather than mirror-flat.
  //
  // Fresnel: Schlick with a roughness-aware grazing limit (Lagarde), so the
  // reflection is weak looking down at the table near the camera and climbs
  // towards the horizon, and climbs again as scrolling lowers the eye.  F0 is
  // a slightly warm metal tint, not the 0.04 of a dielectric.  Nothing clamps
  // the weight any more: the old clamp(F * 2.4, 0, 0.5) saturated for almost
  // every table pixel, which is why the strength never varied.
  //
  // Gloss: a rough metal reflects a cone of directions, not a ray.  Instead of
  // sampling it, the cone is intersected analytically -- the ball's coverage is
  // a smoothstep on the ray's miss distance whose width grows with the distance
  // travelled, so the reflection is crisp where the ball touches the table and
  // softens as it recedes, which is how a real glossy surface behaves.  The
  // environment gets five taps across the same cone.
  let rough = max(u.m1.w, 0.0);
  let cosv = clamp(dot(N, V), 0.0, 1.0);
  let F0 = vec3f(0.20, 0.19, 0.175);
  let Fmax = max(vec3f(1.0 - rough * 2.2), F0);
  let F = F0 + (Fmax - F0) * pow(1.0 - cosv, 5.0);
  let R = reflect(-V, N);

  let ta = normalize(cross(R, vec3f(0.0, 0.0, 1.0)) + vec3f(1e-4, 0.0, 0.0));
  let tb = cross(R, ta);

  // The room is jittered the same way the ball is: one tap per sample, a
  // different point of the cone every frame, converged by the accumulation
  // buffer.  Five fixed directions left the same four-way structure here that
  // they left in the sphere, for five times the cost.
  let e1 = hash21(P.xz * 43.1 + vec2f(u.m2.y * 5.13, 7.7));
  let e2 = hash21(P.xz * 77.9 + vec2f(31.3, u.m2.y * 2.29));
  let eang = e1 * 6.2831853;
  let erad = sqrt(e2) * rough * 0.75;
  let env = proxyEnv(normalize(R + (ta * cos(eang) + tb * sin(eang)) * erad));

  var refl = env * mix(1.0, 0.62, t);

  if (allowBall && feat(32u)) {
    let ro = P + N * 1e-3;
    let rad = u.misc0.w;
    let tc = dot(-ro, R);                       // distance to closest approach
    if (tc > 0.0) {
      let closest = ro + R * tc;
      let miss = length(closest);               // ray's distance from the centre
      let w = max(rough * tc, 0.004);           // cone radius at that distance
      let cover = 1.0 - smoothstep(rad - w, rad + w, miss);
      if (cover > 0.0) {
        // Shade where the reflected ray really meets the sphere.  The closest-
        // approach point lies *inside* the ball for every ray that hits it, and
        // normalising it gives the silhouette normal -- which is what the old
        // code used, so the whole mirror image was shaded as if it were rim.
        // Rays that only graze the gloss fringe are pulled onto the sphere so
        // the fringe continues the limb's colour.
        // Glossy interior: one ray, jittered across the cone.  Four fixed taps
        // leave visible directional structure; a stochastic tap converged by
        // the accumulation buffer has none.  A tap that falls off the limb is
        // pulled back onto it so the edge keeps the limb's colour; the analytic
        // `cover` above still shapes the outline itself.
        let j1 = hash21(P.xz * 91.7 + vec2f(u.m2.y * 1.37, u.m2.y * 2.71));
        let j2 = hash21(P.xz * 57.3 + vec2f(u.m2.y * 3.11, 19.7));
        let ang = j1 * 6.2831853;
        let rr2 = sqrt(j2) * rough * 0.75;
        let off = (ta * cos(ang) + tb * sin(ang)) * rr2;
        var rdir = normalize(R + off);
        var th = sphereHit(ro, rdir).x;
        if (th <= 0.0) {
          let near = ro + rdir * max(dot(-ro, rdir), 0.0);
          let aim = normalize(near + vec3f(0.0, 1e-5, 0.0)) * rad * 0.999;
          rdir = normalize(aim - ro);
          th = sphereHit(ro, rdir).x;
        }
        if (th > 0.0) {
          // Full spectrum every frame.  Stratifying wavelengths across frames
          // makes each sample a different hue, and the noise that survives
          // the average is chromatic -- it reads as a colour cast in dim areas
          // rather than as grain, which is much worse than the 4x cost saved.
          let ballCol = shadeBallMirror(ro, rdir, th, 0u, 1u);
          refl = mix(refl, ballCol, cover);
        }
      }
    }
  }

  // Energy split: what the surface reflects it does not also scatter.
  col = col * (vec3f(1.0) - F) + refl * F;
  return col;
}

// Radiance arriving at P from direction d, one bounce deep.
fn traceWorld(P : vec3f, d : vec3f, allowBall : bool) -> vec3f {
  var col = atmos(d);
  if (d.y < -1e-4) {
    let t = (u.misc1.x - P.y) / d.y;
    if (t > 0.0) {
      let Pf = P + d * t;
      let pixAng = 2.0 * u.cam.w / u.res.y;
      let footprint = t * pixAng / max(abs(d.y), 0.02);
      let fl = floorShade(Pf, -d, allowBall, footprint);
      let fog = 1.0 - exp(-t * 0.085);
      // The fog target must be the exact limit the sky reaches at the horizon.
      // Biasing y even a little (0.02 rad) is enough for the direction-shaped
      // terms -- the shafts and the sun halo -- to land on a different value,
      // which shows up as a hard horizontal seam.
      let hz = atmos(normalize(vec3f(d.x, 0.0, d.z)));
      col = mix(fl, hz, fog);
    }
  }
  return col;
}

// --------------------------------------------------------------------------
// the ball
// --------------------------------------------------------------------------

fn shadeBall(ro : vec3f, rd : vec3f, tHit : f32) -> vec3f {
  let P = ro + rd * tHit;
  let N = normalize(P);
  let cosi = clamp(dot(N, -rd), 0.0, 1.0);
  let F = fresnelDielectric(cosi, 1.0 / IOR_ND);

  // Surface reflection.  Grazing angles pick up the rim light that outlines a
  // glass sphere against a bright backdrop.
  var col = traceWorld(P + N * 1e-3, reflect(rd, N), false) * F;

  // Transmission, one wavelength at a time.  The environment is an RGB colour,
  // not a measured spectrum, so each sample is weighted by its own channel's
  // colour-matching function and normalised per channel.  Pushing RGB through
  // XYZ->sRGB afterwards would mix the channels through that matrix's
  // off-diagonal terms and warm every highlight; this keeps a uniform field
  // exactly itself.
  var acc = vec3f(0.0);
  let eps = u.misc0.w * 1e-4;
  for (var i : u32 = 0u; i < SPEC_N; i = i + 1u) {
    let lam = mix(LAM_LO, LAM_HI, (f32(i) + 0.5) / f32(SPEC_N));
    let n = iorOf(lam);
    let w = pow(max(cieXYZ(lam), vec3f(0.0)), vec3f(CMF_SHARP));

    let enter = refractDir(rd, N, 1.0 / n);
    if (enter.w < 0.5) { continue; }

    var pos = P;
    var dir = enter.xyz;
    var path = 0.0;
    var rad = vec3f(0.0);
    var escaped = false;

    // Two refraction events, plus at most two internal reflections: that is
    // enough to catch the bright band along the limb where the exit is past
    // the critical angle.
    for (var bounce : u32 = 0u; bounce < 3u; bounce = bounce + 1u) {
      let h = sphereHit(pos + dir * eps, dir);
      if (h.y <= 0.0) { break; }
      let exitP = pos + dir * h.y;
      let exitN = normalize(exitP);
      path = path + h.y;

      let out = refractDir(dir, -exitN, n);
      if (out.w < 0.5) {
        dir = reflect(dir, exitN);
        pos = exitP;
        continue;
      }
      rad = traceWorld(exitP + out.xyz * eps, out.xyz, true);
      escaped = true;
      break;
    }
    if (!escaped) { continue; }

    let trans = exp(-ABSORB * path);
    acc = acc + vec3f(w.x * rad.r, w.y * rad.g, w.z * rad.b) * trans;
  }

  col += (1.0 - F) * acc * u.misc2.yzw;
  return col;
}

// --------------------------------------------------------------------------
// light shafts in the air behind the ball
// --------------------------------------------------------------------------

// --------------------------------------------------------------------------
// passes
// --------------------------------------------------------------------------

// One oversized triangle covers the viewport; no vertex buffer, no index.
@vertex
fn vs_dummy(@builtin(vertex_index) vi : u32) -> @builtin(position) vec4f {
  var corner = array<vec2f, 3>(vec2f(-1.0, -1.0), vec2f(3.0, -1.0), vec2f(-1.0, 3.0));
  return vec4f(corner[vi], 0.0, 1.0);
}

@fragment
fn fs_scene(@builtin(position) frag : vec4f) -> @location(0) vec4f {
  let ro = u.cam.xyz;
  let rd = cameraRay(frag.xy);
  let hit = sphereHit(ro, rd);

  // Debug: paint what each pixel actually is.  Sky red, table green, ball blue,
  // with the caustic profile shown as brightness on top of the green.
  if feat(64u) {
    var dbg = vec3f(1.0, 0.0, 0.0);
    if (rd.y < -1e-4) {
      let tt = (u.misc1.x - ro.y) / rd.y;
      if (tt > 0.0) {
        let pf = ro + rd * tt;
        let rr = length((pf - u.foot.xyz).xz);
        let cc = textureSampleLevel(lutTex, lutSmp, vec2f(rr / u.misc1.y, 0.5), 0.0).r;
        dbg = vec3f(0.0, 0.25 + cc, 0.0);
      }
    }
    if (hit.x > 0.0) { dbg = vec3f(0.0, 0.0, 1.0); }
    return vec4f(dbg, 1.0);
  }

  var col : vec3f;
  if (hit.x > 0.0) {
    col = shadeBall(ro, rd, hit.x);
    // Analytic coverage on the silhouette: the discriminant crosses zero
    // exactly at the rim, so one smoothstep removes the stair-stepping a
    // quadratic edge would otherwise show.
    let t = hit.x;
    let pixAng = 2.0 * u.cam.w / u.res.y;
    let widen = 2.0 * (u.misc0.w * 1.05) * pixAng * t;
    let cover = smoothstep(0.0, max(widen, 1e-6), hit.z);
    if (cover < 0.999) {
        col = mix(traceWorld(ro, rd, true), col, cover);
    }
    // Alpha carries the ball's coverage through the resolve to the composite,
    // which grades the ball (and only the ball) in light mode.
    return vec4f(col, cover);
  } else {
    col = traceWorld(ro, rd, true);
  }
  return vec4f(col, 0.0);
}

// Temporal resolve: exponential average of this frame over the previous one.
// A summed buffer with a reset cannot express a bounded history, and a bounded
// history is what keeps the picture denoised while it is moving -- the cost is a
// short trail, which is accepted here.
@fragment
fn fs_resolve(@builtin(position) frag : vec4f) -> @location(0) vec4f {
  let uv = frag.xy / u.res.xy;
  let cur = textureSampleLevel(srcTex, bloomSmp, uv, 0.0);
  let prev = textureSampleLevel(histTex, bloomSmp, uv, 0.0);
  return mix(prev, cur, clamp(u.m2.z, 0.0, 1.0));
}

// 4x4 box downsample with a soft-knee threshold, used to seed the bloom chain.
@fragment
fn fs_down(@builtin(position) frag : vec4f) -> @location(0) vec4f {
  let dim = vec2f(textureDimensions(srcTex));
  var s = vec3f(0.0);
  for (var y : u32 = 0u; y < 2u; y = y + 1u) {
    for (var x : u32 = 0u; x < 2u; x = x + 1u) {
      let o = vec2f(f32(x), f32(y)) - 0.5;
      let p = (frag.xy * 2.0 + o) / dim;
      s = s + textureSampleLevel(srcTex, bloomSmp, p, 0.0).rgb;
    }
  }
  s = s * 0.25;
  let knee = bloomParams.x;
  let lum = max(s.r, max(s.g, s.b));
  let w = clamp((lum - knee) / max(knee, 1e-3), 0.0, 1.0);
  return vec4f(s * w * w, 1.0);
}

// Separable gaussian.  bloomParams.zw carry (direction * radius).
@fragment
fn fs_blur(@builtin(position) frag : vec4f) -> @location(0) vec4f {
  let dim = vec2f(textureDimensions(srcTex));
  let uv = frag.xy / dim;
  let step = bloomParams.zw / dim;
  var s = textureSampleLevel(srcTex, bloomSmp, uv, 0.0).rgb * 0.227027;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv + step, 0.0).rgb * 0.1945946;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv - step, 0.0).rgb * 0.1945946;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv + step * 2.0, 0.0).rgb * 0.1216216;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv - step * 2.0, 0.0).rgb * 0.1216216;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv + step * 3.0, 0.0).rgb * 0.0540541;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv - step * 3.0, 0.0).rgb * 0.0540541;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv + step * 4.0, 0.0).rgb * 0.0162162;
  s = s + textureSampleLevel(srcTex, bloomSmp, uv - step * 4.0, 0.0).rgb * 0.0162162;
  return vec4f(s, 1.0);
}

fn aces(x : vec3f) -> vec3f {
  let a = 2.51; let b = 0.03; let c = 2.43; let d = 0.59; let e = 0.14;
  return clamp((x * (a * x + b)) / (x * (c * x + d) + e), vec3f(0.0), vec3f(1.0));
}

@fragment
fn fs_composite(@builtin(position) frag : vec4f) -> @location(0) vec4f {
  let uv = frag.xy / u.res.xy;
  let src = textureSampleLevel(srcTex, bloomSmp, uv, 0.0);
  var col = src.rgb;
  let bw = u.misc0.x;
  col = col + textureSampleLevel(bloomTex1, bloomSmp, uv, 0.0).rgb * (0.85 * bw);
  col = col + textureSampleLevel(bloomTex2, bloomSmp, uv, 0.0).rgb * (0.70 * bw);

  col = aces(col * u.sun.w);
  let luma = dot(col, vec3f(0.2126, 0.7152, 0.0722));
  col = clamp(mix(vec3f(luma), col, 1.45), vec3f(0.0), vec3f(1.0));

  // Gentle vignette; keeps the eye on the ball without a visible frame.
  let q = (uv - 0.5) * vec2f(1.0, 1.15);
  col = col * (1.0 - 0.30 * pow(clamp(length(q) * 1.35, 0.0, 1.0), 2.4));

  col = pow(max(col, vec3f(0.0)), vec3f(1.0 / 2.2));

  // Light mode only: against the pale sky the refracted image sits in a narrow
  // band just below white and reads as flat grey.  Stretch it about a pivot and
  // lift its chroma, inside the ball's coverage mask; dark mode (theme 0) and
  // everything outside the ball are left exactly as they were.
  let m = clamp(src.a, 0.0, 1.0) * clamp(u.res.w, 0.0, 1.0);
  if (m > 0.0) {
    // Contrast acts on luminance only, so it does not also scale the chroma
    // (stretching each channel would multiply the colour differences by the
    // same gain and leave saturation nothing to do).
    let lw = vec3f(0.2126, 0.7152, 0.0722);
    let l0 = dot(col, lw);
    var l1 = u.m0.z + (l0 - u.m0.z) * u.m0.x;
    // Soft shoulder above 0.88 so the stretch never flattens highlights to white.
    let s0 = 0.88;
    if (l1 > s0) { l1 = s0 + (1.0 - s0) * (1.0 - exp(-(l1 - s0) / (1.0 - s0))); }
    var g = col + vec3f(max(l1, 0.0) - l0);
    // Vibrance-style: the near-neutral body of the ball only gets part of the
    // boost, so the faint sky tint does not turn into a uniform colour cast,
    // while the dispersion fringes (already chromatic) get all of it.
    let gl = dot(g, lw);
    let chroma = max(g.r, max(g.g, g.b)) - min(g.r, min(g.g, g.b));
    let sat = mix(1.0 + (u.m0.y - 1.0) * 0.35, u.m0.y, smoothstep(0.02, 0.08, chroma));
    g = vec3f(gl) + (g - vec3f(gl)) * sat;
    col = mix(col, clamp(g, vec3f(0.0), vec3f(1.0)), m);
  }

  // Ordered-ish dither: without it the near-black gradient bands badly on
  // 8-bit displays.
  let d = hash21(frag.xy + fract(u.res.z) * 91.7) - 0.5;
  col = col + d / 255.0;
  return vec4f(col, 1.0);
}
