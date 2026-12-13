// Crystal-ball hero for the home page.
//
// Everything the picture needs is computed analytically in one fragment pass;
// see cover-webgpu.wgsl for the optical model.  This module owns the parts a
// shader cannot do cheaply:
//
//   * the caustic profile.  The ball is rotationally symmetric about the sun
//     axis, so the pattern it burns into the table depends on one number: the
//     distance from where that axis crosses the table.  We trace the full pupil
//     once on the CPU, with the same double refraction the shader uses, and
//     deposit the rays into a radial histogram.  The result is a 1-D texture
//     that already contains the dispersion, because every wavelength is traced
//     with its own index of refraction.
//   * the spectral-to-RGB matrix, so a flat spectrum round-trips to itself.
//   * WebGPU plumbing, sizing, and the graceful fallback: if any of this fails
//     the theme's static cover background simply stays visible.
//
// The module is deliberately conservative about running: it idles when the
// cover scrolls out of view, when the tab is hidden, and when the user asks for
// reduced motion.

const CFG = {
  radius: 1.0,
  camY: 0.42,
  camYMin: -0.82, // just above the table top, at y = -1
  camZ: 4.95,
  fov: 0.82, // 2 * tan(fovY / 2); ndc.y spans +-0.5
  // Sun angles rather than a vector, because both the mouse and the caustic
  // table are parameterised by them.  Elevation matters optically: the paraxial
  // focus of a sphere sits 1.5 R along the light axis, so a low sun focuses
  // well above the table and the beam arrives already diverging.
  sunElev: 47,
  sunAzim: -34,
  sunElev0: 47,
  sunAzim0: -34,
  // Time constants, in seconds.  The light is the slower of the two: it should
  // feel like it is being pushed around, not switched.
  camTau: 0.12,
  sunTau: 0.20,
  elevSwing: 16,
  azimSwing: 26,
  dispersion: 6.0,
  // 0 = Cauchy (blue spreads 2.33x more than red), 1 = even per nm.  Even is
  // what makes red read as a colour instead of a sliver.
  spectralEvenness: 1.0,
  // Table gloss: half-angle of the reflected cone, radians.  0 is a mirror.
  tableRoughness: 0.05,
  sunStrength: 2.0,
  exposure: 0.86,
  causticGain: 0.78,
  bloom: 1.0,
  flags: 63,
  // Light-mode grade of the ball only (fs_composite, masked by ball coverage).
  // In display space: stretch about the pivot, then scale chroma about luma.
  lightContrast: 4.0,
  lightSaturation: 6.0,
  lightPivot: 0.80,
  bloomThreshold: 1.1,
  // Samples to accumulate before the picture is considered converged.
  accMax: 24,
  // Temporal blend once the picture is moving: the trail is accepted so the
  // jittered reflection stays denoised at all times.
  alphaMotion: 0.22,
  pixelBudget: 2.2e6,
};

const LAM_LO = 400;
const LAM_HI = 700;
const SPEC_N = 16;
const CAUSTIC_SIZE = 1024;
const CAUSTIC_RMAX = 4.5;
// The ball is rotationally symmetric about the sun axis, so the caustic profile
// depends only on the sun's elevation -- never its azimuth.  Baking a row per
// elevation turns "the sun moves" into a texture lookup instead of a rebuild.
const ELEV_LO = 12;
const ELEV_HI = 78;
const ELEV_ROWS = 16;

function sunVector(elevDeg, azimDeg) {
  const e = (elevDeg * Math.PI) / 180;
  const a = (azimDeg * Math.PI) / 180;
  return [Math.cos(e) * Math.sin(a), Math.sin(e), -Math.cos(e) * Math.cos(a)];
}

// Where the light axis through the sphere centre crosses the table.
function footPoint(sun, radius) {
  const t = radius / sun[1];
  return [-sun[0] * t, -sun[1] * t, -sun[2] * t];
}

function elevationSlot(elevDeg) {
  return Math.min(1, Math.max(0, (elevDeg - ELEV_LO) / (ELEV_HI - ELEV_LO)));
}

// ---------------------------------------------------------------------------
// colour
// ---------------------------------------------------------------------------

function lobe(x, mu, s1, s2) {
  const s = x < mu ? s1 : s2;
  const t = (x - mu) / s;
  return Math.exp(-0.5 * t * t);
}

// Wyman, Sloan & Shirley (2013), multi-lobe fit of the CIE 1931 observer.
function cieXYZ(l) {
  return [
    1.056 * lobe(l, 599.8, 37.9, 31.0) + 0.362 * lobe(l, 442.0, 16.0, 26.7) -
      0.065 * lobe(l, 501.1, 20.4, 26.2),
    0.821 * lobe(l, 568.8, 46.9, 40.5) + 0.286 * lobe(l, 530.9, 16.3, 31.1),
    1.217 * lobe(l, 437.0, 11.8, 36.0) + 0.681 * lobe(l, 459.0, 26.0, 13.8),
  ];
}

const XYZ_TO_SRGB = [
  [3.2406, -1.5372, -0.4986],
  [-0.9689, 1.8758, 0.0415],
  [0.0557, -0.204, 1.057],
];
const D65 = [0.95047, 1.0, 1.08883];

