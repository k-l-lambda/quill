// Show each post's original publish date on Volantis preview cards.
//
// themes/volantis/layout/_partial/post.ejs hard-codes the card's <time> to
// post.updated ("update time"). Hexo fills post.updated from the file's mtime
// (updated_option: 'mtime'), and a fresh checkout such as GitHub Actions gives
// every file the build time, so every card on the home page ends up showing
// today. The theme is a pristine checkout, so rewrite the card's <time> after
// render to print the post's front-matter date instead.
const moment = require('moment-timezone');
const urlFor = hexo.extend.helper.get('url_for').bind(hexo);
const fullUrlFor = hexo.extend.helper.get('full_url_for')
  ? hexo.extend.helper.get('full_url_for').bind(hexo)
  : null;

function esc(str) {
  return String(str).replace(/[&<>"]/g, ch => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
  })[ch]);
}

hexo.extend.filter.register('after_render:html', function (html) {
  if (!html.includes('class="update-time"')) return html;

  const byHref = new Map();
  hexo.locals.get('posts').each(post => {
    const href = urlFor(post.path);
    const m = moment(post.date).tz(hexo.config.timezone || 'UTC').locale('zh-cn');
    const entry = {
      iso: m.format('YYYY-MM-DDTHH:mm:ssZ'),
      label: m.format(hexo.config.date_format),
      title: m.format('ll'),
    };
    for (const key of [href, encodeURI(href), post.permalink, 'https://k-l-lambda.github.io' + href]) {
      if (key) byHref.set(key, entry);
    }
    if (fullUrlFor) {
      const full = fullUrlFor(post.path);
      byHref.set(full, entry);
      byHref.set(encodeURI(full), entry);
    }
  });
  if (!byHref.size) return html;

  return html.replace(/<time class="update-time"[\s\S]*?<\/time>/g, (block, offset) => {
    const head = html.slice(0, offset);
    const start = head.lastIndexOf('<link itemprop="mainEntityOfPage"');
    if (start < 0) return block;
    const m = head.slice(start).match(/href="([^"]+)"/);
    if (!m) return block;
    const target = m[1];
    const entry = byHref.get(target) || byHref.get(decodeURI(target));
    if (!entry) return block;
    return `<time class="update-time" itemprop="datePublished" datetime="${esc(entry.iso)}" ` +
      `title="${esc(entry.title)}">${esc(entry.label)}</time>`;
  });
});
