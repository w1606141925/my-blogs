def gen_homepage(articles, search_json='[]'):
    cat_tabs = ''
    cat_sections = ''
    bt = BLOG_TITLE
    for cat in CATEGORIES:
        cat_arts = [a for a in articles if a['cat'] == cat]
        if not cat_arts: continue
        color = CAT_COLORS.get(cat, '#666')
        ci = CAT_ICONS.get(cat, '\U0001F4C2')
        cs = slugify(cat)
        cat_tabs += f'<a href="#cat-{cs}" class="cat-tab" style="--cat-color:{color}"><span class="cat-tab-icon">{ci}</span><span>{cat}</span></a>\n'
        arts_html = ''
        for idx, a in enumerate(cat_arts):
            fn = a['fn']
            name = fn.replace('.md', '')
            sl = slugify(fn)
            dt = a['date']
            ai = AICONS.get(fn, '\U0001F4C4')
            summ = ASUMM.get(fn, '')
            delay = (idx % 4) + 1
            arts_html += f'<a href="/my-blogs/articles/{sl}.html" class="article-card reveal reveal-delay-{delay}" style="--accent:{color}"><div class="article-card-icon">{ai}</div><div class="article-card-title">{name}</div><div class="article-card-summary">{h.escape(summ)}</div><div class="article-card-meta"><span class="article-card-date">\U0001F4C5 {dt}</span><span class="article-card-cat">{ci} {cat}</span></div></a>\n'
        cat_sections += f'<section class="category-section reveal" id="cat-{cs}"><div class="section-header"><h2 class="section-title">{ci} {cat}</h2><span class="section-count">{len(cat_arts)}</span></div><div class="article-grid">{arts_html}</div></section>\n'
    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{bt} - {BLOG_SUBTITLE}</title>
<meta name="description" content="{bt}\uFF0C{u'\u6DB5\u76D6\u6570\u636E\u5E93\u3001\u8FD0\u7EF4\u90E8\u7F72\u3001\u9879\u76EE\u5B9E\u6218\u3001\u7F16\u7A0B\u968F\u7B14\u7B49\u6280\u672F\u5185\u5BB9'}">
<link rel="stylesheet" href="/my-blogs/style.css">
<link rel="icon" href="/my-blogs/favicon.svg">
</head>
<body>
<div class="page-wrapper">
<nav class="top-nav"><div class="nav-inner">
<a href="/my-blogs/" class="nav-logo">{bt}</a>
<div class="nav-links">
<button class="search-btn" id="searchBtn">\U0001F50D <kbd>Ctrl+K</kbd></button>
</div>
<button class="theme-toggle" id="themeToggle">\U0001F319</button>
</div></nav>
<main>
<section class="hero-section reveal">
<div class="hero-content">
<div class="hero-avatar-wrapper"><div class="hero-avatar">\U0001F98A</div></div>
<h1 class="hero-title">{bt}</h1>
<p class="hero-desc">{BLOG_SUBTITLE}</p>
<div class="hero-stats">
<div class="stat-item"><span class="stat-num">{len(articles)}</span><span class="stat-label">\u6587\u7AE0</span></div>
<div class="stat-item"><span class="stat-num">{len(CATEGORIES)}</span><span class="stat-label">\u5206\u7C7B</span></div>
</div>
<div class="hero-tags">
<span class="hero-tag" style="--tag-color:#4A90D9">{CAT_ICONS.get('\u6570\u636E\u5E93\u6280\u672F', '')} \u6570\u636E\u5E93</span>
<span class="hero-tag" style="--tag-color:#E67E22">{CAT_ICONS.get('\u8FD0\u7EF4\u90E8\u7F72', '')} \u8FD0\u7EF4</span>
<span class="hero-tag" style="--tag-color:#27AE60">{CAT_ICONS.get('\u9879\u76EE\u5B9E\u6218', '')} \u9879\u76EE</span>
<span class="hero-tag" style="--tag-color:#8E44AD">{CAT_ICONS.get('\u7F16\u7A0B\u968F\u7B14', '')} \u968F\u7B14</span>
</div>
</div>
</section>
<section class="cat-tabs-section"><div class="cat-tabs">{cat_tabs}</div></section>
<section class="articles-section"><div class="articles-container">{cat_sections}</div></section>
</main>
<footer class="site-footer"><p>\u00A9 2025 {bt} \u00B7 \u8BB0\u5F55\u8BA9\u6280\u672F\u66F4\u6709\u6E29\u5EA6</p></footer>
</div>
<script id="searchData" type="application/json">{search_json}</script>
<button id="back-to-top" aria-label="\u8FD4\u56DE\u9876\u90E8">\U0001F51D</button>
<div id="searchOverlay" class="search-overlay"><div class="search-modal"><div class="search-header"><input type="text" id="searchInput" class="search-input" placeholder="\u641C\u7D22\u6587\u7AE0..." autofocus><button class="search-close" id="searchClose">&times;</button></div><div id="searchResults" class="search-results"></div></div></div>
<script id="searchData" type="application/json">{search_json}</script>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''