function wavelengths() {
  const out = [];
  for (let i = 0; i < SPEC_N; i++) out.push(LAM_LO + (LAM_HI - LAM_LO) * ((i + 0.5) / SPEC_N));
  return out;
}

// Rows of the matrix that turns a sum of CMF-weighted radiances into linear
// sRGB.  The per-axis scale folds in the D65 white point, so 16 samples of a
// constant spectrum reconstruct to exactly that constant.
// Per-channel sum of the colour matching functions, used to normalise the
// shader's spectral accumulation so a flat field round-trips exactly.
// Must match CMF_SHARP in the shader.
const CMF_SHARP = 2.2;

function cmfSums(lams) {
  const sum = [0, 0, 0];
  for (const l of lams) {
    const w = cieXYZ(l);
    sum[0] += Math.pow(Math.max(w[0], 0), CMF_SHARP);
    sum[1] += Math.pow(Math.max(w[1], 0), CMF_SHARP);
    sum[2] += Math.pow(Math.max(w[2], 0), CMF_SHARP);
  }
  return sum;
}

function spectralMatrix(lams) {
  const sum = [0, 0, 0];
  for (const l of lams) {
    const w = cieXYZ(l);
    sum[0] += w[0];
    sum[1] += w[1];
    sum[2] += w[2];
  }
  const k = [D65[0] / sum[0], D65[1] / sum[1], D65[2] / sum[2]];
  return XYZ_TO_SRGB.map((row) => [row[0] * k[0], row[1] * k[1], row[2] * k[2]]);
}

// ---------------------------------------------------------------------------
// optics
// ---------------------------------------------------------------------------

const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [
  a[1] * b[2] - a[2] * b[1],
  a[2] * b[0] - a[0] * b[2],
  a[0] * b[1] - a[1] * b[0],
];
const norm = (a) => {
  const l = Math.hypot(a[0], a[1], a[2]);
  return [a[0] / l, a[1] / l, a[2] / l];
};

function refract(i, n, eta) {
  const cosi = -dot(n, i);
  const k = 1 - eta * eta * (1 - cosi * cosi);
  if (k < 0) return null;
  return norm(add(mul(i, eta), mul(n, eta * cosi - Math.sqrt(k))));
}

function reflect(i, n) {
  return norm(sub(i, mul(n, 2 * dot(i, n))));
}

function hitSphere(ro, rd, r) {
  const b = dot(ro, rd);
  const c = dot(ro, ro) - r * r;
  const h = b * b - c;
  if (h < 0) return null;
  const s = Math.sqrt(h);
  return [-b - s, -b + s];
}

// Must stay identical to iorOf() in the shader, or the caustic's colours drift
// away from the ball's.
const IOR_REF = 0.012373; // Cauchy deviation at 400 nm
function iorOf(lam, scale, evenness) {
  const x = (lam - 550) / 150;
  const cauchy = (4200 / (lam * lam) - 4200 / (550 * 550)) / IOR_REF;
  const shape = cauchy * (1 - evenness) + -x * evenness;
  return 1.5 + scale * IOR_REF * shape;
}

// Follow one parallel ray of sunlight from the pupil of the ball to the table.
// Returns { r, trans } with r measured from where the sun axis crosses the
// table, or null when the ray is absorbed by a grazing exit or hits the table
// too far away to matter.
function causticRay(h, lam, L, R, floorY, dispersion, evenness) {
  const a = Math.abs(L[0]) < 0.9 ? [1, 0, 0] : [0, 1, 0];
  const u = norm(cross(a, L));
  const v = cross(L, u);

  const ro = add(mul(L, -2 * R), mul(u, h));
  const t = hitSphere(ro, L, R);
  if (!t) return null;

  const p1 = add(ro, mul(L, t[0]));
  const n1 = norm(p1);
  const n = iorOf(lam, dispersion, evenness);
  let dir = refract(L, n1, 1 / n);
  if (!dir) return null;

  let pos = p1;
  let trans = 1;
  for (let bounce = 0; bounce < 4; bounce++) {
    const t2 = hitSphere(add(pos, mul(dir, 1e-4)), dir, R);
    if (!t2) return null;
    const p2 = add(pos, mul(dir, t2[1]));
    trans *= Math.exp(-0.035 * t2[1]);
    const n2 = norm(p2);
    const out = refract(dir, mul(n2, -1), n);
    if (!out) {
      dir = reflect(dir, n2);
      pos = p2;
      continue;
    }
    if (Math.abs(out[1]) < 1e-5) return null;
    const s = (floorY - p2[1]) / out[1];
    if (s < 0 || s > 80) return null;
    const pf = add(p2, mul(out, s));
    return { r: Math.hypot(pf[0], pf[2]), trans };
  }
  return null;
}

