// Render a post's `subtitle` front-matter under its <h1>.
//
// Volantis has no subtitle slot on the article page: _partial/meta.ejs emits
// the title and jumps straight to the meta row, and a post's `subtitle` is
// only ever read by the cover and the blogger widget.  Patching the theme
// would be lost on the next `git -C themes/volantis pull`, so the line is
// spliced in after render instead — same place scripts/prepend-root.js and
// scripts/share-links.js do their work.
//
// Matching the h1 (rather than the surrounding block) keeps this to post
// pages: the preview cards in the list use an h2.
function esc(str) {
  return String(str).replace(/[&<>"]/g, ch => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
  })[ch]);
}

hexo.extend.filter.register('after_render:html', function (html, data) {
  const subtitle = data && data.page && data.page.subtitle;
  if (!subtitle) return html;

  return html.replace(
    /(<h1 class="(?:title allow-select|hidden)"[\s\S]*?<\/h1>)/,
    `$1<p class="post-subtitle">${esc(subtitle)}</p>`
  );
});
