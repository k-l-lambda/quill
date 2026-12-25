// The theme builds <title> as "<page title> - <site title>", and on the first
// home page the page title is the site title itself, so it renders as
// "Quill - Quill".  The theme lives outside this repo (npm run theme:install),
// so wrap its generate_title helper instead of editing it.
//
// Theme and site scripts load concurrently (hexo's loadScripts maps over both
// directories at once), so the wrapper cannot be installed at module load
// time: the theme may register its helper afterwards and overwrite ours.
// Install it in before_generate, when every script has run.
hexo.extend.filter.register('before_generate', function () {
  const themeGenerateTitle = hexo.extend.helper.get('generate_title');

  hexo.extend.helper.register('generate_title', function (config, theme, page) {
    const html = themeGenerateTitle.call(this, config, theme, page);
    if (this.is_home() && page.prev === 0) {
      return `<title>${this.escape_html(this.strip_html(config.title))}</title>`;
    }
    return html;
  });
});
