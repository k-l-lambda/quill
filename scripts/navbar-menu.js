// Replace the navbar menu with the links this site actually has.
// A `navbar.menu` override in _config.volantis.yml cannot do this: Hexo merges
// arrays element-wise (index 0 merges with the theme's first item, the rest
// survive), so the list has to be replaced outright after the theme config
// has been merged but before anything renders.
//
// The category links (数学 / 音乐) are not here: they live in the cover dock
// instead, see scripts/cover-features.js.
hexo.extend.filter.register('before_generate', function () {
  hexo.theme.config.navbar.menu = [
    { name: 'K.L.', icon: 'fa-solid fa-house', url: 'https://k-l-lambda.github.io/' },
    { name: '分类', icon: 'fa-solid fa-folder-open', url: '/categories/' }
  ];
});