// Trace the whole pupil and fold the result into a radial profile.  Energy is
// what the ray carries (proportional to its distance from the axis, since a
// ring of radius h has area 2*pi*h*dh) divided by the ring area it lands on,
// which is exactly where the concentration comes from.
function buildCausticProfile({ sunDir, R, floorY, dispersion, evenness, lams, matrix }) {
  const L = mul(norm(sunDir), -1);
  const foot = mul(norm(sunDir), -R / norm(sunDir)[1]);

  const xyzBins = new Float64Array(CAUSTIC_SIZE * 3).fill(0);
  const dr = CAUSTIC_RMAX / CAUSTIC_SIZE;
  const N = 6000;

  for (const lam of lams) {
    const w = cieXYZ(lam);
    for (let i = 0; i < N; i++) {
      const h = -R + (2 * R * (i + 0.5)) / N;
      const res = causticRay(h, lam, L, R, floorY, dispersion, evenness);
      if (!res) continue;
      const bin = Math.floor((res.r / CAUSTIC_RMAX) * CAUSTIC_SIZE);
      if (bin < 0 || bin >= CAUSTIC_SIZE) continue;
      const e = Math.abs(h) * res.trans;
      xyzBins[bin * 3] += e * w[0];
      xyzBins[bin * 3 + 1] += e * w[1];
      xyzBins[bin * 3 + 2] += e * w[2];
    }
  }

  // XYZ -> irradiance per unit table area, then to linear sRGB.  Energy that
  // lands in a ring of area 2*pi*r*dr is what makes a caustic a caustic.
  const channels = [0, 1, 2].map((ch) => {
    const out = new Float32Array(CAUSTIC_SIZE);
    for (let b = 0; b < CAUSTIC_SIZE; b++) {
      const r = Math.max((b + 0.5) * dr, dr * 0.5);
      const area = 2 * Math.PI * r * dr;
      const xyz = [xyzBins[b * 3] / area, xyzBins[b * 3 + 1] / area, xyzBins[b * 3 + 2] / area];
      out[b] = matrix[ch][0] * xyz[0] + matrix[ch][1] * xyz[1] + matrix[ch][2] * xyz[2];
    }
    return out;
  });

  // A real sun is not a point and glass is never perfect: blur the profile so
  // the ring reads as a caustic instead of a razor line.
  const sigmaBins = (0.055 / dr) | 0;
  const smoothed = channels.map((src) => gaussian1d(src, sigmaBins));

  // Renormalise so the shader gets a 0..1 texture and a single gain.
  let peak = 0;
  for (let b = 0; b < CAUSTIC_SIZE; b++) {
    for (let c = 0; c < 3; c++) peak = Math.max(peak, smoothed[c][b]);
  }
  const scale = peak > 0 ? 1 / peak : 1;

  const data = new Float32Array(CAUSTIC_SIZE * 4);
  for (let b = 0; b < CAUSTIC_SIZE; b++) {
    data[b * 4 + 0] = Math.max(smoothed[0][b] * scale, 0);
    data[b * 4 + 1] = Math.max(smoothed[1][b] * scale, 0);
    data[b * 4 + 2] = Math.max(smoothed[2][b] * scale, 0);
    data[b * 4 + 3] = 1;
  }
  return { data, foot, peak };
}

// One profile per elevation slot.  Rows are normalised independently so every
// sun height actually shows a caustic; the single gain then scales them all.
function buildCausticField({ R, floorY, dispersion, evenness, lams, matrix }) {
  const rowLen = CAUSTIC_SIZE * 4;
  const data = new Float32Array(rowLen * ELEV_ROWS);
  for (let row = 0; row < ELEV_ROWS; row++) {
    const elev = ELEV_LO + ((ELEV_HI - ELEV_LO) * row) / (ELEV_ROWS - 1);
    const prof = buildCausticProfile({
      sunDir: sunVector(elev, 0),
      R,
      floorY,
      dispersion,
      evenness,
      lams,
      matrix,
    });
    data.set(prof.data, row * rowLen);
  }
  return data;
}

function gaussian1d(src, sigma) {
  const n = src.length;
  const out = new Float32Array(n);
  const radius = Math.max(1, Math.ceil(sigma * 3));
  const w = [];
  let wsum = 0;
  for (let i = -radius; i <= radius; i++) {
    const v = Math.exp(-0.5 * (i / sigma) * (i / sigma));
    w.push(v);
    wsum += v;
  }
  for (let i = 0; i < n; i++) {
    let acc = 0;
    for (let j = -radius; j <= radius; j++) {
      const k = Math.min(n - 1, Math.max(0, i + j));
      acc += src[k] * w[j + radius];
    }
    out[i] = acc / wsum;
  }
  return out;
}

// ---------------------------------------------------------------------------
// renderer
// ---------------------------------------------------------------------------

const state = {
  device: null,
  context: null,
  ready: false,
  failed: false,
  raf: 0,
  visible: true,
  theme: 0,
  scale: 1,
  width: 0,
  height: 0,
  tex: null,
  bgs: null,
  params: null,
  accN: 0,
  alpha: 1,
  camY: 0.42,
  camYTarget: 0.42,
  lastTick: 0,
  lastAdjust: 0,
  slowFrames: 0,
  frameEma: 16,
};

let modulePromise = null;

