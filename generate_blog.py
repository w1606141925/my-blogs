import os, re, html as h, json, markdown

BLOG_DIR = r'D:\WorkSpace\github\my-blogs'
CONTENT_DIR = os.path.join(BLOG_DIR, 'blogs')
ARTICLES_DIR = os.path.join(BLOG_DIR, 'articles')
JS_DIR = os.path.join(BLOG_DIR, 'js')


def get_cat(fn):
    for cat, files in CAT_MAP.items():
        if fn in files: return cat
    return '\u5176\u4ed6'

def slugify(text):
    text = text.replace('.md', '')
    text = re.sub(r'[^\w\u4e00-\u9fff]+', '-', text)
    return text.strip('-')

def md2html(md):
    m = markdown.Markdown(extensions=['toc', 'fenced_code', 'codehilite', 'tables', 'nl2br'])
    html = m.convert(md)
    toc = m.toc if hasattr(m, 'toc') else ''
    return html, toc

def gen_article(fn, md, cat):
    hc, toc = md2html(md)
    slug = slugify(fn)
    title = fn.replace('.md', '')
    dt = ADATES.get(fn, '2025-01-01')
    icon = AICONS.get(fn, '\U0001F4C4')
    color = CAT_COLORS.get(cat, '#666')
    ci = CAT_ICONS.get(cat, '\U0001F4C2')
    summ = ASUMM.get(fn, title)
    bt = BLOG_TITLE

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
<main class="article-page-layout">
<aside class="article-sidebar">
<div class="sidebar-inner">
<div class="toc-title">目录</div>
{toc}
</div>
</aside>
<div class="article-main">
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
</div>
</main>
<footer class="site-footer"><p>\u00A9 2025 {bt} \u00B7 Built with \u2764\uFE0F</p></footer>
</div>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

def gen_homepage(articles):
    cat_tabs = ''
    cat_sections = ''
    bt = BLOG_TITLE

    for cat in CATEGORIES:
        cat_arts = [a for a in articles if a['cat'] == cat]
        if not cat_arts: continue
        color = CAT_COLORS.get(cat, '#666')
        ci = CAT_ICONS.get(cat, '\U0001F4C2')
        cs = slugify(cat)

        cat_tabs += f'<a href="#cat-{cs}" class="cat-tab" style="--cat-color:{color}"><span class="cat-tab-icon">{ci}</span><span class="cat-tab-name">{cat}</span><span class="cat-tab-count">{len(cat_arts)}</span></a>'
        cat_sections += f'<section class="category-section" id="cat-{cs}"><div class="section-header"><h2 class="section-title"><span class="section-icon" style="color:{color}">{ci}</span>{cat}</h2><span class="section-count">{len(cat_arts)} \u7bc7\u6587\u7ae0</span></div><div class="article-grid">'

        for a in cat_arts:
            fn = a['fn']
            name = fn.replace('.md', '')
            sl = slugify(fn)
            dt = a['date']
            ai = AICONS.get(fn, '\U0001F4C4')
            summ = ASUMM.get(fn, '')
            cat_sections += f'<a href="/my-blogs/articles/{sl}.html" class="article-card" style="--accent:{color}"><div class="card-icon">{ai}</div><div class="card-content"><h3 class="card-title">{h.escape(name)}</h3><p class="card-summary">{h.escape(summ)}</p><div class="card-footer"><span class="card-date">\U0001F4C5 {dt}</span><span class="card-cat-tag" style="background:{color}20;color:{color}">{ci} {cat}</span></div></div></a>'

        cat_sections += '</div></section>'

    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{bt} - {BLOG_SUBTITLE}</title>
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
<p class="hero-desc">{BLOG_SUBTITLE}</p>
<div class="hero-stats">
<div class="stat-item"><span class="stat-num">{len(articles)}</span><span class="stat-label">\u6587\u7ae0</span></div>
<div class="stat-item"><span class="stat-num">{len(CATEGORIES)}</span><span class="stat-label">\u5206\u7c7b</span></div>
</div>
<div class="hero-tags">
<span class="hero-tag" style="--tag-color:#4A90D9">{CAT_ICONS['\u6570\u636e\u5e93\u6280\u672f']} \u6570\u636e\u5e93</span>
<span class="hero-tag" style="--tag-color:#E67E22">{CAT_ICONS['\u8fd0\u7ef4\u90e8\u7f72']} \u8fd0\u7ef4</span>
<span class="hero-tag" style="--tag-color:#27AE60">{CAT_ICONS['\u9879\u76ee\u5b9e\u6218']} \u9879\u76ee</span>
<span class="hero-tag" style="--tag-color:#8E44AD">{CAT_ICONS['\u7f16\u7a0b\u968f\u7b14']} \u968f\u7b14</span>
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
    return CSS_STRING

