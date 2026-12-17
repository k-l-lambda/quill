// Let Volantis' Fancybox lightbox open every image in a post.
// The theme only binds `#post-body img[fancybox]` (see themes/volantis/source/js/app.js),
// so markdown images need the attribute before the page reaches the browser.
hexo.extend.filter.register('after_post_render', function (data) {
  data.content = data.content.replace(/<img\b(?![^>]*\bfancybox\b)/g, '<img fancybox');
  return data;
});
