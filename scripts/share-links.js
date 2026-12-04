// Fill in the share targets Volantis does not build a link for.
//
// themes/volantis/layout/_plugins/share/layout.ejs only emits an href for
// qq / qzone / weibo / telegram; any other id in `article.body.meta_library.share`
// renders as an anchor with the class `-mob-share-<id>` and no target at all.
// The theme is a pristine checkout, so the links are patched after render here,
// in the same place scripts/prepend-root.js does its rewriting.
//
// The post URL and title are taken from the qzone / qq / weibo anchor the theme
// already built on the same page (its permalink is cleaner than og:url, which
// carries index.html), falling back to the og: tags.
const PLATFORMS = {
  // twitter.com/intent/tweet still redirects, but post to x.com directly.
  x: (url, title) =>
    `https://x.com/intent/post?url=${encodeURIComponent(url)}` +
    `&text=${encodeURIComponent(title)}`,
  facebook: url =>
    `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`,
  douban: (url, title) =>
    `https://www.douban.com/share/service?href=${encodeURIComponent(url)}` +
    `&name=${encodeURIComponent(title)}&text=${encodeURIComponent(title)}`,
};

hexo.extend.filter.register('after_render:html', function (html) {
  if (!html.includes('-mob-share-')) return html;

  const built = html.match(
    /(?:cgi_qzshare_onekey|widget\/shareqq\/index\.html|share\.php)\?url=([^&"]+)&title=([^&"]+)/
  );
  const url = built
    ? built[1]
    : (html.match(/<meta property="og:url" content="([^"]+)"/) || [])[1];
  const title = built
    ? built[2]
    : (html.match(/<meta property="og:title" content="([^"]+)"/) || [])[1];
  if (!url || !title) return html;

  return html.replace(
    /<a class="-mob-share-(x|facebook|douban)"([^>]*)>/g,
    (tag, id, rest) => {
      if (/\shref=/.test(rest)) return tag;
      const href = PLATFORMS[id](url, title);
      return `<a class="-mob-share-${id}"${rest} target="_blank" href="${href}">`;
    }
  );
});