def gen_js():
    return JS_STRING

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
        dt = ADATES.get(fn, '2025-01-01')
        articles.append({'fn': fn, 'md': md, 'cat': cat, 'date': dt})
        print(f"  {AICONS.get(fn, '?')} {fn}")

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
    print(f'\nDone! {len(articles)} articles in {len(CATEGORIES)} categories.')
    print('Open index.html to view.')



CATEGORIES = ["\u6570\u636e\u5e93\u6280\u672f", "\u8fd0\u7ef4\u90e8\u7f72", "\u9879\u76ee\u5b9e\u6218", "\u7f16\u7a0b\u968f\u7b14"]
CAT_ICONS = {"\u6570\u636e\u5e93\u6280\u672f": "\U0001F5C4\uFE0F", "\u8fd0\u7ef4\u90e8\u7f72": "\U0001F680", "\u9879\u76ee\u5b9e\u6218": "\U0001F4BB", "\u7f16\u7a0b\u968f\u7b14": "\U0001F4DD"}
CAT_COLORS = {"\u6570\u636e\u5e93\u6280\u672f": "#4A90D9", "\u8fd0\u7ef4\u90e8\u7f72": "#E67E22", "\u9879\u76ee\u5b9e\u6218": "#27AE60", "\u7f16\u7a0b\u968f\u7b14": "#8E44AD"}
CAT_MAP = {
    "\u6570\u636e\u5e93\u6280\u672f": ["MySQL\u7b14\u8bb0.md", "Redis\u7b14\u8bb0-\u6559\u5b66\u7248.md", "MQ\u7b14\u8bb0.md"],
    "\u8fd0\u7ef4\u90e8\u7f72": ["Linux\u547d\u4ee4\u6559\u5b66\u7b14\u8bb0.md", "\u96c6\u7fa4\u90e8\u7f72MongoDB\u548cKafka.md"],
    "\u9879\u76ee\u5b9e\u6218": ["Personal project.md", "Study project.md"],
    "\u7f16\u7a0b\u968f\u7b14": ["\u6280\u672f\u95ee\u9898\u8bb0\u5f55.md", "\u529f\u80fd\u8bb0\u5f55.md", "\u4e2a\u4eba\u7b14\u8bb0\u8bb0\u5f55.md"],
}
AICONS = {
    "MySQL\u7b14\u8bb0.md": "\U0001F42C", "Redis\u7b14\u8bb0-\u6559\u5b66\u7248.md": "\U0001F534", "MQ\u7b14\u8bb0.md": "\U0001F4E8",
    "Linux\u547d\u4ee4\u6559\u5b66\u7b14\u8bb0.md": "\U0001F427", "\u96c6\u7fa4\u90e8\u7f72MongoDB\u548cKafka.md": "\U0001F4CA",
    "Personal project.md": "\U0001F527", "Study project.md": "\U0001F4DA",
    "\u6280\u672f\u95ee\u9898\u8bb0\u5f55.md": "\U0001F50D", "\u529f\u80fd\u8bb0\u5f55.md": "\u2699\uFE0F", "\u4e2a\u4eba\u7b14\u8bb0\u8bb0\u5f55.md": "\U0001F4D3",
}
ASUMM = {
    "MySQL\u7b14\u8bb0.md": "MySQL + Spring Boot \u96c6\u6210\u6559\u7a0b\uff0c\u6db5\u76d6JPA\u548cMyBatis-Plus\u5b9e\u6218\u7528\u6cd5",
    "Redis\u7b14\u8bb0-\u6559\u5b66\u7248.md": "Redis + Spring Boot \u96c6\u6210\u6307\u5357\uff0c\u7f13\u5b58\u3001\u5206\u5e03\u5f0f\u9501\u3001\u96c6\u7fa4\u7b49\u6838\u5fc3\u7528\u6cd5",
    "MQ\u7b14\u8bb0.md": "RabbitMQ\u4e0eKafka\u6d88\u606f\u961f\u5217\u96c6\u6210\u6559\u7a0b\uff0c\u5f02\u6b65\u89e3\u8026\u4e0e\u4e8b\u4ef6\u9a71\u52a8\u5b9e\u6218",
    "Linux\u547d\u4ee4\u6559\u5b66\u7b14\u8bb0.md": "Linux\u5e38\u7528\u547d\u4ee4\u4f53\u7cfb\u5168\u8986\u76d6\uff0c\u4ece\u5165\u95e8\u5230\u8fd0\u7ef4\u5b9e\u6218\u7684\u7cfb\u7edf\u5316\u7b14\u8bb0",
    "\u96c6\u7fa4\u90e8\u7f72MongoDB\u548cKafka.md": "Docker\u73af\u5883\u4e0b\u4e09\u53f0\u670d\u52a1\u5668\u96c6\u7fa4\u90e8\u7f72MongoDB\u4e0eKafka\u5b8c\u6574\u6b65\u9aa4",
    "Personal project.md": "\u5938\u514b\u81ea\u52a8\u8f6c\u5b58\u3001\u5bfc\u822a\u9875\u3001\u5b9d\u5854\u9762\u677f\u7b49\u4e2a\u4eba\u9879\u76ee\u642d\u5efa\u8bb0\u5f55",
    "Study project.md": "\u642d\u5efa\u5b9d\u5854\u9762\u677f\u3001Alist\u7b49\u5e38\u7528\u670d\u52a1\u7684\u5b8c\u6574\u6559\u7a0b",
    "\u6280\u672f\u95ee\u9898\u8bb0\u5f55.md": "\u65e5\u5e38\u5f00\u53d1\u4e0e\u8fd0\u7ef4\u4e2d\u9047\u5230\u7684\u6280\u672f\u95ee\u9898\u53ca\u89e3\u51b3\u65b9\u6848\u5f52\u6863",
    "\u529f\u80fd\u8bb0\u5f55.md": "\u6587\u4ef6\u538b\u7f29\u3001\u65e5\u671f\u8ba1\u7b97\u7b49\u5b9e\u7528\u529f\u80fd\u4ee3\u7801\u7247\u6bb5\u8bb0\u5f55",
    "\u4e2a\u4eba\u7b14\u8bb0\u8bb0\u5f55.md": "\u4e34\u65f6root\u3001Bug\u4fee\u590d\u8fc7\u7a0b\u3001\u5b9e\u7528\u5de5\u5177\u7b49\u4e2a\u4eba\u6280\u672f\u6742\u8bb0",
}
ADATES = {
    "MySQL\u7b14\u8bb0.md": "2025-06-01", "Redis\u7b14\u8bb0-\u6559\u5b66\u7248.md": "2025-05-15", "MQ\u7b14\u8bb0.md": "2025-05-20",
    "Linux\u547d\u4ee4\u6559\u5b66\u7b14\u8bb0.md": "2025-04-10", "\u96c6\u7fa4\u90e8\u7f72MongoDB\u548cKafka.md": "2025-04-25",
    "Personal project.md": "2025-03-01", "Study project.md": "2025-03-15",
    "\u6280\u672f\u95ee\u9898\u8bb0\u5f55.md": "2025-06-05", "\u529f\u80fd\u8bb0\u5f55.md": "2025-05-01", "\u4e2a\u4eba\u7b14\u8bb0\u8bb0\u5f55.md": "2025-04-01",
}
BLOG_TITLE = "AnRan\u7684\u535a\u5ba2"
BLOG_SUBTITLE = "\u8bb0\u5f55\u6280\u672f\u6210\u957f\uff0c\u5206\u4eab\u77e5\u8bc6\u70b9\u6ef4"