async function loadShader() {
  if (!modulePromise) {
    modulePromise = fetch(new URL('./cover-webgpu.wgsl', import.meta.url))
      .then((r) => {
        if (!r.ok) throw new Error(`shader fetch failed: ${r.status}`);
        return r.text();
      });
  }
  return modulePromise;
}

function themeValue() {
  const attr = document.documentElement.getAttribute('color-scheme');
  if (attr === 'dark') return 0;
  if (attr === 'light') return 1;
  const mq = window.matchMedia('(prefers-color-scheme: dark)');
  return mq.matches ? 0 : 1;
}

function hdrTexture(device, w, h) {
  return device.createTexture({
    size: { width: Math.max(1, w), height: Math.max(1, h) },
    format: 'rgba16float',
    usage:
      GPUTextureUsage.RENDER_ATTACHMENT |
      GPUTextureUsage.TEXTURE_BINDING |
      GPUTextureUsage.COPY_SRC,
  });
}

function createRenderer(device, canvas, canvasFormat, code, lut) {
  const module = device.createShaderModule({ code });
  // WGSL mistakes are reported asynchronously and would otherwise just leave a
  // black canvas, so surface them.
  state.shaderErrors = [];
  module.getCompilationInfo().then((info) => {
    for (const m of info.messages) {
      if (m.type !== 'info') state.shaderErrors.push(`${m.type} ${m.lineNum}:${m.linePos} ${m.message}`);
    }
    if (state.shaderErrors.length) console.error('[cover] WGSL:', state.shaderErrors.join('\n'));
  });
  const ctx = canvas.getContext('webgpu');
  ctx.configure({ device, format: canvasFormat, alphaMode: 'opaque' });

  const uniform = device.createBuffer({
    size: 10 * 16,
    usage: GPUBufferUsage.UNIFORM | GPUBufferUsage.COPY_DST,
  });
  const uniformData = new Float32Array(10 * 4);

  const lutTex = device.createTexture({
    size: { width: CAUSTIC_SIZE, height: ELEV_ROWS },
    format: 'rgba16float',
    usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST,
  });
  const lutSampler = device.createSampler({
    magFilter: 'linear',
    minFilter: 'linear',
    addressModeU: 'clamp-to-edge',
    addressModeV: 'clamp-to-edge',
  });
  const linearSampler = device.createSampler({ magFilter: 'linear', minFilter: 'linear' });

  const scenePipeline = device.createRenderPipeline({
    layout: 'auto',
    vertex: { module, entryPoint: 'vs_dummy' },
    fragment: { module, entryPoint: 'fs_scene', targets: [{ format: 'rgba16float' }] },
    primitive: { topology: 'triangle-list' },
  });

  const downPipeline = device.createRenderPipeline({
    layout: 'auto',
    vertex: { module, entryPoint: 'vs_dummy' },
    fragment: { module, entryPoint: 'fs_down', targets: [{ format: 'rgba16float' }] },
    primitive: { topology: 'triangle-list' },
  });

  const blurPipeline = device.createRenderPipeline({
    layout: 'auto',
    vertex: { module, entryPoint: 'vs_dummy' },
    fragment: { module, entryPoint: 'fs_blur', targets: [{ format: 'rgba16float' }] },
    primitive: { topology: 'triangle-list' },
  });

  const compositePipeline = device.createRenderPipeline({
    layout: 'auto',
    vertex: { module, entryPoint: 'vs_dummy' },
    fragment: { module, entryPoint: 'fs_composite', targets: [{ format: canvasFormat }] },
    primitive: { topology: 'triangle-list' },
  });

  const resolvePipeline = device.createRenderPipeline({
    layout: 'auto',
    vertex: { module, entryPoint: 'vs_dummy' },
    fragment: { module, entryPoint: 'fs_resolve', targets: [{ format: 'rgba16float' }] },
    primitive: { topology: 'triangle-list' },
  });

  const sceneBgl = scenePipeline.getBindGroupLayout(0);
  const downBgl = downPipeline.getBindGroupLayout(0);
  const blurBgl = blurPipeline.getBindGroupLayout(0);
  const compositeBgl = compositePipeline.getBindGroupLayout(0);
  const resolveBgl = resolvePipeline.getBindGroupLayout(0);

  const passParams = [];
  for (let i = 0; i < 6; i++) {
    passParams.push({
      buffer: device.createBuffer({
        size: 16,
        usage: GPUBufferUsage.UNIFORM | GPUBufferUsage.COPY_DST,
      }),
    });
  }

  const view = {};
  const lutView = lutTex.createView();

  function allocate(width, height) {
    const w = Math.max(1, Math.round(width));
    const h = Math.max(1, Math.round(height));
    if (w === state.width && h === state.height && state.tex) return;

    for (const t of Object.values(view)) t?.destroy?.();
    view.scene = hdrTexture(device, w, h);
    const halfW = Math.max(1, w >> 1);
    const halfH = Math.max(1, h >> 1);
    const quarterW = Math.max(1, w >> 2);
    const quarterH = Math.max(1, h >> 2);
    view.b1a = hdrTexture(device, halfW, halfH);
    view.b1b = hdrTexture(device, halfW, halfH);
    view.b2a = hdrTexture(device, quarterW, quarterH);
    view.b2b = hdrTexture(device, quarterW, quarterH);
    view.histA = hdrTexture(device, w, h);
    view.histB = hdrTexture(device, w, h);

    state.width = w;
    state.height = h;

    const s1 = view.scene.createView();
    const b1a = view.b1a.createView();
    const b1b = view.b1b.createView();
    const b2a = view.b2a.createView();
    const b2b = view.b2b.createView();
    const histA = view.histA.createView();
    const histB = view.histB.createView();
    view.s1 = s1;
    view.b1aV = b1a;
    view.b1bV = b1b;
    view.b2aV = b2a;
    view.b2bV = b2b;
    view.histA = histA;
    view.histB = histB;
    state.histCurV = histA;
    state.histPrevV = histB;

    state.bgs = {
      scene: device.createBindGroup({
        layout: sceneBgl,
        entries: [
          { binding: 0, resource: { buffer: uniform } },
          { binding: 1, resource: lutView },
          { binding: 2, resource: lutSampler },
        ],
      }),
      blur1h: device.createBindGroup({
        layout: blurBgl,
        entries: [
          { binding: 3, resource: linearSampler },
          { binding: 4, resource: b1a },
          { binding: 5, resource: { buffer: passParams[1].buffer } },
        ],
      }),
      blur1v: device.createBindGroup({
        layout: blurBgl,
        entries: [
          { binding: 3, resource: linearSampler },
          { binding: 4, resource: b1b },
          { binding: 5, resource: { buffer: passParams[2].buffer } },
        ],
      }),
      down2: device.createBindGroup({
        layout: downBgl,
        entries: [
          { binding: 3, resource: linearSampler },
          { binding: 4, resource: b1a },
          { binding: 5, resource: { buffer: passParams[3].buffer } },
        ],
      }),
      blur2h: device.createBindGroup({
        layout: blurBgl,
        entries: [
          { binding: 3, resource: linearSampler },
          { binding: 4, resource: b2a },
          { binding: 5, resource: { buffer: passParams[4].buffer } },
        ],
      }),
      blur2v: device.createBindGroup({
        layout: blurBgl,
        entries: [
          { binding: 3, resource: linearSampler },
          { binding: 4, resource: b2b },
          { binding: 5, resource: { buffer: passParams[5].buffer } },
        ],
      }),
    };

    // Bloom tap geometry.  Radii are in source texels.
    device.queue.writeBuffer(passParams[0].buffer, 0, new Float32Array([CFG.bloomThreshold, 0, 0, 0]));
    device.queue.writeBuffer(passParams[1].buffer, 0, new Float32Array([0, 0, 1.6, 0]));
    device.queue.writeBuffer(passParams[2].buffer, 0, new Float32Array([0, 0, 0, 1.6]));
    device.queue.writeBuffer(passParams[3].buffer, 0, new Float32Array([0, 1, 0, 0]));
    device.queue.writeBuffer(passParams[4].buffer, 0, new Float32Array([0, 0, 1.8, 0]));
    device.queue.writeBuffer(passParams[5].buffer, 0, new Float32Array([0, 0, 0, 1.8]));
  }

  function writeUniforms() {
    const f = uniformData;
    const cam = cameraPosition();
    const sun = sunVector(CFG.sunElev, CFG.sunAzim);
    f[0] = state.width;
    f[1] = state.height;
    f[2] = performance.now() * 0.001;
    f[3] = state.theme;
    f[4] = cam[0];
    f[5] = cam[1];
    f[6] = cam[2];
    f[7] = CFG.fov;
    f[8] = sun[0];
    f[9] = sun[1];
    f[10] = sun[2];
    f[11] = CFG.exposure;
    f[12] = CFG.bloom;
    f[13] = CFG.causticGain;
    f[14] = CFG.dispersion;
    f[15] = CFG.radius;
    f[16] = -CFG.radius;
    f[17] = CAUSTIC_RMAX;
    f[18] = 0.55;
    f[19] = CFG.flags;
    const foot = footPoint(sun, CFG.radius);
    f[20] = foot[0];
    f[21] = foot[1];
    f[22] = foot[2];
    f[23] = 0;
    // The old spectral matrix rows are gone; these vec4s now carry scalars.
    f[24] = CFG.lightContrast; f[25] = CFG.lightSaturation; f[26] = CFG.lightPivot;
    f[27] = CFG.spectralEvenness;
    f[28] = 0; f[29] = 0; f[30] = 0; f[31] = CFG.tableRoughness;
    f[32] = CFG.sunStrength;
    f[33] = state.accN;        // seed: a different jitter every sample
    f[34] = state.alpha;       // temporal blend applied by fs_resolve
    f[35] = 0;
    f[36] = elevationSlot(CFG.sunElev);
    f[37] = 1 / state.cmfSum[0];
    f[38] = 1 / state.cmfSum[1];
    f[39] = 1 / state.cmfSum[2];
    device.queue.writeBuffer(uniform, 0, f);
  }

  // The eye only ever moves down; the aim point stays at the sphere centre, so
  // the shader can rebuild the whole view basis from the eye position.
  function cameraPosition() {
    return [0, state.camY, CFG.camZ];
  }

  function encode() {
    const enc = device.createCommandEncoder();
    const target = ctx.getCurrentTexture().createView();

    let pass = enc.beginRenderPass({
      colorAttachments: [
        { view: view.s1, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } },
      ],
    });
    pass.setPipeline(scenePipeline);
    pass.setBindGroup(0, state.bgs.scene);
    pass.draw(3);
    pass.end();

    // Exponential average of this frame over the previous one.  The two history
    // textures swap roles every frame, so the passes below are bound to `cur`.
    const cur = state.histCurV;
    const prev = state.histPrevV;
    pass = enc.beginRenderPass({
      colorAttachments: [{ view: cur, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(resolvePipeline);
    pass.setBindGroup(0, device.createBindGroup({
      layout: resolveBgl,
      entries: [
        { binding: 0, resource: { buffer: uniform } },
        { binding: 3, resource: linearSampler },
        { binding: 4, resource: view.s1 },
        { binding: 8, resource: prev },
      ],
    }));
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: view.b1aV, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(downPipeline);
    pass.setBindGroup(0, device.createBindGroup({
      layout: downBgl,
      entries: [
        { binding: 3, resource: linearSampler },
        { binding: 4, resource: cur },
        { binding: 5, resource: { buffer: passParams[0].buffer } },
      ],
    }));
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: view.b1bV, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(blurPipeline);
    pass.setBindGroup(0, state.bgs.blur1h);
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: view.b1aV, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(blurPipeline);
    pass.setBindGroup(0, state.bgs.blur1v);
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: view.b2aV, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(downPipeline);
    pass.setBindGroup(0, state.bgs.down2);
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: view.b2bV, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(blurPipeline);
    pass.setBindGroup(0, state.bgs.blur2h);
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: view.b2aV, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(blurPipeline);
    pass.setBindGroup(0, state.bgs.blur2v);
    pass.draw(3);
    pass.end();

    pass = enc.beginRenderPass({
      colorAttachments: [{ view: target, loadOp: 'clear', storeOp: 'store', clearValue: { r: 0, g: 0, b: 0, a: 1 } }],
    });
    pass.setPipeline(compositePipeline);
    pass.setBindGroup(0, device.createBindGroup({
      layout: compositeBgl,
      entries: [
        { binding: 0, resource: { buffer: uniform } },
        { binding: 3, resource: linearSampler },
        { binding: 4, resource: cur },
        { binding: 6, resource: view.b1aV },
        { binding: 7, resource: view.b2aV },
      ],
    }));
    pass.draw(3);
    pass.end();

    state.histCurV = prev;
    state.histPrevV = cur;
    device.queue.submit([enc.finish()]);
  }

  function writeField(field) {
    const half = new Uint16Array(field.length);
    for (let i = 0; i < field.length; i++) half[i] = floatToHalf(field[i]);
    device.queue.writeTexture(
      { texture: lutTex },
      half,
      { bytesPerRow: CAUSTIC_SIZE * 8, rowsPerImage: ELEV_ROWS },
      { width: CAUSTIC_SIZE, height: ELEV_ROWS }
    );
  }

  return { allocate, encode, writeUniforms, writeField };
}

// ---------------------------------------------------------------------------

const f32Bits = new Float32Array(1);
const u32Bits = new Uint32Array(f32Bits.buffer);
// The caustic profile is normalised to 0..1, so a truncating conversion with
// flush-to-zero on the low end and a clamp at the top is all we need.
function floatToHalf(v) {
  f32Bits[0] = v;
  const b = u32Bits[0];
  const sign = (b >>> 16) & 0x8000;
  const exp = ((b >>> 23) & 0xff) - 112;
  const mant = (b >>> 13) & 0x3ff;
  if (exp <= 0) return sign;
  if (exp >= 0x1f) return sign | 0x7bff;
  return sign | (exp << 10) | mant;
}

export async function mount() {
  if (state.failed || state.ready) return;
  const cover = document.querySelector('.cover-wrapper');
  if (!cover) return;

  const canvas = document.createElement('canvas');
  canvas.className = 'cover-webgpu';

  try {
    if (!navigator.gpu) throw new Error('WebGPU unavailable');
    const adapter = await navigator.gpu.requestAdapter({ powerPreference: 'high-performance' });
    if (!adapter) throw new Error('no adapter');
    const device = await adapter.requestDevice();
    state.device = device;
    // A lost device would otherwise throw on the next submit; drop back to the
    // static cover instead.
    device.lost.then((info) => {
      if (info.reason === 'destroyed') return;
      state.failed = true;
      unmount();
      document.querySelector('canvas.cover-webgpu')?.remove();
      document.querySelector('.cover-wrapper')?.classList.remove('has-webgpu');
      console.info('[cover] WebGPU device lost:', info.message);
    });

    const [code] = await Promise.all([loadShader()]);

    const lams = wavelengths();
    const matrix = spectralMatrix(lams);
    const t0 = performance.now();
    const field = buildCausticField({
      R: CFG.radius,
      floorY: -CFG.radius,
      dispersion: CFG.dispersion,
      evenness: CFG.spectralEvenness,
      lams,
      matrix,
    });
    console.info(`[cover] caustic field built in ${(performance.now() - t0).toFixed(0)} ms`);

    const format = navigator.gpu.getPreferredCanvasFormat();
    const renderer = createRenderer(device, canvas, format, code, { matrix });
    state.lut = { matrix };
    state.cmfSum = cmfSums(lams);
    state.renderer = renderer;
    renderer.writeField(field);

    cover.classList.add('has-webgpu');
    // Sit after .cover-bg but before .cover-body: DOM order then decides, and
    // the canvas never needs a z-index that could escape the cover and paint
    // over the article underneath it.
    const body = cover.querySelector('.cover-body');
    if (body) cover.insertBefore(canvas, body);
    else cover.appendChild(canvas);
    state.context = renderer;
    state.theme = themeValue();

    state.camY = CFG.camY;
    state.camYTarget = CFG.camY;
    onScroll();
    sizeTo(cover, renderer, canvas);
    state.ready = true;
    start(renderer, canvas);

    const observer = new ResizeObserver(() => sizeTo(cover, renderer, canvas));
    observer.observe(cover);
    state.observers = [observer];

    const io = new IntersectionObserver(
      (entries) => {
        state.visible = entries.some((e) => e.isIntersecting);
        if (state.visible) invalidate();
      },
      { threshold: 0 }
    );
    io.observe(cover);
    state.observers.push(io);

    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onScheme = () => {
      state.theme = themeValue();
      invalidate();
    };
    mq.addEventListener?.('change', onScheme);
    if (window.volantis?.dark?.push) window.volantis.dark.push(onScheme);

    document.addEventListener('visibilitychange', onScheme);
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden) state.slowFrames = 0;
    });

    window.addEventListener('pointermove', onPointer, { passive: true });
    window.addEventListener('scroll', onScroll, { passive: true });
  } catch (err) {
    state.failed = true;
    canvas.remove();
    cover.classList.remove('has-webgpu');
    console.info('[cover] WebGPU cover disabled:', err?.message || err);
  }
}

