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
      output: 'html',       // only HTML, no MathML (avoids triple text in TOC extraction)
    },
  });

  // Override inline math template: remove <eq> wrapper to prevent TOC text duplication
  // (DomUtils.textContent recursively extracts text from all nested spans in KaTeX output;
  // the <eq> wrapper causes this extraction to run multiple times)
  const mathInlineRule = md.renderer.rules.math_inline;
  if (mathInlineRule) {
    md.renderer.rules.math_inline = (tokens, idx) => {
      const rendered = mathInlineRule(tokens, idx);
      // Strip <eq>...</eq> wrapper: texmath emits '<eq>$1</eq>' where $1 is KaTeX HTML
      return rendered.replace(/^<eq>(.*)<\/eq>$/, '$1');
    };
  }
};