CSS_STRING = """/* Variables */
:root{--bg:#f5f6fa;--bg2:#fff;--card:#fff;--text:#1a1a2e;--text2:#4a4a6a;--text3:#8888a0;--border:#e8e8f0;--accent:#4A90D9;--accent2:#e8f0fe;--h1:#4A90D9;--h2:#8E44AD;--shadow:0 1px 3px rgba(0,0,0,0.06);--shadow2:0 4px 20px rgba(0,0,0,0.08);--shadow3:0 8px 40px rgba(0,0,0,0.1);--r1:8px;--r2:12px;--r3:20px;--t:0.3s cubic-bezier(0.4,0,0.2,1)}
[data-theme="dark"]{--bg:#0f0f1a;--bg2:#1a1a2e;--card:#1e1e36;--text:#e8e8f0;--text2:#b0b0c8;--text3:#6a6a8a;--border:#2a2a4a;--accent:#6AB0FF;--accent2:#1a2a4a;--h1:#6AB0FF;--h2:#b080e0;--shadow:0 1px 3px rgba(0,0,0,0.3);--shadow2:0 4px 20px rgba(0,0,0,0.4);--shadow3:0 8px 40px rgba(0,0,0,0.5)}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif;background:var(--bg);color:var(--text);line-height:1.7;transition:background var(--t),color var(--t)}
.top-nav{position:sticky;top:0;z-index:100;border-bottom:1px solid var(--border);backdrop-filter:blur(12px);background:rgba(255,255,255,0.8)}
[data-theme="dark"] .top-nav{background:rgba(26,26,46,0.9)}
.nav-inner{max-width:1100px;margin:0 auto;padding:0 24px;height:60px;display:flex;align-items:center;justify-content:space-between}
.nav-logo{font-size:20px;font-weight:700;color:var(--text)!important;background:linear-gradient(135deg,var(--h1),var(--h2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.nav-links a{color:var(--text2);font-size:14px;font-weight:500;padding:6px 12px;border-radius:var(--r1);transition:all var(--t)}
.nav-links a:hover{color:var(--accent);background:var(--accent2)}
.theme-toggle{background:var(--bg);border:1px solid var(--border);border-radius:50%;width:36px;height:36px;font-size:18px;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:all var(--t)}
.theme-toggle:hover{transform:rotate(20deg)}
.hero-section{position:relative;overflow:hidden;padding:80px 24px 60px;text-align:center}
.hero-bg{position:absolute;inset:0;background:linear-gradient(135deg,var(--h1),var(--h2));opacity:0.05;z-index:0}
.hero-content{position:relative;z-index:1;max-width:600px;margin:0 auto}
.hero-avatar-wrapper{margin-bottom:24px;animation:float 3s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.hero-avatar{width:100px;height:100px;border-radius:30% 70% 70% 30%/30% 30% 70% 70%;background:linear-gradient(135deg,var(--h1),var(--h2));display:inline-flex;align-items:center;justify-content:center;font-size:48px;box-shadow:0 15px 30px rgba(74,144,217,0.3);transition:all var(--t)}
.hero-avatar:hover{transform:scale(1.05);border-radius:50%}
.hero-title{font-size:42px;font-weight:800;margin-bottom:12px;letter-spacing:-1px;background:linear-gradient(135deg,var(--h1),var(--h2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hero-desc{font-size:18px;color:var(--text2);margin-bottom:32px}
.hero-stats{display:flex;justify-content:center;gap:40px;margin-bottom:28px}
.stat-item{text-align:center}
.stat-num{display:block;font-size:32px;font-weight:800;background:linear-gradient(135deg,var(--h1),var(--h2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.stat-label{font-size:13px;color:var(--text3);font-weight:500}
.hero-tags{display:flex;justify-content:center;flex-wrap:wrap;gap:10px}
.hero-tag{display:inline-flex;align-items:center;gap:6px;padding:6px 16px;border-radius:20px;font-size:13px;font-weight:500;color:var(--tag-color);background:color-mix(in srgb,var(--tag-color) 10%,transparent);border:1px solid color-mix(in srgb,var(--tag-color) 20%,transparent)}
.hero-tag:hover{transform:translateY(-2px)}
.cat-tabs-section{padding:0 24px;max-width:1100px;margin:0 auto}
.cat-tabs{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;padding:8px 0 24px}
.cat-tab{display:flex;align-items:center;gap:8px;padding:10px 20px;border-radius:var(--r2);background:var(--card);color:var(--text)!important;border:1px solid var(--border);font-size:14px;font-weight:600;transition:all var(--t);box-shadow:var(--shadow)}
.cat-tab:hover{transform:translateY(-2px);border-color:var(--cat-color);box-shadow:0 8px 25px color-mix(in srgb,var(--cat-color) 20%,transparent)}
.cat-tab-count{font-size:12px;background:color-mix(in srgb,var(--cat-color) 15%,transparent);color:var(--cat-color);padding:1px 8px;border-radius:8px}
.articles-section{max-width:1100px;margin:0 auto;padding:0 24px 60px}
.category-section{margin-bottom:48px}
.section-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:24px;padding-bottom:12px;border-bottom:2px solid var(--border)}
.section-title{font-size:22px;font-weight:700;display:flex;align-items:center;gap:10px}
.section-icon{font-size:24px}
.section-count{font-size:13px;color:var(--text3);background:var(--bg);padding:4px 12px;border-radius:12px}
.article-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:20px}
.article-card{display:flex;gap:16px;padding:20px;background:var(--card);border-radius:var(--r2);border:1px solid var(--border);box-shadow:var(--shadow);transition:all var(--t);color:var(--text)!important;position:relative;overflow:hidden}
.article-card::before{content:"";position:absolute;left:0;top:0;width:4px;height:100%;background:var(--accent);opacity:0;transition:opacity var(--t)}
.article-card:hover{transform:translateY(-4px);box-shadow:var(--shadow3);border-color:var(--accent)}
.article-card:hover::before{opacity:1}
.card-icon{font-size:36px;flex-shrink:0;width:48px;text-align:center}
.card-content{flex:1;min-width:0}
.card-title{font-size:16px;font-weight:600;margin-bottom:8px;line-height:1.4}
.card-summary{font-size:13px;color:var(--text3);line-height:1.5;margin-bottom:12px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card-footer{display:flex;align-items:center;justify-content:space-between;gap:8px}
.card-date{font-size:12px;color:var(--text3)}
.card-cat-tag{font-size:11px;padding:2px 10px;border-radius:10px;font-weight:500}
.article-page{max-width:900px;margin:0 auto;padding:40px 24px}
.article-content-wrapper{background:var(--card);border-radius:var(--r3);border:1px solid var(--border);padding:48px;box-shadow:var(--shadow2)}
.article-header{margin-bottom:32px;padding-bottom:24px;border-bottom:1px solid var(--border)}
.article-meta-top{display:flex;align-items:center;gap:16px;margin-bottom:16px}
.article-category-badge{display:inline-flex;align-items:center;gap:4px;font-size:13px;font-weight:500;padding:4px 14px;border-radius:16px}
.article-date{font-size:13px;color:var(--text3)}
.article-title{font-size:32px;font-weight:800;line-height:1.3;letter-spacing:-0.5px}
.article-footer{display:flex;justify-content:space-between;align-items:center;margin-top:32px;padding-top:24px;border-top:1px solid var(--border)}
.back-home{font-size:14px;font-weight:500;color:var(--accent)!important}
.markdown-body{font-size:16px;line-height:1.8}
.markdown-body h1,.markdown-body h2,.markdown-body h3,.markdown-body h4{margin-top:32px;margin-bottom:16px;font-weight:700;line-height:1.4}
.markdown-body h1{font-size:28px;padding-bottom:8px;border-bottom:1px solid var(--border)}
.markdown-body h2{font-size:24px;padding-bottom:6px;border-bottom:1px solid var(--border)}
.markdown-body h3{font-size:20px}
.markdown-body p,.markdown-body ul,.markdown-body ol{margin-bottom:16px}
.markdown-body ul,.markdown-body ol{padding-left:24px}
.markdown-body li{margin-bottom:6px}
.markdown-body blockquote{margin:16px 0;padding:12px 20px;border-left:4px solid var(--accent);background:var(--bg);border-radius:0 var(--r1) var(--r1) 0;color:var(--text2)}
.markdown-body code{background:var(--bg);padding:2px 8px;border-radius:4px;font-size:14px;font-family:"JetBrains Mono","Cascadia Code","Fira Code",monospace;color:var(--accent)}
.markdown-body pre{margin:16px 0;padding:20px;border-radius:var(--r2);background:var(--bg2);border:1px solid var(--border);overflow-x:auto;font-size:14px;line-height:1.6}
.markdown-body pre code{background:none;padding:0;color:var(--text)}
.markdown-body table{width:100%;border-collapse:collapse;margin:16px 0}
.markdown-body th,.markdown-body td{padding:10px 16px;border:1px solid var(--border);text-align:left}
.markdown-body th{background:var(--bg);font-weight:600}
.markdown-body hr{border:none;height:1px;background:var(--border);margin:32px 0}
.markdown-body img{max-width:100%;border-radius:var(--r1)}
.markdown-body strong{font-weight:700}
/* TOC */
.toc-wrapper{margin-bottom:32px;padding:24px;background:var(--bg);border-radius:var(--r2);border:1px solid var(--border)}
.toc-title{font-size:16px;font-weight:700;margin-bottom:16px;color:var(--accent);display:flex;align-items:center;gap:8px}
.toc-title::after{content:"";flex:1;height:1px;background:var(--border)}
.toc-wrapper .toc ul{list-style:none;padding:0;margin:0}
.toc-wrapper .toc ul ul{padding-left:20px}
.toc-wrapper .toc li{margin-bottom:4px}
.toc-wrapper .toc a{color:var(--text2);text-decoration:none;font-size:14px;transition:all var(--t);display:inline-block;padding:2px 4px;border-radius:4px}
.toc-wrapper .toc a:hover{color:var(--accent);background:var(--accent2);transform:translateX(4px)}
.toc-wrapper .toc .toc{background:none;border:none;padding:0;margin:0}

/* Article Two-Column Layout */
.article-page-layout{max-width:1200px;margin:0 auto;padding:40px 24px;display:flex;gap:32px;align-items:flex-start}
.article-sidebar{flex:0 0 260px;position:sticky;top:80px;max-height:calc(100vh - 100px);overflow-y:auto}
.sidebar-inner{background:var(--bg);border-radius:var(--r2);border:1px solid var(--border);padding:20px}
.sidebar-inner .toc-title{font-size:15px;font-weight:700;margin-bottom:16px;color:var(--accent);display:flex;align-items:center;gap:8px}
.sidebar-inner .toc-title::after{content:"";flex:1;height:1px;background:var(--border)}
.sidebar-inner .toc ul{list-style:none;padding:0;margin:0}
.sidebar-inner .toc ul ul{padding-left:16px;margin:2px 0}
.sidebar-inner .toc li{margin-bottom:2px}
.sidebar-inner .toc a{color:var(--text2);text-decoration:none;font-size:13px;transition:all var(--t);display:block;padding:4px 8px;border-radius:4px;line-height:1.4;word-break:break-all}
.sidebar-inner .toc a:hover{color:var(--accent);background:var(--accent2)}
.sidebar-inner .toc .toc{background:none;border:none;padding:0;margin:0}
.article-main{flex:1;min-width:0}
@media(max-width:900px){.article-page-layout{flex-direction:column}.article-sidebar{flex:none;width:100%;position:static;max-height:none;overflow:visible;margin-bottom:16px}}

.site-footer{text-align:center;padding:32px 24px;border-top:1px solid var(--border);color:var(--text3);font-size:13px}
@media(max-width:768px){.hero-title{font-size:32px}.article-grid{grid-template-columns:1fr}.article-content-wrapper{padding:24px}.article-title{font-size:24px}.toc-wrapper{padding:16px}}
@media(max-width:480px){.hero-section{padding:48px 16px 40px}.hero-avatar{width:80px;height:80px;font-size:36px}.hero-stats{gap:24px}.stat-num{font-size:24px}.article-card{flex-direction:column;align-items:flex-start}.card-icon{font-size:28px}}
"""
JS_STRING = """(function(){var k=\\"anran-blog-theme\\";var t=localStorage.getItem(k)||\\"light\\";if(t===\\"dark\\"){document.documentElement.setAttribute(\\"data-theme\\",\\"dark\\")}function toggle(){var h=document.documentElement;var d=h.getAttribute(\\"data-theme\\")===\\"dark\\";var n=d?\\"light\\":\\"dark\\";h.setAttribute(\\"data-theme\\",n);localStorage.setItem(k,n);var b=document.getElementById(\\"themeToggle\\");if(b){b.textContent=d?\\"\\uD83C\\uDF19\\":\\"\\u2600\\uFE0F\\"}}document.addEventListener(\\"DOMContentLoaded\\",function(){var b=document.getElementById(\\"themeToggle\\");if(b){b.textContent=t===\\"dark\\"?\\"\\u2600\\uFE0F\\":\\"\\uD83C\\uDF19\\";b.addEventListener(\\"click\\",toggle)}})})();
"""