// The pointer steers the sun, not the camera: horizontal moves swing its
// azimuth, vertical moves raise and lower it.  Elevation stays inside the baked
// rows so the caustic table is never sampled off its end.
function onPointer(e) {
  const nx = (e.clientX / window.innerWidth) * 2 - 1;
  const ny = (e.clientY / window.innerHeight) * 2 - 1;
  CFG.sunAzimTarget = CFG.sunAzim0 + nx * CFG.azimSwing;
  CFG.sunElevTarget = Math.min(
    ELEV_HI - 4,
    Math.max(ELEV_LO + 4, CFG.sunElev0 - ny * CFG.elevSwing)
  );
  invalidate();
}

// Scrolling lowers the eye towards the table while the aim stays on the sphere,
// so the composition tilts from "looking at a ball" to "looking along the table".
// The descent is mapped over the cover's own height, so it finishes exactly as
// the artwork leaves the top of the viewport rather than running out of travel
// early or arriving late.
function onScroll() {
  if (!state.ready) {
    state.camYTarget = CFG.camY;
    return;
  }
  const cover = document.querySelector('.cover-wrapper');
  const span = Math.max(1, cover ? cover.offsetHeight * 0.85 : window.innerHeight);
  const t = Math.min(1, Math.max(0, window.scrollY / span));
  const e = t * t * (3 - 2 * t);
  state.camYTarget = CFG.camY + (CFG.camYMin - CFG.camY) * e;
  invalidate();
}

