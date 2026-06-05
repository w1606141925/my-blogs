import os, re, html as h, json, markdown

BLOG_DIR = r'D:\WorkSpace\github\my-blogs'
CONTENT_DIR = os.path.join(BLOG_DIR, 'blogs')
ARTICLES_DIR = os.path.join(BLOG_DIR, 'articles')
JS_DIR = os.path.join(BLOG_DIR, 'js')

CONFIG = {}
exec(open(os.path.join(BLOG_DIR, 'blog_config.py'), encoding='utf-8').read(), CONFIG)

def get_cat(fn):
    for cat, files in CONFIG['CAT_MAP'].items():
        if fn in files: return cat
    return '\u5176\u4ed6'

def slugify(text):
    text = text.replace('.md', '')
    text = re.sub(r'[^\w\u4e00-\u9fff]+', '-', text)
    return text.strip('-')

def md2html(md):
    return markdown.markdown(md, extensions=['fenced_code', 'codehilite', 'tables', 'nl2br'])

def gen_article(fn, md, cat):
    hc = md2html(md)
    slug = slugify(fn)
    title = fn.replace('.md', '')
    dt = CONFIG['ADATES'].get(fn, '2025-01-01')
    icon = CONFIG['AICONS'].get(fn, '\U0001F4C4')
    color = CONFIG['CAT_COLORS'].get(cat, '#666')
    ci = CONFIG['CAT_ICONS'].get(cat, '\U0001F4C2')
    summ = CONFIG['ASUMM'].get(fn, title)
    bt = CONFIG['BLOG_TITLE']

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
<div class="page-wrapper">
<nav class="top-nav"><div class="nav-inner">
<a href="/my-blogs/" class="nav-logo">{bt}</a>
<div class="nav-links"><a href="/my-blogs/">\U0001F3E0 \u9996\u9875</a></div>
<button class="theme-toggle" id="themeToggle">\U0001F319</button>
</div></nav>
<main class="article-page">
<article class="article-content-wrapper">
<header class="article-header">
<div class="article-meta-top">
<span class="article-category-badge" style="background:{color}20;color:{color}">{ci} {cat}</span>
<span class="article-date">\U0001F4C5 {dt}</span>
</div>
<h1 class="article-title">{icon} {h.escape(title)}</h1>
</header>
<div class="article-body markdown-body">{hc}</div>
<div class="article-footer">
<a href="/my-blogs/" class="back-home">\u2190 \u8fd4\u56de\u9996\u9875</a>
<span class="article-category-badge" style="background:{color}20;color:{color}">{ci} {cat}</span>
</div>
</article>
</main>
<footer class="site-footer"><p>\u00A9 2025 {bt} \u00B7 Built with \u2764\uFE0F</p></footer>
</div>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

def gen_homepage(articles):
    cat_tabs = ''
    cat_sections = ''
    bt = CONFIG['BLOG_TITLE']

    for cat in CONFIG['CATEGORIES']:
        cat_arts = [a for a in articles if a['cat'] == cat]
        if not cat_arts: continue
        color = CONFIG['CAT_COLORS'].get(cat, '#666')
        ci = CONFIG['CAT_ICONS'].get(cat, '\U0001F4C2')
        cs = slugify(cat)

        cat_tabs += f'<a href="#cat-{cs}" class="cat-tab" style="--cat-color:{color}"><span class="cat-tab-icon">{ci}</span><span class="cat-tab-name">{cat}</span><span class="cat-tab-count">{len(cat_arts)}</span></a>'
        cat_sections += f'<section class="category-section" id="cat-{cs}"><div class="section-header"><h2 class="section-title"><span class="section-icon" style="color:{color}">{ci}</span>{cat}</h2><span class="section-count">{len(cat_arts)} \u7bc7\u6587\u7ae0</span></div><div class="article-grid">'

        for a in cat_arts:
            fn = a['fn']
            name = fn.replace('.md', '')
            sl = slugify(fn)
            dt = a['date']
            ai = CONFIG['AICONS'].get(fn, '\U0001F4C4')
            summ = CONFIG['ASUMM'].get(fn, '')
            cat_sections += f'<a href="/my-blogs/articles/{sl}.html" class="article-card" style="--accent:{color}"><div class="card-icon">{ai}</div><div class="card-content"><h3 class="card-title">{h.escape(name)}</h3><p class="card-summary">{h.escape(summ)}</p><div class="card-footer"><span class="card-date">\U0001F4C5 {dt}</span><span class="card-cat-tag" style="background:{color}20;color:{color}">{ci} {cat}</span></div></div></a>'

        cat_sections += '</div></section>'

    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{bt} - {CONFIG['BLOG_SUBTITLE']}</title>
