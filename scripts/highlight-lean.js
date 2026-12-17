// Register Lean 4 as a highlight.js language for ```lean code blocks.
// hexo-util's highlighter loads the top-level highlight.js on first use and
// only knows the grammars bundled with it, so register a community grammar
// before any page renders.
const hljs = require('highlight.js');
const lean = require('highlightjs-lean');

if (!hljs.getLanguage('lean')) {
  hljs.registerLanguage('lean', lean);
}
