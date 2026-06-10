def gen_article(fn, md, cat, prev_a=None, next_a=None):
    hc, toc = md2html(md)
    slug = slugify(fn)
    title = fn.replace('.md', '')
    dt = ADATES.get(fn, '2025-01-01')
    icon = AICONS.get(fn, '\U0001F4C4')
    color = CAT_COLORS.get(cat, '#666')
    ci = CAT_ICONS.get(cat, '\U0001F4C2')
    summ = ASUMM.get(fn, title)
    bt = BLOG_TITLE
    import re as _re
    char_count = len(_re.sub(r'\\s+', '', hc))
    read_min = max(1, round(char_count / 800))
    prev_html = ''
    next_html = ''
    if prev_a:
        p_name = prev_a['fn'].replace('.md', '')
        p_slug = slugify(prev_a['fn'])
        prev_html = f'<a href="/my-blogs/articles/{p_slug}.html" class="post-nav-link"><div class="post-nav-label">\u2190 \u4E0A\u4E00\u7BC7</div><div class="post-nav-title">{p_name}</div></a>'
    if next_a:
        n_name = next_a['fn'].replace('.md', '')
        n_slug = slugify(next_a['fn'])
        next_html = f'<a href="/my-blogs/articles/{n_slug}.html" class="post-nav-link"><div class="post-nav-label">\u4E0B\u4E00\u7BC7 \u2192</div><div class="post-nav-title">{n_name}</div></a>'
    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{h.escape(title)} - {bt}</title>
<meta name="description" content="{h.escape(summ)}">
<link rel="stylesheet" href="/my-blogs/style.css">
<link rel="icon" href="/my-blogs/favicon.svg">
</head>
<body>
<div id="reading-progress"></div>
<div class="page-wrapper">
<nav class="top-nav"><div class="nav-inner">
<a href="/my-blogs/" class="nav-logo">{bt}</a>
<div class="nav-links">
<button class="search-btn" id="searchBtn">\U0001F50D <kbd>Ctrl+K</kbd></button>
<a href="/my-blogs/">\U0001F3E0 \u9996\u9875</a>
</div>
<button class="theme-toggle" id="themeToggle">\U0001F319</button>
</div></nav>
<main class="article-page-layout">
<aside class="article-sidebar">
<div class="sidebar-inner">
<div class="toc-title">\u76EE\u5F55</div>
{toc}
</div>
</aside>
<div class="article-main">
<article class="article-content-wrapper">
<header class="article-header">
<div class="article-meta-top">
<span class="article-category-badge" style="background:{color}20;color:{color}">{ci} {cat}</span>
<span class="article-date">\U0001F4C5 {dt}</span>
<span class="article-reading-time">\U0001F552 {read_min} \u5206\u949F</span>
</div>
<h1 class="article-title">{icon} {h.escape(title)}</h1>
</header>
<div class="article-body markdown-body">{hc}</div>
<div class="article-footer">
<div class="article-footer-left">{prev_html}</div>
<div class="article-footer-right">{next_html}</div>
</div>
</article>
</div>
</main>
<footer class="site-footer"><p>\u00A9 2025 {bt} \u00B7 Built with \u2764\uFE0F</p></footer>
</div>
<button id="back-to-top" aria-label="\u8FD4\u56DE\u9876\u90E8">\U0001F51D</button>
<div id="searchOverlay" class="search-overlay"><div class="search-modal"><div class="search-header"><input type="text" id="searchInput" class="search-input" placeholder="\u641C\u7D22\u6587\u7AE0..." autofocus><button class="search-close" id="searchClose">&times;</button></div><div id="searchResults" class="search-results"></div></div></div>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''
