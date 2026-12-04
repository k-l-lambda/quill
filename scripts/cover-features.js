// Replace the cover (hero) feature tiles with a single link to the main site.
// As with the navbar, an array override in _config.volantis.yml cannot do this:
// Hexo merges arrays element-wise, so the theme's six default tiles would
// survive. Replace the list outright before anything renders.
hexo.extend.filter.register('before_generate', function () {
  hexo.theme.config.cover.features = [
    { name: 'K.L.', img: '/images/logos/11451724.png', url: 'https://k-l-lambda.github.io/' }
  ];
});
