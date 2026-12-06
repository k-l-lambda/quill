// Rewrite root-absolute asset URLs that are written verbatim in post content
// (markdown images, <figure> iframes) and in `import.head_end`, so the site
// works when deployed under a sub-path such as a GitHub project page.
//
// Hexo's own helpers already prefix `config.root`; this only touches values
// that start exactly with "/<known dir>/", so pages built with root "/" are
// left untouched.
// NOTE: `klstudio` is deliberately absent. klstudio is its own GitHub Pages
// project at https://k-l-lambda.github.io/klstudio/ (built with
// VITE_BASE_PATH=/klstudio/), not a subdirectory of this site. Prefixing it
// with config.root produced /quill/klstudio/..., which 404s — the local
// `link-klstudio` symlink into public/ is what hid this in preview.
const DIRS = 'images|katex|css|js';

hexo.extend.filter.register('after_render:html', function (html) {
  const root = hexo.config.root || '/';
  if (root === '/') return html;

  const prefix = root.replace(/\/+$/, '');
  const pattern = new RegExp(
    `((?:src|href|data-bg|data-srcset|srcset)=["'])/(${DIRS})/`,
    'g'
  );
  return html.replace(pattern, (_match, attr, dir) => `${attr}${prefix}/${dir}/`);
});