<meta name="description" content="{bt}\uff0c\u6db5\u76d6\u6570\u636e\u5e93\u3001\u8fd0\u7ef4\u90e8\u7f72\u3001\u9879\u76ee\u5b9e\u6218\u3001\u7f16\u7a0b\u968f\u7b14">
<link rel="stylesheet" href="/my-blogs/style.css">
<link rel="icon" href="/my-blogs/favicon.svg">
</head>
<body>
<div class="page-wrapper">
<nav class="top-nav"><div class="nav-inner">
<a href="/my-blogs/" class="nav-logo">{bt}</a>
<div class="nav-links"><a href="/my-blogs/">\U0001F3E0 \u9996\u9875</a></div>
<button class="theme-toggle" id="themeToggle">\U0001F319</button>
</div></nav>
<main>
<section class="hero-section">
<div class="hero-bg"></div>
<div class="hero-content">
<div class="hero-avatar-wrapper"><div class="hero-avatar">\U0001F98A</div></div>
<h1 class="hero-title">{bt}</h1>
<p class="hero-desc">{CONFIG['BLOG_SUBTITLE']}</p>
<div class="hero-stats">
<div class="stat-item"><span class="stat-num">{len(articles)}</span><span class="stat-label">\u6587\u7ae0</span></div>
<div class="stat-item"><span class="stat-num">{len(CONFIG['CATEGORIES'])}</span><span class="stat-label">\u5206\u7c7b</span></div>
</div>
<div class="hero-tags">
<span class="hero-tag" style="--tag-color:#4A90D9">{CONFIG['CAT_ICONS']['\u6570\u636e\u5e93\u6280\u672f']} \u6570\u636e\u5e93</span>
<span class="hero-tag" style="--tag-color:#E67E22">{CONFIG['CAT_ICONS']['\u8fd0\u7ef4\u90e8\u7f72']} \u8fd0\u7ef4</span>
<span class="hero-tag" style="--tag-color:#27AE60">{CONFIG['CAT_ICONS']['\u9879\u76ee\u5b9e\u6218']} \u9879\u76ee</span>
<span class="hero-tag" style="--tag-color:#8E44AD">{CONFIG['CAT_ICONS']['\u7f16\u7a0b\u968f\u7b14']} \u968f\u7b14</span>
</div>
</div>
</section>
<section class="cat-tabs-section"><div class="cat-tabs">{cat_tabs}</div></section>
<section class="articles-section"><div class="articles-container">{cat_sections}</div></section>
</main>
<footer class="site-footer"><p>\u00A9 2025 {bt} \u00B7 \u8bb0\u5f55\u8ba9\u6280\u672f\u66f4\u6709\u6e29\u5ea6</p></footer>
</div>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

def gen_css():
    return CONFIG['CSS']

def gen_js():
    return CONFIG['JS']

def build():
    print('Building blog...')
    os.makedirs(ARTICLES_DIR, exist_ok=True)
    os.makedirs(JS_DIR, exist_ok=True)
    articles = []
    for fn in sorted(os.listdir(CONTENT_DIR)):
        if not fn.endswith('.md'): continue
        with open(os.path.join(CONTENT_DIR, fn), 'r', encoding='utf-8') as f:
            md = f.read()
        cat = get_cat(fn)
        dt = CONFIG['ADATES'].get(fn, '2025-01-01')
        articles.append({'fn': fn, 'md': md, 'cat': cat, 'date': dt})
        print(f"  {CONFIG['AICONS'].get(fn, '?')} {fn}")

    for a in articles:
        slug = slugify(a['fn'])
        html = gen_article(a['fn'], a['md'], a['cat'])
        with open(os.path.join(ARTICLES_DIR, f'{slug}.html'), 'w', encoding='utf-8') as f:
            f.write(html)

    with open(os.path.join(BLOG_DIR, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(gen_homepage(articles))
    with open(os.path.join(BLOG_DIR, 'style.css'), 'w', encoding='utf-8') as f:
        f.write(gen_css())
    with open(os.path.join(JS_DIR, 'theme.js'), 'w', encoding='utf-8') as f:
        f.write(gen_js())
    with open(os.path.join(BLOG_DIR, 'favicon.svg'), 'w', encoding='utf-8') as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><text y=".9em" font-size="90">\U0001F4DD</text></svg>')
    print(f'\nDone! {len(articles)} articles in {len(CONFIG["CATEGORIES"])} categories.')
    print('Open index.html to view.')

build()