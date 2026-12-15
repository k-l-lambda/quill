---
name: annotation-triage
description: 巡检 quill 仓库里 open 的 annotation issue，若最后一条评论是读者的提问或 bug 报告，就以 kl-quill[bot] 身份分析并回复；核实后确需改稿（或用户明确要求）时，再开修复分支、提 PR 并回链到 issue。用在用户说"看看批注有没有要回的""处理一下 annotation issue"时，也可定期跑。
---

# 批注巡检与回复

批注是读者在文章正文上划一句话留下的 issue，正文里那条高亮就是它。读者在 issue 里追问时，页面上能看到，但没有人会主动回答——这个流程就是那个"人"。

三条原则：

- **只回该回的**：最后一条评论已经是我们回的，就停在那里；只是"谢谢""收到"的，不追着回。
- **先核实再开口**：批注常指向文章里的具体句子，回复前回到原文看上下文，别凭 issue 里的摘录下结论。
- **能改就改，改完再说**：问题成立时，一句"已修正"不如一个 PR 链接。

## 前提

- 在 `k-llambda` 的 quill 检出里操作（`/home/camus/work/quill`），先 `git status` 确认没有别人的未提交改动；有就换 worktree，别在共享检出上切分支。
- `gh` 需要走代理。先 `source .claude/skills/annotation-triage/scripts/bot.local`，它把 `QUILL_PROXY` 导出为 `HTTPS_PROXY`，之后的 `gh`、`curl` 都按这个值走；直连 api.github.com 会 TLS 超时。
- bot 身份用 GitHub App，不用 `gh`：`gh issue comment` 会以维护者本人身份发言，页面上就成了"作者自己回自己"。App id、installation、私钥路径和代理都写在 `scripts/bot.local`（`*.local` 被 gitignore，不入库）；新机器上从 `scripts/bot.local.example` 复制一份填好，私钥放在仓库外或同样被忽略的 `*.local` 目录里。App 需要 `issues: write`（另有 `discussions: write`）。

## 流程

### 1. 拉队列

```bash
gh issue list --repo k-l-lambda/quill \
  --label annotation --state open --json number,title,updatedAt,comments,author --limit 50
```

`comments` 里就是整条线程。判断"该不该回"只看最后一条的作者：

- `kl-quill[bot]`（或任何 `*[bot]`）→ 已经回过，跳过。
- 读者本人，且内容是提问、质疑、报错 → 处理。
- 读者本人，只是致谢/确认 → 不回。

### 2. 读上下文

```bash
gh issue view <N> --repo k-l-lambda/quill \
  --json number,title,body,comments,state,url
```

issue 正文里有两类线索：开头是被引用段落的 blockquote，末尾是机器可读的标记

```
<!-- quill-annotation {"v":1,"path":"/quill/2026/12/13/iut/","exact":"…","prefix":"…","suffix":"…"} -->
```

`path` 是文章路径，`exact` 是高亮的那句原文，`prefix`/`suffix` 是两侧各 32 字的上下文。

### 3. 定位文章

路径是 `:year/:month/:day/:title/` 形式，站点根为 `/quill/`。最后一段就是文章 slug：

```
/quill/2026/12/13/iut/  →  source/_posts/iut.md
```

用 front matter 的 `date` 核对年月日是否与路径一致；对不上就说明文章改过 permalink，按标题在 `source/_posts/` 里搜。在文中检索 `exact` 那句话，读它所在的整节——批注抱怨的往往不是那句话本身，而是它依赖的定义或前文。

### 4. 分析

按批注的类型分别处理：

| 类型 | 做法 |
|---|---|
| 定义缺失/跳步 | 回原文确认是否真的没交代；是就把该补的定义补上，并在回复里给出补法 |
| 事实或公式错误 | 独立验算一遍（不依赖自己的记忆），确认后改稿 |
| 表述歧义 | 指出两种读法，说明原意，再看是否值得改句子 |
| 对结论的质疑 | 区分"文章没论证清楚"和"结论错了"，前者改文章，后者给出反例或承认 |
| 与文章无关的提问 | 简短回答，不必改稿 |

拿不准时，回复里说清楚"哪部分我能确认、哪部分存疑"，不要为了显得权威而编造出处或页码。

### 5. 回复（bot 身份）

先把回复写成文件，再发：

```bash
.claude/skills/annotation-triage/scripts/bot-comment.sh --issue <N> --body-file /tmp/reply.md --dry-run
.claude/skills/annotation-triage/scripts/bot-comment.sh --issue <N> --body-file /tmp/reply.md
```

成功时打印评论的 `html_url`。脚本每次现签 JWT（10 分钟）换 installation token（1 小时），不落盘。它从同目录的 `bot.local` 读 `QUILL_APP_ID`、`QUILL_INSTALLATION_ID`、`QUILL_APP_KEY`、`QUILL_PROXY`，缺文件或缺变量会直接报错退出；`--dry-run` 只验签名和 issue 可达性，不发评论。

回复的写法：

- 中文，先给结论，再给依据；一段话能说完就别分五段。
- 引用原文时用 `> ` 或直接复述那一句，让读者知道你在回应哪里。
- 提到改动时给出具体位置（小节名或原句），不要只说"已修改"。
- 公式用 `$…$` / `$$…$$`，页面会把批注里的 TeX 渲染出来。
- 不放内部细节：不贴 token、不贴运行命令、不贴本机路径。

### 6. 需要改稿时开 PR

只有两种情况动手改文章：批注指出的确实是错误（事实、公式、断裂的论证），或用户明确要求按批注改。措辞偏好之类的不改。

```bash
cd /home/camus/work/quill
git switch -c fix/issue-<N>-<slug> main      # 分支名带 issue 号，便于追溯
# 编辑 source/_posts/<slug>.md
npx hexo generate                            # 至少确认构建通过、公式没坏
git add source/_posts/<slug>.md
git commit -m "post: <一句话说明改了什么> (#<N>)"
git push origin fix/issue-<N>-<slug>
gh pr create --repo k-l-lambda/quill \
  --base main --head fix/issue-<N>-<slug> \
  --title "<一句话标题>" \
  --body "回应 #<N>：<问题是什么>；<怎么改的>。

Fixes #<N>"
```

`Fixes #<N>` 会让 PR 合并时自动关掉 issue；若读者可能还要追问，用 `Refs #<N>` 保留讨论。

PR 开好后，用 bot 在 issue 里回一条，带上 PR 链接和结论（同第 5 步）。合并与否交给维护者，不要自己合、也不要自己关 issue。

## 收尾与验证

- 发完评论，确认页面上能看到：`curl -s -x "$QUILL_PROXY" 'https://giscus-quill-k-l-lambda.vercel.app/api/annotations?path=<path>'`，`replies` 末尾应出现 `kl-quill[bot]` 那条（CDN 缓存 `s-maxage=60`，可能晚一分钟）。
- 一次巡检的结论（回了哪几条、开了哪个 PR）用一两句话报给用户；不要逐条复述回复内容。
- 工作树保持干净：改稿走分支，不要在 `main` 上留未提交的编辑——这个检出常有别的会话同时在用，分支切换会把未提交的改动冲掉。

## 不要做

- 不用 `gh issue comment` / `gh issue close` 代替 bot 回复与人工判断。
- 不回自己的回复（最后一条是 bot 就停）。
- 不在一个 issue 里连发多条；需要补充就编辑思路、一次说清。
- 不把私钥、installation token、内部脚本路径写进回复或日记。
