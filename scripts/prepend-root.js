// Rewrite root-absolute asset URLs that are written verbatim in post content
// (markdown images, <figure> iframes) and in `import.head_end`, so the site
// works when deployed under a sub-path such as a GitHub project page.
//
// Hexo's own helpers already prefix `config.root`; this only touches values
// that start exactly with "/<known dir>/", so pages built with root "/" are
// left untouched.
const DIRS = 'images|katex|css|klstudio';

hexo.extend.filter.register('after_render:html', function (html) {
  const root = hexo.config.root || '/';
  if (root === '/') return html;

  const prefix = root.replace(/\/+$/, '');
  return html.replace(
    /((?:src|href|data-srcset|srcset)=["'])\/(images|katex|css|klstudio)\//g,
    (_match, attr, dir) => `${attr}${prefix}/${dir}/`
  );
});
