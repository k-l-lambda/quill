---
name: math-writing
description: 为 quill 构思、撰写或改写中文数学博客。适用于单篇讲解、系列规划和论文解读，尤其是把抽象概念讲给没有本领域背景的读者。
---

* Synopsis at first, then the detailed explanation.
* To explain a concept, leading with an elementary problem, whose answer references the concept or an analogical equivalence.
* Consider visualizing abstract or complex relationships and algebraic expressions. Prefer SVG (D3, GSAP) for diagrams and WebGL (Three.js) for 3D. [Manim](https://github.com/3b1b/manim) for animation.
* After `<!-- more -->`, include a collapsed `<details>` table titled 记号速查. Cover all specialized notation and temporary names used in formulas, distinguishing symbols reused in different contexts.
* After each key passage that later reasoning builds on, add at least one self-check. Use `<summary>🤔 Question</summary>` for the prompt and keep the answer and explanation inside the collapsed `<details>`.
* After drafting, iterate with `/reader-review`. If many issues surface, consider restructuring the article rather than just patching individual passages.
