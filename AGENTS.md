# Agent Guide — qiushi-zhou.github.io

This repository is Qiushi Zhou's personal academic website and blog, built with Jekyll and hosted on GitHub Pages (`master` branch).

## Blog Publishing Standard (双语博客发文规范)

**All future blog posts MUST follow this bilingual side-by-side format** (modeled after `_posts/2026-07-01-state-of-exception-bilingual.md` and `_posts/2026-02-25-brick-humanoid.md`).

### 1. File Location & Naming
- Place posts in `_posts/YYYY-MM-DD-<slug>.md`.
- Place post images in `assets/images/blog/<slug>/`.

### 2. Front Matter
```yaml
---
layout: post
title: "中文标题 | English Title"
comments: false
bilingual: true
description: ""
keywords: ""
---
```
- **Title**: Always use `"中文标题 | English Title"` separated by ` | ` (with spaces around `|`). `_layouts/post.html` automatically splits it into two stacked lines (`.post-title-cn` on line 1, `.post-title-en` on line 2).
- **No subtitle**: Keep `description: ""`. Do **not** invent or add a subtitle/description unless the user explicitly asks for one (`_layouts/post.html` renders `page.description` as a subtitle whenever it is non-empty and differs from `page.title`).
- **Wide layout**: Always include `bilingual: true` so `_layouts/post.html` adds `post-article--wide` to `<article>` regardless of the post's URL slug.

### 3. Bilingual Body Layout
Wrap the main body in `<div class="bilingual-post"> ... </div>`, with Chinese on the left (`.bilingual-col-cn`) and English on the right (`.bilingual-col-en`). Always add `markdown="1"` on `.bilingual-col` divs so Kramdown parses headings, emphasis, links, etc.

```html
<div class="bilingual-post">

<!-- Section title -->
<div class="bilingual-section bilingual-section--no-border">
<div class="bilingual-col bilingual-col-cn" markdown="1">
### 中文小标题

中文段落内容……
</div>
<div class="bilingual-col bilingual-col-en" markdown="1">
### English Section Heading

English paragraph content...
</div>
</div>

<div class="bilingual-media bilingual-media--inline">
  <img src="/assets/images/blog/<slug>/example.png" alt="Brief description">
</div>

<div class="bilingual-section">
<div class="bilingual-col bilingual-col-cn" markdown="1">
同一章节中图片后的中文段落……
</div>
<div class="bilingual-col bilingual-col-en" markdown="1">
English continuation paragraph after the image...
</div>
</div>

</div><!-- end .bilingual-post -->
```

- Use `###` for section headings inside `.bilingual-col`.
- Keep Chinese and English paragraphs horizontally aligned: whenever an image appears mid-section, split the section into separate `.bilingual-section` blocks above and below the image.
- Use `bilingual-section--no-border` on a `.bilingual-section` that is immediately followed by an image.
- Only leave the default bottom divider border on the final block of a major section (either a `.bilingual-section` or a `.bilingual-media` at the end of a section).

### 4. Image Rules
- **All images MUST be centered and uniform width — 50% of the page width on desktop (100% on mobile `<= 760px`).**
- Wrap every image (or vertical stack of images) in:
  - `<div class="bilingual-media">` when it ends a major section (keeps bottom border), or
  - `<div class="bilingual-media bilingual-media--inline">` when it sits inside a section (no bottom border).
- **Do NOT** place images side-by-side in multi-column grids, and do **not** add custom inline widths. If multiple images appear together, put them in the same `.bilingual-media` container so they stack vertically, each centered at 50% width.
- Note: `_includes/foot.html` automatically wraps `.post-content img` in `<span class="etio-veil">` at runtime. Width rules in `assets/scss/_bilingual.scss` style both `.bilingual-media .etio-veil` (50% width, centered) and `.bilingual-media .etio-veil img` (100% of wrapper) to preserve uniform sizing.

### 5. References
Place references at the end of the post after a horizontal rule `---`, using `.bilingual-references` with two `.ref-col` columns (Chinese on the left, English on the right):

```html
---

<div class="bilingual-references">
<div class="ref-col" markdown="1">
### 参考资源

[1] ...
</div>
<div class="ref-col" markdown="1">
### References

[1] ...
</div>
</div>
```

### 6. Translation Style
- Preserve the author's original Chinese text verbatim unless asked to edit it.
- Translate into crisp, natural, essayistic English (not stiff or overly literal), matching the voice of `_posts/2026-07-01-state-of-exception-bilingual.md`.
- Use standard English academic/philosophical translations for proper terms and book titles (e.g., Yuk Hui's *cosmotechnics*, *Dao* and *Qi*; Gilbert Simondon's *minor* and *major* modes).

### 7. Local Build & Verification
Run Jekyll locally before finishing to verify Sass compilation and Kramdown rendering:

```bash
export PATH="/opt/homebrew/opt/ruby/bin:$PATH" LANG="en_US.UTF-8" LC_ALL="en_US.UTF-8"
bundle exec jekyll build
```

Verify in `_site/<year>/<slug>/index.html`:
- `post-article--wide` is present on `<article>`
- `.post-title-cn` and `.post-title-en` are split onto two lines
- No `<p class="post-desc">` subtitle is rendered (unless explicitly requested)
- Equal counts of `bilingual-col-cn` and `bilingual-col-en`
- Zero unparsed raw Markdown markers (e.g., `### `)