function sizeTo(cover, renderer, canvas) {
  const rect = cover.getBoundingClientRect();
  const w = Math.max(1, Math.round(rect.width));
  const h = Math.max(1, Math.round(rect.height));
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  let scale = dpr * state.scale;
  const maxPixels = CFG.pixelBudget;
  if (w * h * scale * scale > maxPixels) scale = Math.sqrt(maxPixels / (w * h));
  scale = Math.max(scale, 0.5);

  const bw = Math.max(1, Math.round(w * scale));
  const bh = Math.max(1, Math.round(h * scale));
  if (canvas.width !== bw || canvas.height !== bh) {
    canvas.width = bw;
    canvas.height = bh;
    canvas.style.width = '100%';
    canvas.style.height = '100%';
  }
  renderer.allocate(bw, bh);
  invalidate();
}

// Rendering is lazy: a frame is drawn only when something actually moved, and
// the loop stops once the camera settles.  A cover repainting at 60 Hz forever
// is a battery tax for no visible gain.
// Anything that changes the picture has to throw the accumulated samples away.
function invalidate() {
  state.accN = 0;
  requestFrame();
}

function requestFrame() {
  if (!state.ready || !state.visible || document.hidden || state.raf) return;
  state.raf = requestAnimationFrame(tick);
}

