/* global hexo */
'use strict';

/*
 * hexo-generator-feed 4.0.0 emits <content>…</content> and <summary>…</summary>
 * with no `type` attribute. Atom (RFC 4287 §4.1.3.1) defaults that to
 * type="text", so a reader shows the post's HTML markup as literal text
 * instead of rendering it. Version 3.x wrote type="html"; 4.0.0 dropped it
 * when it moved from nunjucks templates to feedsmith.
 *
 * Add the attribute back on the route before Hexo writes it out. Matching the
 * CDATA opening keeps post bodies that literally contain "<content>" (code
 * samples) from being rewritten.
 */

const CDATA_TAGS = /<(content|summary)>(?=\s*<!\[CDATA\[)/g;

hexo.extend.filter.register('after_generate', function () {
  const routes = this.route.list().filter((path) => /(^|\/)atom\.xml$/.test(path));

  return Promise.all(
    routes.map(
      (path) =>
        new Promise((resolve, reject) => {
          const stream = this.route.get(path);
          const chunks = [];
          stream.on('data', (chunk) => chunks.push(chunk));
          stream.on('error', reject);
          stream.on('end', () => {
            const source = Buffer.concat(chunks).toString('utf8');
            const fixed = source.replace(CDATA_TAGS, '<$1 type="html">');
            if (fixed !== source) this.route.set(path, fixed);
            resolve();
          });
        }),
    ),
  );
});
