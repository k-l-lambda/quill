// Text-selection annotations, stored as issues in this repository.
//
// The page script (source/js/annotations.js) talks to /api/annotations on the
// self-hosted giscus (`giscus_host`, see scripts/giscus-host.js), which lists the
// open annotation issues for a post and opens new ones with the reader's giscus
// session. Login is shared with the giscus comment box: both use the same
// `giscus-session` in localStorage.
//
// The script is injected on every page because Volantis navigates with pjax; it
// only acts on post pages (`article.article-type-post #post-body`).
//
// Injector callbacks run before _config.volantis.yml is merged into
// hexo.theme.config, so the host is filled in after render from a placeholder.
const PLACEHOLDER = '__QUILL_ANNOTATIONS_CONFIG__';

hexo.extend.injector.register('head_end', () => {
  const root = hexo.config.root || '/';
  return `<link rel="stylesheet" href="${root}css/annotations.css">`;
});

hexo.extend.injector.register('body_end', () => {
  const root = hexo.config.root || '/';
  return `<script>window.QUILL_ANNOTATIONS=${PLACEHOLDER};</script>` +
    `<script src="${root}js/annotations.js" defer></script>`;
});

hexo.extend.filter.register('after_render:html', function (html) {
  if (!html.includes(PLACEHOLDER)) return html;
  // `annotations_host` overrides the API host only, for pointing the page at a
  // preview deployment while the API is under development; login keeps using
  // `giscus_host`. Normally unset, so both use the same host.
  const tc = hexo.theme.config;
  const login = (tc.giscus_host || '').replace(/\/+$/, '');
  const host = (tc.annotations_host || login).replace(/\/+$/, '');
  const cfg = host ? JSON.stringify({ host, login: login || host, base: root }) : 'null';
  return html.split(PLACEHOLDER).join(cfg);
});