function tick(now) {
  state.raf = 0;
  if (!state.ready || !state.visible || document.hidden) return;

  // Exponential damping expressed per second rather than per frame, so the
  // glide feels the same at 60 Hz and at 144 Hz.  The cap only guards against a
  // huge step after the tab was hidden; clamping it too tightly (100 ms) makes
  // the damping frame-rate dependent again on a slow GPU.
  const dt = Math.min(now - state.lastTick, 250) / 1000;
  state.lastTick = now;
  const kc = 1 - Math.exp(-dt / CFG.camTau);
  const kl = 1 - Math.exp(-dt / CFG.sunTau);

  const dCam = state.camYTarget - state.camY;
  const dElev = CFG.sunElevTarget - CFG.sunElev;
  const dAzim = CFG.sunAzimTarget - CFG.sunAzim;
  state.camY += dCam * kc;
  CFG.sunElev += dElev * kl;
  CFG.sunAzim += dAzim * kl;
  // How fast the view is still changing, 0 at rest and 1 while it is moving
  // appreciably.  A hard threshold kept the blend pinned at alphaMotion for the
  // whole exponential tail of the damping, which is exactly when the remaining
  // noise is most visible; blending the weight by speed lets the picture commit
  // as the view slows instead of waiting for the tail to cross a constant.
  const speed = Math.min(1, Math.max(
    Math.abs(dCam) / 0.02,
    Math.abs(dElev) / 0.25,
    Math.abs(dAzim) / 0.25
  ));
  const moving = speed > 1e-3;

  state.frameEma = state.frameEma * 0.9 + Math.min(now - state.lastTick, 100) * 0.1;

  state.renderer.writeUniforms();
  state.renderer.encode();

  // Trade resolution for smoothness on weak GPUs, once.
  if (now - state.lastAdjust > 1500 && state.frameEma > 30 && state.scale > 0.55) {
    state.scale *= 0.8;
    state.lastAdjust = now;
    const cover = document.querySelector('.cover-wrapper');
    if (cover) sizeTo(cover, state.renderer, state.canvas);
  }

  // The history is never thrown away: while the view moves it blends at a fixed
  // rate, which leaves a short trail, and once it settles it converges in the
  // usual way.  Denoising therefore never switches off.
  const converged = 1 / (state.accN + 1);
  state.alpha = converged + (CFG.alphaMotion - converged) * speed;
  state.accN += 1;
  if (moving || state.accN < CFG.accMax) state.raf = requestAnimationFrame(tick);
}

