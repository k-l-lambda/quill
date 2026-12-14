// Point the giscus widget at the self-hosted instance (k-l-lambda/giscus-quill on
// Vercel) instead of the public https://giscus.app.
//
// themes/volantis/layout/_plugins/comments/giscus/script.ejs hard-codes the public
// host in two places, and themes/volantis/_config.yml lists it in the CSP
// frame-src. The theme is a pristine checkout, so the three strings are rewritten
// after render, the same way scripts/share-links.js patches the share links.
// Each pattern is anchored to its own context so that a post which merely
// mentions giscus.app in prose is left alone.
//
// The host is `giscus_host` in _config.volantis.yml. It is deliberately not under
// `comments.giscus`: script.ejs turns every key there into a data- attribute.
const PUBLIC = 'https://giscus.app';

hexo.extend.filter.register('after_render:html', function (html) {
  const host = (hexo.theme.config.giscus_host || '').replace(/\/+$/, '');
  if (!host || host === PUBLIC || !html.includes(PUBLIC)) return html;

  return html
    // the client script
    .replace(`'${PUBLIC}/client.js'`, `'${host}/client.js'`)
    // the target origin of the dark-mode postMessage
    .replace(/(postMessage\(\{\s*giscus:\s*message\s*\},\s*)'https:\/\/giscus\.app'\)/, `$1'${host}')`)
    // the CSP frame-src allow-list
    .replace(/(<meta http-equiv="Content-Security-Policy" content="[^"]*frame-src [^;"]*)https:\/\/giscus\.app/, `$1${host}`);
});
