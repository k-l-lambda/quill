# Quill

A Hexo blog using the [Volantis](https://github.com/volantis-x/hexo-theme-volantis) theme, set up to render the
mathematical posts written for `klblog` (KaTeX math, footnotes, figures with embedded iframes, SVG figures).

## Stack

| Piece | Choice | Why |
|---|---|---|
| Hexo | 8.x | required by Volantis 6.8 |
| Theme | `themes/volantis` (git clone, v6.8.3) | pinned checkout, updatable with `git -C themes/volantis pull` |
| Markdown | `hexo-renderer-markdown-it` | `markdown-it` 13, raw HTML, GFM tables |
| Math | `markdown-it-texmath` + `katex` | rendered **at build time**: `$...$` inline, `$$...$$` display |
| Footnotes | `markdown-it-footnote` | `[^label]` references |
| Search index | `hexo-generator-json-content` | Volantis' `/content.json` |

`hexo-renderer-marked` (the Hexo default) is **not** installed — two markdown renderers would collide.

## Layout

```
markdown/katex.cjs          markdown-it plugin: wires texmath to the KaTeX engine
source/katex/               vendored katex.min.css + fonts (served at /katex/)
source/css/texmath.css      texmath's <eq>/<eqn>/<section.eqno> styles
source/css/custom.css       site tweaks: scrollable display math, .max800 figures
_config.yml                 site config, markdown pipeline, head imports
_config.volantis.yml        theme overrides (author, ...), merged over the theme config
```

Head links are injected through Volantis' `import.head_end` in `_config.yml`.

## Commands

```bash
npm run server        # preview on :4000
npm run serve:draft   # preview including source/_drafts/, links /klstudio first
npm run build         # generate public/
npm run build:draft   # generate including drafts
npm run link-klstudio # symlink ../../klstudio/docs into public/klstudio for local preview
```

The draft `source/_drafts/automorphic-form-1.md` is a copy of the klblog original; it embeds
`/klstudio/embed.html#/documents/...` iframes, which is what `link-klstudio` provides locally.

## Notes

- `url`/`root` in `_config.yml` are still `http://localhost:4000` and `/`. Set them to the real
  deploy address before publishing. The drafts use root-absolute paths (`/images/automorphic/...`),
  so a project-page deploy under a subdirectory would need `root` adjusted *and* those links rewritten.
- `themes/volantis` is a nested git repository; the parent repo will see it as an untracked
  directory (or a gitlink). Decide whether to vendor it, make it a submodule, or ignore it before committing.
- Volantis does not display a post's `subtitle` front-matter field; the draft carries one, and it is ignored.