BLOG_DIR = r'D:\WorkSpace\github\my-blogs'
CONTENT_DIR = os.path.join(BLOG_DIR, 'blogs')
ARTICLES_DIR = os.path.join(BLOG_DIR, 'articles')
JS_DIR = os.path.join(BLOG_DIR, 'js')


def get_cat(fn):
    for cat, files in CAT_MAP.items():
        if fn in files: return cat
    return '\u5176\u4ed6'

def slugify(text):
    text = text.replace('.md', '')
    text = re.sub(r'[^\w\u4e00-\u9fff]+', '-', text)
    return text.strip('-')

def md2html(md):
    m = markdown.Markdown(extensions=['toc', 'fenced_code', 'codehilite', 'tables', 'nl2br'])
    html = m.convert(md)
    toc = m.toc if hasattr(m, 'toc') else ''
    return html, toc

def gen_article(fn, md, cat):
    hc, toc = md2html(md)
    slug = slugify(fn)
    title = fn.replace('.md', '')
    dt = ADATES.get(fn, '2025-01-01')
    icon = AICONS.get(fn, '\U0001F4C4')
    color = CAT_COLORS.get(cat, '#666')
    ci = CAT_ICONS.get(cat, '\U0001F4C2')
    summ = ASUMM.get(fn, title)
    bt = BLOG_TITLE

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
<main class="article-page-layout">
<aside class="article-sidebar">
<div class="sidebar-inner">
<div class="toc-title">目录</div>
{toc}
</div>
</aside>
<div class="article-main">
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
</div>
</main>
<footer class="site-footer"><p>\u00A9 2025 {bt} \u00B7 Built with \u2764\uFE0F</p></footer>
</div>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

