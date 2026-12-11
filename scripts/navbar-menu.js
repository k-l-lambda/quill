// Replace the navbar menu with the links this site actually has.
// A `navbar.menu` override in _config.volantis.yml cannot do this: Hexo merges
// arrays element-wise (index 0 merges with the theme's first item, the rest
// survive), so the list has to be replaced outright after the theme config
// has been merged but before anything renders.
//
// The `qi` icons are hand-drawn SVGs (source/images/icons) rather than Font
// Awesome glyphs; the template only emits `<i class="...">`, so each one is a
// class backed by a CSS mask in custom.css.
hexo.extend.filter.register('before_generate', function () {
  hexo.theme.config.navbar.menu = [
    { name: 'K.L.', icon: 'fa-solid fa-house', url: 'https://k-l-lambda.github.io/' },
    { name: '数学', icon: 'qi qi-math', url: '/categories/数学/' },
    { name: '音乐', icon: 'qi qi-music', url: '/categories/音乐/' },
    { name: '分类', icon: 'fa-solid fa-folder-open', url: '/categories/' }
  ];
});
