// Render a post's `subtitle` front-matter under its title, on the article page
// and on the list previews.
//
// Volantis has no subtitle slot anywhere: _partial/meta.ejs emits the <h1> and
// jumps straight to the meta row, and _partial/post.ejs emits an
// <h2 class="article-title"> per card, so a post's `subtitle` is only ever read
// by the cover and the blogger widget.  Patching the theme would be lost on the
// next `git -C themes/volantis pull`, so the line is spliced in after render —
// same place scripts/prepend-root.js and scripts/share-links.js do their work.
//
// The article pages carry the page's own `subtitle` in the render locals; the
// preview cards are many-to-one, so each one is matched back to its post by the
// permalink in its title anchor.
function esc(str) {
  return String(str).replace(/[&<>"]/g, ch => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
  })[ch]);
}

function addArticleSubtitle(html, data) {
  const subtitle = data && data.page && data.page.subtitle;
  if (!subtitle) return html;

  return html.replace(
    /(<h1 class="(?:title allow-select|hidden)"[\s\S]*?<\/h1>)/,
    `$1<p class="post-subtitle">${esc(subtitle)}</p>`
  );
}

function addCardSubtitles(html) {
  if (!html.includes('class="article-title"')) return html;

  const urlFor = hexo.extend.helper.get('url_for').bind(hexo);
  const byUrl = new Map();
  hexo.locals.get('posts').each(post => {
    if (post.subtitle) {
      byUrl.set(urlFor(post.path), post.subtitle);
      byUrl.set(encodeURI(urlFor(post.path)), post.subtitle);
    }
  });
  if (!byUrl.size) return html;

  return html.replace(
    /<h2 class="article-title" itemprop="name headline">\s*<a href="([^"]+)"[^>]*>[\s\S]*?<\/a>\s*<\/h2>/g,
    (block, href) => {
      const subtitle = byUrl.get(href) || byUrl.get(decodeURI(href));
      return subtitle
        ? `${block}<p class="post-subtitle post-subtitle-card">${esc(subtitle)}</p>`
        : block;
    }
  );
}

hexo.extend.filter.register('after_render:html', function (html, data) {
  return addCardSubtitles(addArticleSubtitle(html, data));
});
