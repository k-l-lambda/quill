// Render $...$ (inline) and $$...$$ (display) TeX with KaTeX at build time.
// Registered through `markdown.plugins` in _config.yml; hexo-renderer-markdown-it
// loads it before the emphasis/escape rules run, so TeX source stays verbatim.
const texmath = require('markdown-it-texmath');
const katex = require('katex');

module.exports = function katexPlugin(md) {
  md.use(texmath, {
    engine: katex,
    delimiters: 'dollars',
    katexOptions: {
      strict: false,        // allow CJK inside \text{...}
      throwOnError: false,  // render the TeX source in red instead of failing the build
      trust: false,
    },
  });
};
