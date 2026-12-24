// Lilylet fences (```lyl / ```lilylet, add .play for a playable score).
//
// Build-time half only: `markdown/lilylet.cjs` renders each fence into
//   <div class="lilylet-container" data-lilylet [data-playable] data-source=… data-mei=…>
// Inline non-playable fences are additionally prerendered to SVG at build time
// (Verovio toolkit), so no browser JS is needed to display them. Playable
// fences and external {% lilylet %} embeds keep their client-rendered MEI path.
// The browser half is NOT vendored here. It lives on the main site (klblog,
// served at the domain root) and is shared by both sites via the head tags in
// _config.yml: /lilylet.css and /midi-player/lilylet.js (same origin, so no
// CORS involvement; the 40 MB SoundFont, the FluidSynth wasm and the
// AudioWorklet modules are all resolved relative to that script).
//
// Coupling: the runtime finds work through [data-lilylet][data-mei] and keys
// the play bar off data-playable, with class names from lilylet.css. Keep
// `markdown/lilylet.cjs` in step with the deployed runtime — upgrading the
// player on the main site can silently change how this site's scores render.
// The guard at the end of this file turns that silence into a build failure.
//
// Hexo normally consumes all fences before Markdown-it can run its plugins.
// Preserve only Lilylet fences through that stage; other code keeps highlighting.
const tokenizer = require('markdown-it')();
const saved = Symbol('lilylet-fences');
hexo.extend.filter.register('before_post_render', data => {
  if (!/lyl|lilylet/.test(data.content)) return;
  const lines = data.content.split('\n');
  const fences = tokenizer.parse(data.content, {}).filter(token => token.type === 'fence' && /^(?:lyl|lilylet)(?:\.play)?$/.test(token.info.trim()));
  data[saved] = [];
  for (const token of fences.reverse()) {
    const [start, end] = token.map;
    const source = lines.slice(start, end).join('\n');
    const marker = `<!--lilylet-fence-${data[saved].length}-->`;
    data[saved].push({marker, source});
    lines.splice(start, end - start, marker);
  }
  data.content = lines.join('\n');
}, 5);
hexo.extend.filter.register('before_post_render', data => {
  for (const {marker, source} of data[saved] || []) data.content = data.content.replace(marker, () => source);
  delete data[saved];
}, 15);

// Use the plugin's public async prerender API after Markdown-it has emitted its
// placeholders. This preserves build-time MEI without a custom plugin adapter.
//
// Hexo's built-in excerpt filter runs at priority 10, so by the time this filter
// (priority 15) runs, `data.excerpt`/`data.more` are already snapshots of the
// content with placeholders still in it. The index/archive pages render those
// snapshots, so prerender every field — not just `content` — or the homepage
// shows raw source while the post page plays.
const lilylet = require('../markdown/lilylet.cjs');
const PENDING_BLOCK = /<div\b(?=[^>]*\bdata-lilylet-pending\b)[^>]*>[\s\S]*?<\/div>/g;

// Build-time Verovio is expensive to initialise and the toolkit is stateful, so
// share one instance and serialise renders across posts/fields.
let staticMdPromise;
const getStaticMd = () => staticMdPromise ||= (async () => {
  const verovioToolkit = await lilylet.initVerovio();
  return require('markdown-it')().use(lilylet, {verovioToolkit});
})().catch(error => { staticMdPromise = undefined; throw error; });
let staticRenderQueue = Promise.resolve();
function renderStatic(code) {
  const job = staticRenderQueue.then(async () => {
    const mdStatic = await getStaticMd();
    return mdStatic.lilylet.prerenderCode(code, false);
  });
  staticRenderQueue = job.then(() => {}, () => {});
  return job;
}

// A prerendered non-playable block needs no browser runtime. Drop data-mei so
// the shared player's [data-lilylet][data-mei] selector leaves it alone, and
// mark it so CSS can style the static SVG (and tests can recognise it).
function markStatic(html) {
  if (!/^<div\b[^>]*\bdata-lilylet(?=[\s>])/.test(html)) return html;
  return html.replace(/^<div\b[^>]*>/, opening => opening
    .replace(/\sdata-mei="[^"]*"/, '')
    .replace(/\sdata-lilylet(?=[\s>])/, ' data-lilylet data-lilylet-static'));
}