def gen_homepage(articles):
    cat_tabs = ''
    cat_sections = ''
    bt = BLOG_TITLE

    for cat in CATEGORIES:
        cat_arts = [a for a in articles if a['cat'] == cat]
        if not cat_arts: continue
        color = CAT_COLORS.get(cat, '#666')
        ci = CAT_ICONS.get(cat, '\U0001F4C2')
        cs = slugify(cat)

        cat_tabs += f'<a href="#cat-{cs}" class="cat-tab" style="--cat-color:{color}"><span class="cat-tab-icon">{ci}</span><span class="cat-tab-name">{cat}</span><span class="cat-tab-count">{len(cat_arts)}</span></a>'
        cat_sections += f'<section class="category-section" id="cat-{cs}"><div class="section-header"><h2 class="section-title"><span class="section-icon" style="color:{color}">{ci}</span>{cat}</h2><span class="section-count">{len(cat_arts)} \u7bc7\u6587\u7ae0</span></div><div class="article-grid">'

        for a in cat_arts:
            fn = a['fn']
            name = fn.replace('.md', '')
            sl = slugify(fn)
            dt = a['date']
            ai = AICONS.get(fn, '\U0001F4C4')
            summ = ASUMM.get(fn, '')
            cat_sections += f'<a href="/my-blogs/articles/{sl}.html" class="article-card" style="--accent:{color}"><div class="card-icon">{ai}</div><div class="card-content"><h3 class="card-title">{h.escape(name)}</h3><p class="card-summary">{h.escape(summ)}</p><div class="card-footer"><span class="card-date">\U0001F4C5 {dt}</span><span class="card-cat-tag" style="background:{color}20;color:{color}">{ci} {cat}</span></div></div></a>'

        cat_sections += '</div></section>'

    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{bt} - {BLOG_SUBTITLE}</title>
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
<p class="hero-desc">{BLOG_SUBTITLE}</p>
<div class="hero-stats">
<div class="stat-item"><span class="stat-num">{len(articles)}</span><span class="stat-label">\u6587\u7ae0</span></div>
<div class="stat-item"><span class="stat-num">{len(CATEGORIES)}</span><span class="stat-label">\u5206\u7c7b</span></div>
</div>
<div class="hero-tags">
<span class="hero-tag" style="--tag-color:#4A90D9">{CAT_ICONS['\u6570\u636e\u5e93\u6280\u672f']} \u6570\u636e\u5e93</span>
<span class="hero-tag" style="--tag-color:#E67E22">{CAT_ICONS['\u8fd0\u7ef4\u90e8\u7f72']} \u8fd0\u7ef4</span>
<span class="hero-tag" style="--tag-color:#27AE60">{CAT_ICONS['\u9879\u76ee\u5b9e\u6218']} \u9879\u76ee</span>
<span class="hero-tag" style="--tag-color:#8E44AD">{CAT_ICONS['\u7f16\u7a0b\u968f\u7b14']} \u968f\u7b14</span>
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
    return CSS_STRING

def gen_js():
    return JS_STRING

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
        dt = ADATES.get(fn, '2025-01-01')
        articles.append({'fn': fn, 'md': md, 'cat': cat, 'date': dt})
        print(f"  {AICONS.get(fn, '?')} {fn}")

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
    print(f'\nDone! {len(articles)} articles in {len(CATEGORIES)} categories.')
    print('Open index.html to view.')

build()