function start(renderer, canvas) {
  state.renderer = renderer;
  state.canvas = canvas;
  CFG.sunElevTarget = CFG.sunElev;
  CFG.sunAzimTarget = CFG.sunAzim;
  state.lastTick = performance.now();
  requestFrame();
}

function unmount() {
  if (state.raf) cancelAnimationFrame(state.raf);
  state.raf = 0;
  for (const o of state.observers || []) o.disconnect();
  state.observers = [];
  state.ready = false;
  state.context = null;
}

let booting = false;
function boot() {
  if (booting) return;
  const cover = document.querySelector('.cover-wrapper');
  if (!cover) return;
  // Pjax swaps the cover node wholesale, so a surviving renderer may no longer
  // own a canvas on the page.  Rebuild when that happens.
  const attached = cover.querySelector('canvas.cover-webgpu');
  if (attached && state.ready) return;
  if (state.ready) unmount();
  booting = true;
  mount().finally(() => {
    booting = false;
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', boot, { once: true });
} else {
  boot();
}

document.addEventListener('pjax:complete', boot);
document.addEventListener('pjax:end', boot);

window.__coverWebGPU = {
  state,
  setScale(k) {
    state.scale = k;
    state.lastAdjust = performance.now() + 1e9;
    const cover = document.querySelector('.cover-wrapper');
    if (cover && state.context) sizeTo(cover, state.context, document.querySelector('canvas.cover-webgpu'));
    invalidate();
  },
  setTheme(v) {
    state.theme = v;
    invalidate();
  },
  setCaustic(v) {
    CFG.causticGain = v;
    invalidate();
  },
  setExposure(v) {
    CFG.exposure = v;
  },
  setBloom(v) {
    CFG.bloom = v;
    invalidate();
  },
  setDispersion(v) {
    CFG.dispersion = v;
    invalidate();
  },
  setEvenness(v) {
    CFG.spectralEvenness = v;
    invalidate();
  },
  setRoughness(v) {
    CFG.tableRoughness = v;
    invalidate();
  },
  setSunStrength(v) {
    CFG.sunStrength = v;
    invalidate();
  },
  // Set instantly, for scripted checks; real input goes through the targets.
  setSun(elev, azim) {
    CFG.sunElev = CFG.sunElevTarget = elev;
    CFG.sunAzim = CFG.sunAzimTarget = azim;
    invalidate();
  },
  setLightGrade(contrast, saturation, pivot) {
    if (contrast !== undefined) CFG.lightContrast = contrast;
    if (saturation !== undefined) CFG.lightSaturation = saturation;
    if (pivot !== undefined) CFG.lightPivot = pivot;
    invalidate();
  },
  setFlags(v) {
    CFG.flags = v;
    invalidate();
  },
  remount: () => {
    unmount();
    state.failed = false;
    state.width = 0;
    state.height = 0;
    boot();
  },
};