hexo.extend.filter.register('after_post_render', async data => {
  const fields = ['content', 'excerpt', 'more'].filter(field => typeof data[field] === 'string' && data[field].includes('data-lilylet-pending'));
  if (!fields.length) return data;
  const md = require('markdown-it')().use(lilylet);
  const cache = new Map();
  for (const field of fields) {
    const blocks = data[field].match(PENDING_BLOCK) || [];
    for (const block of blocks) {
      const opening = block.slice(0, block.indexOf('>') + 1);
      const source = opening.match(/\bdata-source="([^"]*)"/);
      if (!source) continue;
      const code = source[1].replace(/&(?:#x[0-9a-f]+|#\d+|[a-z][a-z0-9]+);/gi, entity => md.utils.unescapeAll(entity));
      const playable = /\sdata-playable(?:\s|>)/.test(opening);
      let rendered = cache.get(block);
      if (!rendered) {
        rendered = playable
          ? await md.lilylet.prerenderCode(code, true)
          : markStatic(await renderStatic(code));
        cache.set(block, rendered);
      }
      data[field] = data[field].replace(block, () => rendered);
    }
  }
  return data;
}, 15);

// --- shared-runtime contract guard -----------------------------------------
// The browser half of the player is deployed by the main site, so this build
// cannot see it at compile time. If that player is upgraded and stops reading
// the hooks `markdown/lilylet.cjs` emits, the failure is silent: the page
// renders an empty <div> and nothing else goes wrong. Verify the contract once
// per generate instead, and fail the build when it breaks.
//
//   LILYLET_RUNTIME_CHECK=off   skip the check entirely (fully offline builds)
//
// A network error (offline, DNS, proxy) only warns — the build stays usable.
// An HTTP error or a missing contract token is a real breakage and fails.
const RUNTIME_JS_URL = 'https://k-l-lambda.github.io/midi-player/lilylet.js';
const RUNTIME_CSS_URL = 'https://k-l-lambda.github.io/lilylet.css';
// Emitted by markdown/lilylet.cjs, consumed by the shared runtime.
const CONTRACT_JS = ['data-lilylet', 'data-mei', 'data-playable'];
// Produced by the runtime, styled by lilylet.css (cosmetic, so warn only).
const CONTRACT_CSS = ['lilylet-controls', 'lilylet-note-active'];

const fetchText = async url => {
  const response = await fetch(url, {signal: AbortSignal.timeout(10000)});
  if (!response.ok) throw new Error(`HTTP ${response.status} ${response.statusText}`);
  return response.text();
};

let contractChecked = false;
hexo.extend.filter.register('before_generate', async () => {
  if (contractChecked || process.env.LILYLET_RUNTIME_CHECK === 'off') return;
  contractChecked = true;

  let runtime;
  try {
    runtime = await fetchText(RUNTIME_JS_URL);
  } catch (error) {
    if (error instanceof TypeError) { // fetch itself failed: offline or blocked
      console.warn(`[lilylet] runtime contract check skipped, ${RUNTIME_JS_URL} unreachable: ${error.message}`);
      return;
    }
    throw new Error(`[lilylet] shared runtime ${RUNTIME_JS_URL} is not being served (${error.message}). ` +
      'Every ```lyl.play block on this site would render an empty container.');
  }
  const missing = CONTRACT_JS.filter(token => !runtime.includes(token));
  if (!runtime.includes('[data-lilylet]')) missing.push('selector [data-lilylet]');
  if (missing.length) {
    throw new Error(`[lilylet] the shared runtime at ${RUNTIME_JS_URL} no longer honours ` +
      `${missing.join(', ')}. markdown/lilylet.cjs emits that contract; re-vendor the runtime ` +
      'or update the renderer before deploying.');
  }

  try {
    const css = await fetchText(RUNTIME_CSS_URL);
    const unstyled = CONTRACT_CSS.filter(token => !css.includes(token));
    if (unstyled.length) console.warn(`[lilylet] ${RUNTIME_CSS_URL} no longer styles ${unstyled.join(', ')}; the play bar may look unstyled.`);
  } catch (error) {
    console.warn(`[lilylet] could not verify ${RUNTIME_CSS_URL}: ${error.message}`);
  }
  console.info(`[lilylet] shared runtime contract OK (${RUNTIME_JS_URL})`);
}, 1);
