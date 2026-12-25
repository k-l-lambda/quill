// Replace the cover (hero) feature tiles with the links this site actually has.
// As with the navbar, an array override in _config.volantis.yml cannot do this:
// Hexo merges arrays element-wise, so the theme's six default tiles would
// survive. Replace the list outright before anything renders.
//
// Under `cover.layout_scheme: dock` each tile is laid out as a column (icon on
// top, label underneath), so an `icon` entry renders exactly like the `img`
// entry: the template emits `<i class="<icon> fa-fw">` followed by `<p>`.
// The `qi` classes are masks over the hand-drawn SVGs in source/images/icons;
// see the `.qi` rules in source/css/custom.css.
hexo.extend.filter.register('before_generate', function () {
  hexo.theme.config.cover.features = [
    { name: 'K.L.', img: '/images/logos/11451724.png', url: 'https://k-l-lambda.github.io/' },
    { name: '数学', icon: 'qi qi-math', url: '/categories/数学/' },
    { name: '音乐', icon: 'qi qi-music', url: '/categories/音乐/' },
    { name: '随想', icon: 'qi qi-thoughts', url: '/categories/随想/' }
  ];
});
