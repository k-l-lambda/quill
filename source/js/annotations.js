/*
 * Select text in a post, write a note, and it becomes a GitHub issue in
 * k-l-lambda/quill; open annotation issues are highlighted back in the text.
 *
 * Anchoring follows the W3C TextQuoteSelector idea: the selected text plus up to
 * CONTEXT characters on each side, measured over the post's text with KaTeX's
 * hidden MathML copy left out (it would otherwise duplicate every formula).
 * If the text has since changed and the quote is not found, the annotation is
 * listed under the post instead of being dropped.
 *
 * Server: /api/annotations on the self-hosted giscus (window.QUILL_ANNOTATIONS.host).
 * Login: the giscus session in localStorage, shared with the comment box.
 */
(function () {
  'use strict';

  const CFG = window.QUILL_ANNOTATIONS || {};
  const HOST = (CFG.host || '').replace(/\/+$/, '');
  if (!HOST) return;

  const LOGIN_HOST = (CFG.login || HOST).replace(/\/+$/, '');
  const BASE = (function () {
    // Prefer the script's own URL: it survives an injector config rendered by an
    // older build, which would otherwise point at a stale root.
    const src = (document.currentScript && document.currentScript.src) || '';
    const at = src.indexOf('js/annotations.js');
    if (at > 0) return src.slice(0, at);
    return (CFG.base || '/').replace(/\/*$/, '/');
  })();
  const API = HOST + '/api/annotations';
  const SESSION_KEY = 'giscus-session';
  const DRAFT_KEY = 'quill-annotation-draft';
  const CONTEXT = 32;
  const MAX_QUOTE = 1000;
  const SKIP = '.katex-mathml, script, style, noscript, textarea, .qa-ui';

  let root = null;
  let annotations = [];
  let pickButton = null;
  let popover = null;
  let pending = null; // { exact, prefix, suffix } of the current selection

  // ---------------------------------------------------------------- session

  function takeSessionFromUrl() {
    const url = new URL(location.href);
    const session = url.searchParams.get('giscus');
    if (!session) return;
    try { localStorage.setItem(SESSION_KEY, JSON.stringify(session)); } catch (e) { /* ignore */ }
    url.searchParams.delete('giscus');
    history.replaceState(history.state, document.title, url.toString());
  }

  function getSession() {
    try {
      const raw = localStorage.getItem(SESSION_KEY);
      return raw ? JSON.parse(raw) : '';
    } catch (e) {
      return '';
    }
  }

  function clearSession() {
    try { localStorage.removeItem(SESSION_KEY); } catch (e) { /* ignore */ }
  }

  function loginUrl() {
    const back = new URL(location.href);
    back.searchParams.delete('giscus');
    back.hash = '';
    return LOGIN_HOST + '/api/oauth/authorize?redirect_uri=' + encodeURIComponent(back.toString());
  }

  function postPath() {
    return location.pathname.replace(/index\.html$/, '').replace(/\/?$/, '/');
  }

  // ------------------------------------------------------------- text model

  function textModel() {
    const nodes = [];
    let text = '';
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        const parent = node.parentElement;
        if (!parent || parent.closest(SKIP)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      },
    });
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const value = node.nodeValue;
      nodes.push({ node, start: text.length, end: text.length + value.length });
      text += value;
    }
    return { nodes, text };
  }

  function pointOffset(model, container, offset) {
    if (container.nodeType === Node.TEXT_NODE) {
      const hit = model.nodes.find((n) => n.node === container);
      if (hit) return hit.start + offset;
    }
    const probe = document.createRange();
    probe.setStart(container, offset);
    for (const n of model.nodes) {
      if (probe.comparePoint(n.node, 0) >= 0) return n.start;
    }
    return model.text.length;
  }

  function quoteFromSelection() {
    const sel = window.getSelection();
    if (!sel || sel.rangeCount === 0 || sel.isCollapsed) return null;
    const range = sel.getRangeAt(0);
    if (!root.contains(range.commonAncestorContainer)) return null;
    const model = textModel();
    const start = pointOffset(model, range.startContainer, range.startOffset);
    const end = pointOffset(model, range.endContainer, range.endOffset);
    if (end <= start) return null;
    const exact = model.text.slice(start, end);
    if (!exact.trim() || exact.length > MAX_QUOTE) return null;
    return {
      exact,
      prefix: model.text.slice(Math.max(0, start - CONTEXT), start),
      suffix: model.text.slice(end, end + CONTEXT),
      rect: range.getBoundingClientRect(),
    };
  }

  function commonSuffix(a, b) {
    let n = 0;
    while (n < a.length && n < b.length && a[a.length - 1 - n] === b[b.length - 1 - n]) n++;
    return n;
  }

  function commonPrefix(a, b) {
    let n = 0;
    while (n < a.length && n < b.length && a[n] === b[n]) n++;
    return n;
  }

  // Best occurrence of `exact`, judged by how much of the stored context matches.
  function locate(model, quote) {
    const { exact } = quote;
    let best = null;
    for (let i = model.text.indexOf(exact); i !== -1; i = model.text.indexOf(exact, i + 1)) {
      const before = model.text.slice(Math.max(0, i - CONTEXT), i);
      const after = model.text.slice(i + exact.length, i + exact.length + CONTEXT);
      const score = commonSuffix(before, quote.prefix || '') + commonPrefix(after, quote.suffix || '');
      if (!best || score > best.score) best = { start: i, end: i + exact.length, score };
    }
    return best;
  }

  function highlight(start, end, number) {
    const model = textModel();
    const marks = [];
    for (const n of model.nodes) {
      if (n.end <= start || n.start >= end) continue;
      let node = n.node;
      const from = Math.max(start, n.start) - n.start;
      const to = Math.min(end, n.end) - n.start;
      if (to < node.nodeValue.length) node.splitText(to);
      if (from > 0) node = node.splitText(from);
      if (!node.nodeValue.trim()) continue;
      const mark = document.createElement('mark');
      mark.className = 'qa-mark';
      mark.dataset.qa = String(number);
      node.parentNode.insertBefore(mark, node);
      mark.appendChild(node);
      marks.push(mark);
    }
    return marks;
  }

  // ------------------------------------------------------------- rendering

  // The post's own formulas are rendered when the site is built; annotation
  // bodies arrive from GitHub as HTML with `$…$` still literal, so they are
  // rendered here, with KaTeX loaded only when a card actually contains math.
  let katexLoading = null;

  function loadScript(src) {
    return new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = src;
      script.onload = resolve;
      script.onerror = () => reject(new Error('Failed to load ' + src));
      document.head.appendChild(script);
    });
  }

  function hasMath(text) {
    return text.indexOf('$') !== -1 || text.indexOf('\\(') !== -1 || text.indexOf('\\[') !== -1;
  }

  function renderMath(node) {
    if (!hasMath(node.textContent || '')) return;
    if (!katexLoading) {
      katexLoading = loadScript(BASE + 'katex/katex.min.js')
        .then(() => loadScript(BASE + 'katex/auto-render.min.js'));
    }
    katexLoading.then(() => {
      if (typeof window.renderMathInElement !== 'function' || !node.isConnected) return;
      window.renderMathInElement(node, {
        delimiters: [
          { left: '$$', right: '$$', display: true },
          { left: '$', right: '$', display: false },
          { left: '\\[', right: '\\]', display: true },
          { left: '\\(', right: '\\)', display: false },
        ],
        throwOnError: false,
        ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code', 'option'],
      });
    }).catch(() => { /* math is optional; leave the source text */ });
  }

  function el(tag, cls, text) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text != null) node.textContent = text;
    return node;
  }

  function formatDate(iso) {
    try {
      return new Date(iso).toLocaleDateString(document.documentElement.lang || undefined, {
        year: 'numeric', month: 'short', day: 'numeric',
      });
    } catch (e) {
      return iso.slice(0, 10);
    }
  }

  function avatarImage(author, size) {
    const avatar = el('img', 'qa-avatar');
    avatar.src = author.avatarUrl + (author.avatarUrl.includes('?') ? '&' : '?') + 's=' + size * 2;
    avatar.alt = '';
    avatar.width = size;
    avatar.height = size;
    return avatar;
  }

  function authorLink(author) {
    const who = el('a', 'qa-author', author.login);
    who.href = author.url;
    who.target = '_blank';
    who.rel = 'noopener';
    return who;
  }

  // Replies live in the issue thread; the API ships the newest few so a
  // continued discussion reads on the page without a trip to GitHub.
  function replyItem(r) {
    const item = el('div', 'qa-reply');
    const head = el('div', 'qa-card-head');
    head.append(avatarImage(r.author, 20), authorLink(r.author), el('span', 'qa-date', formatDate(r.createdAt)));
    const body = el('div', 'qa-body');
    // GitHub sanitises body_html server-side before returning it.
    body.innerHTML = r.bodyHTML;
    renderMath(body);
    item.append(head, body);
    return item;
  }

  function annotationCard(a) {
    const card = el('div', 'qa-card');
    const head = el('div', 'qa-card-head');
    head.append(avatarImage(a.author, 24), authorLink(a.author), el('span', 'qa-date', formatDate(a.createdAt)));
    const body = el('div', 'qa-body');
    // GitHub sanitises body_html server-side before returning it.
    body.innerHTML = a.bodyHTML;
    renderMath(body);
    card.append(head, body);
    const replies = Array.isArray(a.replies) ? a.replies : [];
    if (replies.length) {
      const thread = el('div', 'qa-replies');
      replies.forEach((r) => thread.appendChild(replyItem(r)));
      card.appendChild(thread);
    }
    const foot = el('div', 'qa-card-foot');
    const link = el('a', 'qa-link', a.comments ? `在 GitHub 上回复（${a.comments}）` : '在 GitHub 上回复');
    link.href = a.url;
    link.target = '_blank';
    link.rel = 'noopener';
    foot.append(link);
    card.append(foot);
    return card;
  }

  function closePopover() {
    if (popover) popover.remove();
    popover = null;
  }

  function openPopover(rect, build) {
    closePopover();
    popover = el('div', 'qa-ui qa-pop');
    popover.setAttribute('role', 'dialog');
    build(popover);
    document.body.appendChild(popover);
    const width = popover.offsetWidth;
    const margin = 12;
    let left = rect.left + window.scrollX + rect.width / 2 - width / 2;
    left = Math.max(window.scrollX + margin,
      Math.min(left, window.scrollX + document.documentElement.clientWidth - width - margin));
    popover.style.left = left + 'px';
    popover.style.top = (rect.bottom + window.scrollY + 8) + 'px';
    const focus = popover.querySelector('textarea');
    if (focus) focus.focus();
  }

  function showAnnotations(numbers, rect) {
    const list = annotations.filter((a) => numbers.includes(a.number));
    if (!list.length) return;
    openPopover(rect, (pop) => {
      list.forEach((a) => pop.appendChild(annotationCard(a)));
    });
  }

  function excerpt(text) {
    const flat = text.replace(/\s+/g, ' ').trim();
    return flat.length > 120 ? flat.slice(0, 120) + '…' : flat;
  }

  function showComposer(quote, rect, draftText) {
    openPopover(rect, (pop) => {
      pop.appendChild(el('blockquote', 'qa-quote', excerpt(quote.exact)));
      const box = el('textarea', 'qa-input');
      box.rows = 4;
      box.maxLength = 10000;
      box.placeholder = '写下你的批注（支持 Markdown），发布后会在 GitHub 上建一个 issue';
      if (draftText) box.value = draftText;
      const status = el('div', 'qa-status');
      const actions = el('div', 'qa-actions');
      const cancel = el('button', 'qa-btn qa-btn-ghost', '取消');
      cancel.type = 'button';
      cancel.addEventListener('click', closePopover);
      const submit = el('button', 'qa-btn', getSession() ? '发布' : '使用 GitHub 登录并发布');
      submit.type = 'button';
      submit.addEventListener('click', () => submitAnnotation(quote, box, submit, status));
      actions.append(cancel, submit);
      pop.append(box, status, actions);
    });
  }

  function saveDraft(quote, text) {
    try {
      sessionStorage.setItem(DRAFT_KEY, JSON.stringify({
        path: postPath(), quote: { exact: quote.exact, prefix: quote.prefix, suffix: quote.suffix }, text,
      }));
    } catch (e) { /* ignore */ }
  }

  function takeDraft() {
    try {
      const raw = sessionStorage.getItem(DRAFT_KEY);
      sessionStorage.removeItem(DRAFT_KEY);
      const draft = raw ? JSON.parse(raw) : null;
      return draft && draft.path === postPath() ? draft : null;
    } catch (e) {
      return null;
    }
  }

  async function submitAnnotation(quote, box, button, status) {
    const comment = box.value.trim();
    if (!comment) {
      status.textContent = '批注内容不能为空。';
      box.focus();
      return;
    }
    const session = getSession();
    if (!session) {
      saveDraft(quote, box.value);
      location.href = loginUrl();
      return;
    }
    button.disabled = true;
    status.textContent = '正在发布…';
    try {
      const response = await fetch(API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          session,
          path: postPath(),
          quote: { exact: quote.exact, prefix: quote.prefix, suffix: quote.suffix },
          comment,
        }),
      });
      const data = await response.json().catch(() => ({}));
      if (response.status === 401) {
        clearSession();
        saveDraft(quote, box.value);
        status.textContent = '登录已失效，正在重新登录…';
        location.href = loginUrl();
        return;
      }
      if (!response.ok) throw new Error(data.error || ('HTTP ' + response.status));
      annotations.push(data.annotation);
      window.getSelection().removeAllRanges();
      closePopover();
      renderAll();
      const marks = root.querySelectorAll(`mark.qa-mark[data-qa="${data.annotation.number}"]`);
      marks.forEach((m) => m.classList.add('qa-mark-new'));
    } catch (error) {
      button.disabled = false;
      status.textContent = '发布失败：' + error.message;
    }
  }

  function clearRendered() {
    root.querySelectorAll('mark.qa-mark').forEach((mark) => {
      const parent = mark.parentNode;
      while (mark.firstChild) parent.insertBefore(mark.firstChild, mark);
      parent.removeChild(mark);
    });
    root.normalize();
    document.querySelectorAll('.qa-orphans').forEach((node) => node.remove());
  }

  function renderAll() {
    clearRendered();
    const orphans = [];
    for (const a of annotations) {
      const hit = locate(textModel(), a.quote);
      if (!hit || !highlight(hit.start, hit.end, a.number).length) orphans.push(a);
    }
    if (orphans.length) {
      const section = el('section', 'qa-ui qa-orphans');
      section.appendChild(el('h3', 'qa-orphans-title', '未能定位到原文的批注'));
      for (const a of orphans) {
        section.appendChild(el('blockquote', 'qa-quote', excerpt(a.quote.exact)));
        section.appendChild(annotationCard(a));
      }
      root.after(section);
    }
  }

  // ------------------------------------------------------------- selection

  function hidePick() {
    if (pickButton) pickButton.style.display = 'none';
  }

  // Phones and tablets draw their own selection controls (Copy, Select all, …)
  // right above the selected text, where the pick button would sit on desktop.
  function coarsePointer() {
    if (!window.matchMedia) return 'ontouchstart' in window;
    return window.matchMedia('(pointer: coarse)').matches ||
      (window.matchMedia('(hover: none)').matches && navigator.maxTouchPoints > 0);
  }

  function placePick(r) {
    const w = pickButton.offsetWidth;
    const h = pickButton.offsetHeight;
    const vw = document.documentElement.clientWidth || window.innerWidth;
    let left, top;
    if (coarsePointer()) {
      // Below the selection, centred between the drag handles at its ends and
      // far enough down to clear them, but still inside the visible viewport.
      left = r.left + (r.width - w) / 2;
      top = Math.min(r.bottom + 24, window.scrollY + window.innerHeight - h - 8);
    } else {
      left = r.right - w / 2;
      top = r.top - h - 8;
    }
    left = Math.max(8, Math.min(left, vw - w - 8));
    pickButton.style.left = (left + window.scrollX) + 'px';
    pickButton.style.top = (top + window.scrollY) + 'px';
  }

  function onSelectionEnd() {
    setTimeout(() => {
      if (popover && popover.contains(document.activeElement)) return;
      const quote = quoteFromSelection();
      if (!quote) {
        hidePick();
        return;
      }
      pending = quote;
      if (!pickButton) {
        pickButton = el('button', 'qa-ui qa-pick', '批注');
        pickButton.type = 'button';
        pickButton.addEventListener('mousedown', (e) => e.preventDefault());
        pickButton.addEventListener('click', () => {
          hidePick();
          if (pending) showComposer(pending, pending.rect);
        });
        document.body.appendChild(pickButton);
      }
      pickButton.style.display = 'block';
      placePick(quote.rect);
    }, 0);
  }

  function onDocumentClick(e) {
    const mark = e.target.closest && e.target.closest('mark.qa-mark');
    if (mark && root && root.contains(mark)) {
      const numbers = [];
      for (let m = mark; m && m !== root; m = m.parentElement) {
        if (m.matches('mark.qa-mark')) numbers.push(Number(m.dataset.qa));
      }
      showAnnotations(numbers, mark.getBoundingClientRect());
      return;
    }
    if (popover && !popover.contains(e.target) && !(pickButton && pickButton.contains(e.target))) {
      closePopover();
    }
  }

  // ---------------------------------------------------------------- startup

  async function load() {
    const response = await fetch(API + '?path=' + encodeURIComponent(postPath()));
    if (!response.ok) return;
    const data = await response.json();
    annotations = Array.isArray(data.annotations) ? data.annotations : [];
    renderAll();
  }

  let listening = false;

  function init() {
    closePopover();
    hidePick();
    annotations = [];
    root = document.querySelector('article.article-type-post #post-body');
    if (!root) return;
    takeSessionFromUrl();
    if (!listening) {
      document.addEventListener('mouseup', onSelectionEnd);
      document.addEventListener('keyup', (e) => { if (e.key === 'Shift') onSelectionEnd(); });
      document.addEventListener('touchend', onSelectionEnd);
      document.addEventListener('click', onDocumentClick);
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { closePopover(); hidePick(); } });
      listening = true;
    }
    load().then(() => {
      const draft = takeDraft();
      if (!draft) return;
      const hit = locate(textModel(), draft.quote);
      let rect = root.getBoundingClientRect();
      if (hit) {
        const marks = highlight(hit.start, hit.end, 0);
        if (marks.length) {
          marks[0].scrollIntoView({ block: 'center' });
          rect = marks[0].getBoundingClientRect();
          marks.forEach((m) => m.classList.add('qa-mark-draft'));
        }
      }
      showComposer(draft.quote, rect, draft.text);
    }).catch(() => { /* annotations are optional; never break the page */ });
  }

  init();
  if (window.volantis && volantis.pjax && typeof volantis.pjax.push === 'function') {
    volantis.pjax.push(init, 'annotations');
  }
})();
