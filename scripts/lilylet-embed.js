// Embed a Lilylet score by URL or by a path under `source/`.
//
//   {% lilylet "lilylet/clair-de-lune.lyl" %}
//   {% lilylet "/lilylet/clair-de-lune.lyl" width="80%" align="center" %}
//   {% lilylet "https://example.com/score.lyl" controls="false" %}
//
// Options
//   controls   show the player controls (default: true)
//   width      CSS width of the figure (default: 100%)
//   align      left | center | right (default: center)
//   class      extra class names for the figure
//   caption    optional caption text
//
// Build-time rendering reuses `markdown/lilylet.cjs`: the tag emits the same
// <div class="lilylet-container" data-lilylet … data-mei="…"> contract that
// the fenced ```lyl.play path emits, so the shared browser runtime picks it up.
'use strict';

const fsp = require('fs').promises;
const path = require('path');
const markdownit = require('markdown-it');
const lilylet = require('../markdown/lilylet.cjs');

const cache = new Map();

const escapeHtml = value => String(value)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;').replace(/'/g, '&#039;');

const stripQuotes = value => {
  if (value.length >= 2 && value.startsWith('"') && value.endsWith('"')) return value.slice(1, -1);
  return value;
};

function parseArgs(args) {
  const options = {};
  let src = null;
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const eq = arg.indexOf('=');
    if (eq === -1) {
      if (!src) src = stripQuotes(arg);
      continue;
    }
    const key = arg.slice(0, eq);
    let value = arg.slice(eq + 1);
    if (value.startsWith('"')) {
      value = value.slice(1);
      while (!value.endsWith('"') && i + 1 < args.length) value += ' ' + args[++i];
      if (value.endsWith('"')) value = value.slice(0, -1);
    }
    options[key] = value;
  }
  return {src, options};
}

function resolveSource(hexo, src) {
  if (/^https?:\/\//i.test(src)) return null;
  let rel = src.replace(/^\/+/, '');
  if (rel.startsWith('source/')) rel = rel.slice('source/'.length);
  const root = path.resolve(hexo.source_dir);
  const abs = path.resolve(root, rel);
  if (abs !== root && !abs.startsWith(root + path.sep)) {
    throw new Error(`[lilylet] source path escapes the source directory: ${src}`);
  }
  return abs;
}

async function loadSource(hexo, src) {
  if (/^https?:\/\//i.test(src)) {
    const response = await fetch(src, {signal: AbortSignal.timeout(15000)});
    if (!response.ok) throw new Error(`[lilylet] cannot fetch ${src}: HTTP ${response.status}`);
    return await response.text();
  }
  const abs = resolveSource(hexo, src);
  try {
    return await fsp.readFile(abs, 'utf8');
  } catch (err) {
    throw new Error(`[lilylet] cannot read score "${src}" (${abs}): ${err.message}`);
  }
}

async function cacheKeyFor(hexo, src, playable) {
  if (/^https?:\/\//i.test(src)) return `${src}\u0000${playable}`;
  const abs = resolveSource(hexo, src);
  try {
    const stat = await fsp.stat(abs);
    return `${abs}\u0000${stat.mtimeMs}\u0000${playable}`;
  } catch {
    return `${abs}\u0000${playable}`;
  }
}

hexo.extend.tag.register('lilylet', async function (args) {
  const {src, options} = parseArgs(args);
  if (!src) throw new Error('[lilylet] missing score path or URL');

  const playable = !/^(false|0|no|off)$/i.test(options.controls ?? 'true');
  const cacheKey = await cacheKeyFor(hexo, src, playable);

  let container = cache.get(cacheKey);
  if (!container) {
    const source = await loadSource(hexo, src);
    const md = markdownit().use(lilylet);
    container = await md.lilylet.prerenderCode(source, playable);
    cache.set(cacheKey, container);
  }

  const width = options.width || '100%';
  const align = (options.align || 'center').toLowerCase();
  const margins = align === 'left'
    ? 'margin-left:0;margin-right:auto'
    : align === 'right'
      ? 'margin-left:auto;margin-right:0'
      : 'margin-left:auto;margin-right:auto';
  const extraClass = options.class ? ' ' + escapeHtml(options.class) : '';
  const caption = options.caption ? `<figcaption>${escapeHtml(options.caption)}</figcaption>` : '';

  return `<figure class="lilylet-embed${extraClass}" style="width:${escapeHtml(width)};${margins};">` +
    container + caption + '</figure>';
}, {async: true});
