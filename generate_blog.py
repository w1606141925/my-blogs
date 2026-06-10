import os, re, html as h, json, markdown

BLOG_DIR = 'D:\\WorkSpace\\github\\my-blogs'
CONTENT_DIR = os.path.join(BLOG_DIR, "blogs")
ARTICLES_DIR = os.path.join(BLOG_DIR, "articles")
JS_DIR = os.path.join(BLOG_DIR, "js")

def get_cat(fn):
    for cat, files in CAT_MAP.items():
        if fn in files: return cat
    return '其他'

def slugify(text):
    text = text.replace('.md', '')
    text = re.sub(r'[^\w一-鿿]+', '-', text)
    return text.strip('-')

def md2html(md):
    m = markdown.Markdown(extensions=['toc', 'fenced_code', 'codehilite', 'tables', 'nl2br'])
    html = m.convert(md)
    toc = m.toc if hasattr(m, 'toc') else ''
    return html, toc

def md2text(md):
    hc, _ = md2html(md)
    text = re.sub(r'<[^>]+>', ' ', hc)
    text = h.unescape(text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def get_tags(fn):
    return ARTICLE_TAGS.get(fn, [])

def music_player_html():
    return '''<section class="music-player" id="musicPlayer" aria-label="音乐播放器">
<button type="button" class="music-toggle" id="musicToggle" aria-label="打开音乐播放器" title="音乐播放器">♪</button>
<div class="music-panel" id="musicPanel" aria-hidden="true">
<div class="music-panel-header">
<div><div class="music-title">音乐播放器</div><div class="music-subtitle">WebDAV 歌单</div></div>
<button type="button" class="music-close" id="musicClose" aria-label="关闭音乐播放器">&times;</button>
</div>
<form class="music-config" id="musicConfig">
<label>WebDAV 地址<input id="musicUrl" type="url" placeholder="https://example.com/dav/music/" autocomplete="url"></label>
<div class="music-fields">
<label>用户名<input id="musicUser" type="text" autocomplete="username"></label>
<label>密码<input id="musicPass" type="password" autocomplete="current-password"></label>
</div>
<div class="music-actions">
<button type="submit" class="music-primary">读取歌单</button>
<button type="button" class="music-secondary" id="musicClear">清空配置</button>
</div>
</form>
<div class="music-status" id="musicStatus">配置仅保存在当前浏览器。WebDAV 需要开启 CORS 才能读取。</div>
<ol class="music-list" id="musicList"></ol>
<audio class="music-audio" id="musicAudio" controls preload="none"></audio>
</div>
</section>'''


def gen_article(fn, md, cat, prev_a=None, next_a=None, search_json='[]'):
    hc, toc = md2html(md)
    slug = slugify(fn)
    title = fn.replace('.md', '')
    dt = ADATES.get(fn, '2025-01-01')
    icon = AICONS.get(fn, '📄')
    color = CAT_COLORS.get(cat, '#666')
    ci = CAT_ICONS.get(cat, '📂')
    summ = ASUMM.get(fn, title)
    tags = get_tags(fn)
    tag_html = ''.join([f'<span class="article-tag">#{h.escape(t)}</span>' for t in tags])
    bt = BLOG_TITLE
    import re as _re
    plain_text = _re.sub(r'<[^>]+>', '', hc)
    char_count = len(_re.sub(r'\\s+', '', plain_text))
    read_min = max(1, round(char_count / 800))
    prev_html = ''
    next_html = ''
    if prev_a:
        p_name = prev_a['fn'].replace('.md', '')
        p_slug = slugify(prev_a['fn'])
        prev_html = f'<a href="/my-blogs/articles/{p_slug}.html" class="post-nav-link"><div class="post-nav-label">← 上一篇</div><div class="post-nav-title">{p_name}</div></a>'
    if next_a:
        n_name = next_a['fn'].replace('.md', '')
        n_slug = slugify(next_a['fn'])
        next_html = f'<a href="/my-blogs/articles/{n_slug}.html" class="post-nav-link"><div class="post-nav-label">下一篇 →</div><div class="post-nav-title">{n_name}</div></a>'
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
<button class="search-btn" id="searchBtn">🔍 <kbd>Ctrl+K</kbd></button>
<a href="/my-blogs/">🏠 首页</a>
</div>
<button class="theme-toggle" id="themeToggle">🌙</button>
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
<span class="article-date">📅 {dt}</span>
<span class="article-reading-time">🕒 {read_min} 分钟</span>
<span class="article-word-count">约 {char_count} 字</span>
</div>
<h1 class="article-title">{icon} {h.escape(title)}</h1>
<div class="article-tags">{tag_html}</div>
<div class="article-tools" aria-label="阅读工具">
<button type="button" class="article-tool-btn" id="copyPageLink" title="复制当前文章链接">🔗 复制链接</button>
<button type="button" class="article-tool-btn" id="fontDec" title="减小正文字号">A-</button>
<button type="button" class="article-tool-btn" id="fontInc" title="增大正文字号">A+</button>
<button type="button" class="article-tool-btn" id="widthToggle" title="切换阅读宽度">↔ 宽版</button>
</div>
</header>
<div class="article-body markdown-body">{hc}</div>
<div class="article-footer">
<div class="article-footer-left">{prev_html}</div>
<div class="article-footer-right">{next_html}</div>
</div>
</article>
</div>
</main>
<footer class="site-footer"><p>© 2025 {bt} · Built with ❤️</p></footer>
</div>
{music_player_html()}
<button id="back-to-top" aria-label="返回顶部">🔝</button>
<div id="searchOverlay" class="search-overlay"><div class="search-modal"><div class="search-header"><input type="text" id="searchInput" class="search-input" placeholder="搜索文章..." autofocus><button class="search-close" id="searchClose">&times;</button></div><div id="searchResults" class="search-results"></div></div></div>
<script id="searchData" type="application/json">{search_json}</script>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

def gen_homepage(articles, search_json='[]'):
    cat_tabs = ''
    cat_sections = ''
    bt = BLOG_TITLE
    all_tags = sorted({tag for a in articles for tag in a.get('tags', [])})
    tag_filters = '<button type="button" class="tag-filter is-active" data-tag="all">全部</button>\n'
    tag_filters += ''.join([f'<button type="button" class="tag-filter" data-tag="{h.escape(tag)}">#{h.escape(tag)}</button>\n' for tag in all_tags])
    for cat in CATEGORIES:
        cat_arts = [a for a in articles if a['cat'] == cat]
        if not cat_arts: continue
        color = CAT_COLORS.get(cat, '#666')
        ci = CAT_ICONS.get(cat, '📂')
        cs = slugify(cat)
        cat_tabs += f'<a href="#cat-{cs}" class="cat-tab" style="--cat-color:{color}"><span class="cat-tab-icon">{ci}</span><span>{cat}</span></a>\n'
        arts_html = ''
        for idx, a in enumerate(cat_arts):
            fn = a['fn']
            name = fn.replace('.md', '')
            sl = slugify(fn)
            dt = a['date']
            ai = AICONS.get(fn, '📄')
            summ = ASUMM.get(fn, '')
            tags = a.get('tags', [])
            tag_text = ''.join([f'|{t}|' for t in tags])
            card_tags = ''.join([f'<span class="card-tag">#{h.escape(t)}</span>' for t in tags[:3]])
            delay = (idx % 4) + 1
            arts_html += f'<a href="/my-blogs/articles/{sl}.html" class="article-card reveal reveal-delay-{delay}" data-tags="{h.escape(tag_text)}" style="--accent:{color}"><div class="article-card-icon">{ai}</div><div class="article-card-title">{name}</div><div class="article-card-summary">{h.escape(summ)}</div><div class="card-tags">{card_tags}</div><div class="article-card-meta"><span class="article-card-date">📅 {dt}</span><span class="article-card-cat">{ci} {cat}</span></div></a>\n'
        cat_sections += f'<section class="category-section reveal" id="cat-{cs}"><div class="section-header"><h2 class="section-title">{ci} {cat}</h2><span class="section-count">{len(cat_arts)}</span></div><div class="article-grid">{arts_html}</div></section>\n'
    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{bt} - {BLOG_SUBTITLE}</title>
<meta name="description" content="{bt}，{u'涵盖数据库、运维部署、项目实战、编程随笔等技术内容'}">
<link rel="stylesheet" href="/my-blogs/style.css">
<link rel="icon" href="/my-blogs/favicon.svg">
</head>
<body>
<div class="page-wrapper">
<nav class="top-nav"><div class="nav-inner">
<a href="/my-blogs/" class="nav-logo">{bt}</a>
<div class="nav-links">
<button class="search-btn" id="searchBtn">🔍 <kbd>Ctrl+K</kbd></button>
</div>
<button class="theme-toggle" id="themeToggle">🌙</button>
</div></nav>
<main>
<section class="hero-section reveal">
<div class="hero-content">
<div class="hero-avatar-wrapper"><div class="hero-avatar">🦊</div></div>
<h1 class="hero-title">{bt}</h1>
<p class="hero-desc">{BLOG_SUBTITLE}</p>
<div class="hero-stats">
<div class="stat-item"><span class="stat-num">{len(articles)}</span><span class="stat-label">文章</span></div>
<div class="stat-item"><span class="stat-num">{len(CATEGORIES)}</span><span class="stat-label">分类</span></div>
</div>
<div class="hero-tags">
<span class="hero-tag" style="--tag-color:#4A90D9">{CAT_ICONS.get('数据库技术', '')} 数据库</span>
<span class="hero-tag" style="--tag-color:#E67E22">{CAT_ICONS.get('运维部署', '')} 运维</span>
<span class="hero-tag" style="--tag-color:#27AE60">{CAT_ICONS.get('项目实战', '')} 项目</span>
<span class="hero-tag" style="--tag-color:#8E44AD">{CAT_ICONS.get('编程随笔', '')} 随笔</span>
</div>
</div>
</section>
<section class="cat-tabs-section"><div class="cat-tabs">{cat_tabs}</div></section>
<section class="tag-filter-section"><div class="tag-filter-inner">{tag_filters}</div></section>
<section class="articles-section"><div class="articles-container">{cat_sections}</div></section>
</main>
<footer class="site-footer"><p>© 2025 {bt} · 记录让技术更有温度</p></footer>
</div>
{music_player_html()}
<button id="back-to-top" aria-label="返回顶部">🔝</button>
<div id="searchOverlay" class="search-overlay"><div class="search-modal"><div class="search-header"><input type="text" id="searchInput" class="search-input" placeholder="搜索文章..." autofocus><button class="search-close" id="searchClose">&times;</button></div><div id="searchResults" class="search-results"></div></div></div>
<script id="searchData" type="application/json">{search_json}</script>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

def gen_css():
    return CSS_STRING

def gen_js():
    return JS_STRING

def gen_sitemap(articles):
    urls = [('', 'weekly')]
    for a in articles:
        urls.append((f"articles/{slugify(a['fn'])}.html", 'monthly'))
    items = []
    for path, freq in urls:
        loc = SITE_URL.rstrip('/') + ('/' + path if path else '/')
        items.append(f'''  <url>
    <loc>{h.escape(loc)}</loc>
    <changefreq>{freq}</changefreq>
  </url>''')
    return '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
''' + '\n'.join(items) + '''
</urlset>
'''

def gen_rss(articles):
    items = []
    for a in articles:
        title = a['fn'].replace('.md', '')
        slug = slugify(a['fn'])
        url = f"{SITE_URL.rstrip('/')}/articles/{slug}.html"
        summary = ASUMM.get(a['fn'], title)
        tags = ''.join([f'<category>{h.escape(t)}</category>' for t in a.get('tags', [])])
        items.append(f'''    <item>
      <title>{h.escape(title)}</title>
      <link>{h.escape(url)}</link>
      <guid>{h.escape(url)}</guid>
      <pubDate>{a['date']}</pubDate>
      <description>{h.escape(summary)}</description>
      {tags}
    </item>''')
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>{h.escape(BLOG_TITLE)}</title>
    <link>{h.escape(SITE_URL)}</link>
    <description>{h.escape(BLOG_SUBTITLE)}</description>
    <language>zh-CN</language>
{chr(10).join(items)}
  </channel>
</rss>
'''

def gen_robots():
    return f'''User-agent: *
Allow: /

Sitemap: {SITE_URL.rstrip('/')}/sitemap.xml
'''

def gen_404(search_json='[]'):
    bt = BLOG_TITLE
    return f'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>404 - 页面未找到 | {bt}</title>
<meta name="description" content="{bt}，{BLOG_SUBTITLE}">
<link rel="stylesheet" href="/my-blogs/style.css">
<link rel="icon" href="/my-blogs/favicon.svg">
</head>
<body>
<div class="page-wrapper">
<nav class="top-nav"><div class="nav-inner">
<a href="/my-blogs/" class="nav-logo">{bt}</a>
<div class="nav-links"><button class="search-btn" id="searchBtn">🔍 <kbd>Ctrl+K</kbd></button><a href="/my-blogs/">🏠 首页</a></div>
<button class="theme-toggle" id="themeToggle">🌙</button>
</div></nav>
<main class="not-found-page">
<section class="not-found-panel">
<div class="not-found-code">404</div>
<h1>页面没有找到</h1>
<p>可能是文章地址变了，也可能是链接写错了。可以直接搜索标题、技术关键词或返回首页继续浏览。</p>
<div class="not-found-actions">
<button type="button" class="primary-action" id="searchBtn404">搜索文章</button>
<a class="secondary-action" href="/my-blogs/">返回首页</a>
</div>
</section>
</main>
<footer class="site-footer"><p>© 2025 {bt} · 记录让技术更有温度</p></footer>
</div>
{music_player_html()}
<button id="back-to-top" aria-label="返回顶部">🔝</button>
<div id="searchOverlay" class="search-overlay"><div class="search-modal"><div class="search-header"><input type="text" id="searchInput" class="search-input" placeholder="搜索文章..." autofocus><button class="search-close" id="searchClose">&times;</button></div><div id="searchResults" class="search-results"></div></div></div>
<script id="searchData" type="application/json">{search_json}</script>
<script src="/my-blogs/js/theme.js"></script>
</body>
</html>'''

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
        tags = get_tags(fn)
        content_text = md2text(md)
        articles.append({'fn': fn, 'md': md, 'cat': cat, 'date': dt, 'tags': tags, 'content': content_text})
        print(f"  {AICONS.get(fn, '?')} {fn}")
    total = len(articles)
    search_index = []
    for a in articles:
        name = a['fn'].replace('.md', '')
        sl = slugify(a['fn'])
        summ = ASUMM.get(a['fn'], '')
        icon = AICONS.get(a['fn'], '📄')
        search_index.append({
            'title': name,
            'url': f'/my-blogs/articles/{sl}.html',
            'summary': summ,
            'category': a['cat'],
            'date': a['date'],
            'icon': icon,
            'tags': a.get('tags', []),
            'content': a.get('content', '')[:6000]
        })
    search_json = json.dumps(search_index, ensure_ascii=False)
    for idx, a in enumerate(articles):
        slug = slugify(a['fn'])
        prev_a = articles[idx - 1] if idx > 0 else None
        next_a = articles[idx + 1] if idx < total - 1 else None
        html = gen_article(a['fn'], a['md'], a['cat'], prev_a, next_a, search_json)
        with open(os.path.join(ARTICLES_DIR, f'{slug}.html'), 'w', encoding='utf-8') as f:
            f.write(html)
    with open(os.path.join(BLOG_DIR, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(gen_homepage(articles, search_json))
    with open(os.path.join(BLOG_DIR, '404.html'), 'w', encoding='utf-8') as f:
        f.write(gen_404(search_json))
    with open(os.path.join(BLOG_DIR, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(gen_sitemap(articles))
    with open(os.path.join(BLOG_DIR, 'rss.xml'), 'w', encoding='utf-8') as f:
        f.write(gen_rss(articles))
    with open(os.path.join(BLOG_DIR, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(gen_robots())
    with open(os.path.join(BLOG_DIR, 'style.css'), 'w', encoding='utf-8') as f:
        f.write(gen_css())
    with open(os.path.join(JS_DIR, 'theme.js'), 'w', encoding='utf-8') as f:
        f.write(gen_js())
    with open(os.path.join(BLOG_DIR, 'favicon.svg'), 'w', encoding='utf-8') as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><text y=".9em" font-size="90">📝</text></svg>')
    print(f'\\nDone! {len(articles)} articles in {len(CATEGORIES)} categories.')
    print('Open index.html to view.')

CATEGORIES = ["数据库技术", "运维部署", "项目实战", "编程随笔"]
CAT_ICONS = {"数据库技术": "🗄️", "运维部署": "🚀", "项目实战": "💻", "编程随笔": "📝"}
CAT_COLORS = {"数据库技术": "#4A90D9", "运维部署": "#E67E22", "项目实战": "#27AE60", "编程随笔": "#8E44AD"}
CAT_MAP = {
    "数据库技术": ["MySQL笔记.md", "Redis笔记-教学版.md", "MQ笔记.md"],
    "运维部署": ["Linux命令教学笔记.md", "集群部署MongoDB和Kafka.md"],
    "项目实战": ["Personal project.md", "Study project.md"],
    "编程随笔": ["技术问题记录.md", "功能记录.md", "个人笔记记录.md"],
}
AICONS = {
    "MySQL笔记.md": "🐬", "Redis笔记-教学版.md": "🔴", "MQ笔记.md": "📨",
    "Linux命令教学笔记.md": "🐧", "集群部署MongoDB和Kafka.md": "📊",
    "Personal project.md": "🔧", "Study project.md": "📚",
    "技术问题记录.md": "🔍", "功能记录.md": "⚙️", "个人笔记记录.md": "📓",
}
ASUMM = {
    "MySQL笔记.md": "MySQL + Spring Boot 集成教程，涵盖JPA和MyBatis-Plus实战用法",
    "Redis笔记-教学版.md": "Redis + Spring Boot 集成指南，缓存、分布式锁、集群等核心用法",
    "MQ笔记.md": "RabbitMQ与Kafka消息队列集成教程，异步解耦与事件驱动实战",
    "Linux命令教学笔记.md": "Linux常用命令体系全覆盖，从入门到运维实战的系统化笔记",
    "集群部署MongoDB和Kafka.md": "Docker环境下三台服务器集群部署MongoDB与Kafka完整步骤",
    "Personal project.md": "夸克自动转存、导航页、宝塔面板等个人项目搭建记录",
    "Study project.md": "搭建宝塔面板、Alist等常用服务的完整教程",
    "技术问题记录.md": "日常开发与运维中遇到的技术问题及解决方案归档",
    "功能记录.md": "文件压缩、日期计算等实用功能代码片段记录",
    "个人笔记记录.md": "临时root、Bug修复过程、实用工具等个人技术杂记",
}
ADATES = {
    "MySQL笔记.md": "2025-06-01", "Redis笔记-教学版.md": "2025-05-15", "MQ笔记.md": "2025-05-20",
    "Linux命令教学笔记.md": "2025-04-10", "集群部署MongoDB和Kafka.md": "2025-04-25",
    "Personal project.md": "2025-03-01", "Study project.md": "2025-03-15",
    "技术问题记录.md": "2025-06-05", "功能记录.md": "2025-05-01", "个人笔记记录.md": "2025-04-01",
}
BLOG_TITLE = "AnRan的博客"
BLOG_SUBTITLE = "记录技术成长，分享知识点滴"
SITE_URL = "https://cmhen.github.io/my-blogs"
ARTICLE_TAGS = {
    "MySQL笔记.md": ["MySQL", "Spring Boot", "JPA", "MyBatis"],
    "Redis笔记-教学版.md": ["Redis", "Spring Boot", "缓存", "分布式锁"],
    "MQ笔记.md": ["RabbitMQ", "Kafka", "消息队列", "事件驱动"],
    "Linux命令教学笔记.md": ["Linux", "命令行", "运维"],
    "集群部署MongoDB和Kafka.md": ["Docker", "MongoDB", "Kafka", "集群部署"],
    "Personal project.md": ["个人项目", "自动化", "导航页", "宝塔面板"],
    "Study project.md": ["学习项目", "宝塔面板", "Alist", "部署"],
    "技术问题记录.md": ["故障排查", "Bug", "开发记录"],
    "功能记录.md": ["代码片段", "工具函数", "实用功能"],
    "个人笔记记录.md": ["个人笔记", "工具", "经验记录"],
}

CSS_STRING = """
/* ============================================================
   AnRan's Blog - Redesigned (2026)
   ============================================================ */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap');

:root {
  --accent: #6366f1;
  --accent-hover: #4f46e5;
  --accent-light: #eef2ff;
  --accent-gradient: linear-gradient(135deg, #6366f1, #8b5cf6);
  --bg: #f8f9fc;
  --bg2: #ffffff;
  --card: #ffffff;
  --card-hover: #f8faff;
  --text: #0f172a;
  --text2: #334155;
  --text3: #64748b;
  --text-inv: #ffffff;
  --border: #e2e8f0;
  --border-light: #f1f5f9;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.04);
  --shadow: 0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
  --shadow-md: 0 4px 12px rgba(0,0,0,0.06);
  --shadow-lg: 0 8px 32px rgba(0,0,0,0.08);
  --shadow-xl: 0 16px 48px rgba(0,0,0,0.10);
  --r-sm: 6px; --r: 10px; --r-lg: 16px; --r-xl: 20px;
  --nav-h: 56px; --content-w: 1100px; --side-w: 240px;
  --t: 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  --t-fast: 0.15s cubic-bezier(0.4, 0, 0.2, 1);
}

[data-theme="dark"] {
  --accent: #818cf8;
  --accent-hover: #6366f1;
  --accent-light: #1e1b4b;
  --bg: #0b0d12;
  --bg2: #131620;
  --card: #181b28;
  --card-hover: #1e2235;
  --text: #f1f5f9;
  --text2: #cbd5e1;
  --text3: #64748b;
  --text-inv: #0f172a;
  --border: #1e2235;
  --border-light: #1a1e2f;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.2);
  --shadow: 0 1px 3px rgba(0,0,0,0.3);
  --shadow-md: 0 4px 12px rgba(0,0,0,0.3);
  --shadow-lg: 0 8px 32px rgba(0,0,0,0.35);
  --shadow-xl: 0 16px 48px rgba(0,0,0,0.4);
  --accent-gradient: linear-gradient(135deg, #818cf8, #a78bfa);
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; font-size: 16px; }
body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  background: var(--bg); color: var(--text);
  line-height: 1.7; -webkit-font-smoothing: antialiased;
  transition: background var(--t), color var(--t); overflow-x: hidden;
}
a { color: var(--accent); text-decoration: none; transition: color var(--t-fast); }
a:hover { color: var(--accent-hover); }
img { max-width: 100%; height: auto; }
code, pre { font-family: 'JetBrains Mono', monospace; }
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--text3); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: var(--text2); }

#reading-progress {
  position: fixed; top: 0; left: 0; z-index: 9999;
  width: 0%; height: 3px;
  background: var(--accent-gradient);
  transition: width 0.1s linear;
}

.page-wrapper { min-height: 100vh; display: flex; flex-direction: column; }

.top-nav {
  position: sticky; top: 0; z-index: 1000;
  height: var(--nav-h);
  background: color-mix(in srgb, var(--bg2) 92%, transparent);
  backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
  transition: background var(--t), border-color var(--t);
}
.nav-inner {
  max-width: var(--content-w); margin: 0 auto; height: 100%;
  display: flex; align-items: center; padding: 0 24px; gap: 16px;
}
.nav-logo {
  font-size: 18px; font-weight: 800;
  background: var(--accent-gradient); -webkit-background-clip: text;
  -webkit-text-fill-color: transparent; background-clip: text;
  letter-spacing: -0.3px;
}
.nav-links { display: flex; align-items: center; gap: 8px; margin-left: auto; }
.nav-links a {
  font-size: 14px; font-weight: 500; color: var(--text2);
  padding: 6px 12px; border-radius: var(--r-sm);
  transition: all var(--t-fast);
}
.nav-links a:hover { color: var(--accent); background: var(--accent-light); }
.search-btn {
  background: none; border: 1px solid var(--border);
  color: var(--text3); font-size: 13px;
  padding: 5px 12px; border-radius: var(--r-sm);
  cursor: pointer; display: flex; align-items: center; gap: 6px;
  transition: all var(--t-fast); font-family: inherit;
}
.search-btn:hover { border-color: var(--accent); color: var(--accent); background: var(--accent-light); }
.search-btn kbd {
  font-family: inherit; font-size: 11px; padding: 1px 5px;
  background: var(--border); border-radius: 3px; color: var(--text3);
}

.theme-toggle {
  background: none; border: none; font-size: 20px; cursor: pointer;
  width: 36px; height: 36px;
  display: flex; align-items: center; justify-content: center;
  border-radius: var(--r-sm); transition: all var(--t-fast); color: var(--text2);
}
.theme-toggle:hover { background: var(--accent-light); color: var(--accent); }

.hero-section {
  position: relative; padding: 64px 24px 56px; text-align: center; overflow: hidden;
}
.hero-section::before {
  content: ''; position: absolute; inset: 0;
  background: radial-gradient(ellipse at 50% 0%, var(--accent-light) 0%, transparent 70%);
  pointer-events: none;
}
.hero-content { position: relative; z-index: 1; max-width: 640px; margin: 0 auto; }
.hero-avatar { width: 80px; height: 80px; margin: 0 auto; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 40px; background: var(--accent-gradient); box-shadow: 0 4px 20px color-mix(in srgb, var(--accent) 30%, transparent); transition: transform var(--t); }
.hero-avatar:hover { transform: scale(1.05); }
.hero-title { font-size: clamp(28px, 5vw, 42px); font-weight: 800; letter-spacing: -0.5px; margin-bottom: 8px; background: var(--accent-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.hero-desc { font-size: 16px; color: var(--text2); margin-bottom: 24px; line-height: 1.6; }
.hero-stats { display: flex; gap: 24px; justify-content: center; margin-bottom: 20px; }
.stat-item { display: flex; flex-direction: column; align-items: center; }
.stat-num { font-size: 24px; font-weight: 700; color: var(--text); }
.stat-label { font-size: 13px; font-weight: 500; color: var(--text3); margin-top: 2px; }
.hero-tags { display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; }
.hero-tag { display: inline-flex; align-items: center; gap: 4px; padding: 4px 12px; border-radius: 999px; font-size: 13px; font-weight: 500; background: var(--accent-light); color: var(--accent); transition: all var(--t-fast); }
.hero-tag:hover { transform: translateY(-1px); box-shadow: 0 2px 8px color-mix(in srgb, var(--accent) 20%, transparent); }

.cat-tabs-section { position: sticky; top: var(--nav-h); z-index: 100; background: color-mix(in srgb, var(--bg) 96%, transparent); backdrop-filter: blur(8px); border-bottom: 1px solid var(--border); transition: background var(--t); }
.cat-tabs { max-width: var(--content-w); margin: 0 auto; display: flex; gap: 4px; padding: 8px 24px; overflow-x: auto; scrollbar-width: none; }
.cat-tabs::-webkit-scrollbar { display: none; }
.cat-tab { flex-shrink: 0; display: flex; align-items: center; gap: 6px; padding: 6px 14px; border-radius: var(--r-sm); font-size: 13px; font-weight: 500; color: var(--text2); background: transparent; border: 1px solid transparent; transition: all var(--t-fast); cursor: pointer; }
.cat-tab:hover { color: var(--accent); background: var(--accent-light); border-color: color-mix(in srgb, var(--accent) 15%, transparent); }
.tag-filter-section { background: var(--bg); border-bottom: 1px solid var(--border-light); }
.tag-filter-inner { max-width: var(--content-w); margin: 0 auto; display: flex; gap: 8px; padding: 12px 24px; overflow-x: auto; scrollbar-width: none; }
.tag-filter-inner::-webkit-scrollbar { display: none; }
.tag-filter {
  flex-shrink: 0; border: 1px solid var(--border); background: var(--card);
  color: var(--text2); border-radius: 999px; padding: 5px 12px;
  font-size: 13px; font-family: inherit; font-weight: 600; cursor: pointer;
  transition: all var(--t-fast);
}
.tag-filter:hover, .tag-filter.is-active { border-color: var(--accent); background: var(--accent-light); color: var(--accent); }

.articles-container { max-width: var(--content-w); margin: 0 auto; padding: 32px 24px 64px; }
.section-header { display: flex; align-items: center; gap: 12px; margin-bottom: 20px; }
.section-title { font-size: 20px; font-weight: 700; color: var(--text); letter-spacing: -0.3px; }
.section-count { font-size: 13px; font-weight: 500; color: var(--text3); background: var(--border-light); padding: 2px 10px; border-radius: 999px; }
.category-section { margin-bottom: 40px; }
.article-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 16px; }
.article-card { display: flex; flex-direction: column; padding: 20px; background: var(--card); border: 1px solid var(--border); border-radius: var(--r); color: var(--text); transition: all var(--t); cursor: pointer; position: relative; overflow: hidden; }
.article-card.is-hidden { display: none; }
.article-card::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; background: var(--accent-gradient); opacity: 0; transition: opacity var(--t); }
.article-card:hover { transform: translateY(-2px); border-color: var(--accent); box-shadow: var(--shadow-md); color: var(--text); }
.article-card:hover::before { opacity: 1; }
.article-card-icon { font-size: 28px; margin-bottom: 10px; }
.article-card-title { font-size: 16px; font-weight: 600; line-height: 1.4; margin-bottom: 6px; transition: color var(--t-fast); }
.article-card:hover .article-card-title { color: var(--accent); }
.article-card-summary { font-size: 13px; color: var(--text3); line-height: 1.5; margin-bottom: 12px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card-tags { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 12px; }
.card-tag { font-size: 11px; font-weight: 600; color: var(--accent); background: var(--accent-light); border-radius: 999px; padding: 2px 8px; }
.article-card-meta { display: flex; align-items: center; gap: 8px; margin-top: auto; font-size: 12px; color: var(--text3); }
.article-card-date { display: flex; align-items: center; gap: 4px; }
.article-card-cat { display: flex; align-items: center; gap: 4px; padding: 1px 8px; border-radius: 999px; font-size: 11px; font-weight: 500; background: var(--accent-light); color: var(--accent); }

.article-page-layout { display: flex; gap: 32px; max-width: var(--content-w); margin: 0 auto; padding: 32px 24px 64px; flex: 1; }
.article-sidebar { flex: 0 0 var(--side-w); width: var(--side-w); position: relative; }
.sidebar-inner { position: sticky; top: calc(var(--nav-h) + 24px); max-height: calc(100vh - var(--nav-h) - 48px); overflow-y: auto; scrollbar-width: thin; }
.toc-title { font-size: 13px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; color: var(--text3); margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1px solid var(--border); }
.sidebar-inner .toc { list-style: none; }
.sidebar-inner .toc ul { list-style: none; padding-left: 16px; }
.sidebar-inner .toc a { display: block; padding: 5px 10px; font-size: 13px; line-height: 1.4; color: var(--text3); border-radius: var(--r-sm); transition: all var(--t-fast); border-left: 2px solid transparent; }
.sidebar-inner .toc a:hover { color: var(--accent); background: var(--accent-light); }
.sidebar-inner .toc a.active { color: var(--accent); border-left-color: var(--accent); background: var(--accent-light); font-weight: 500; }
.article-main { flex: 1; min-width: 0; }
.article-content-wrapper { background: var(--card); border: 1px solid var(--border); border-radius: var(--r-lg); padding: 40px; }
.article-header { margin-bottom: 32px; padding-bottom: 24px; border-bottom: 1px solid var(--border-light); }
.article-meta-top { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; flex-wrap: wrap; }
.article-category-badge { display: inline-flex; align-items: center; gap: 4px; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 500; }
.article-date { font-size: 13px; color: var(--text3); display: flex; align-items: center; gap: 4px; }
.article-reading-time { font-size: 13px; color: var(--text3); display: flex; align-items: center; gap: 4px; }
.article-word-count { font-size: 13px; color: var(--text3); display: flex; align-items: center; gap: 4px; }
.article-title { font-size: clamp(24px, 3.5vw, 34px); font-weight: 800; line-height: 1.25; letter-spacing: -0.4px; color: var(--text); }
.article-tags { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 14px; }
.article-tag { font-size: 12px; font-weight: 700; color: var(--accent); background: var(--accent-light); border-radius: 999px; padding: 3px 9px; }
.article-tools { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-top: 18px; }
.article-tool-btn {
  border: 1px solid var(--border); background: var(--bg); color: var(--text2);
  border-radius: var(--r-sm); padding: 7px 10px; min-height: 34px;
  font-size: 13px; font-family: inherit; font-weight: 600; cursor: pointer;
  transition: all var(--t-fast);
}
.article-tool-btn:hover { border-color: var(--accent); background: var(--accent-light); color: var(--accent); transform: translateY(-1px); }
.article-tool-btn.is-done { background: var(--accent); color: var(--text-inv); border-color: var(--accent); }

.markdown-body { font-size: 16px; line-height: 1.8; color: var(--text2); }
[data-font-scale="-1"] .markdown-body { font-size: 15px; }
[data-font-scale="1"] .markdown-body { font-size: 17px; }
[data-font-scale="2"] .markdown-body { font-size: 18px; }
[data-reader-width="wide"] .article-page-layout { max-width: 1280px; }
[data-reader-width="wide"] .article-content-wrapper { padding-left: 56px; padding-right: 56px; }
.markdown-body h1, .markdown-body h2, .markdown-body h3, .markdown-body h4 { color: var(--text); font-weight: 700; margin-top: 1.8em; margin-bottom: 0.6em; letter-spacing: -0.3px; scroll-margin-top: calc(var(--nav-h) + 16px); }
.markdown-body h1 { font-size: 28px; }
.markdown-body h2 { font-size: 22px; border-bottom: 1px solid var(--border-light); padding-bottom: 8px; }
.markdown-body h3 { font-size: 18px; }
.markdown-body h4 { font-size: 16px; }
.markdown-body p { margin-bottom: 1em; }
.markdown-body code { font-size: 13px; padding: 2px 6px; background: var(--accent-light); border-radius: 4px; color: var(--accent); }
.markdown-body pre { background: var(--bg2); border: 1px solid var(--border); border-radius: var(--r); padding: 16px 20px; overflow-x: auto; margin: 1.2em 0; font-size: 13px; line-height: 1.6; }
.markdown-body pre code { background: none; padding: 0; color: inherit; }
.code-block-wrap { position: relative; margin: 1.2em 0; }
.code-block-wrap .markdown-body pre, .markdown-body .code-block-wrap pre { margin: 0; padding-top: 42px; }
.copy-code-btn {
  position: absolute; top: 8px; right: 8px; z-index: 2;
  border: 1px solid var(--border); background: var(--card); color: var(--text3);
  border-radius: var(--r-sm); padding: 4px 8px;
  font-size: 12px; font-family: inherit; cursor: pointer;
  transition: all var(--t-fast);
}
.copy-code-btn:hover { border-color: var(--accent); background: var(--accent-light); color: var(--accent); }
.copy-code-btn.is-done { background: var(--accent); border-color: var(--accent); color: var(--text-inv); }
.markdown-body blockquote { border-left: 3px solid var(--accent); padding: 8px 16px; margin: 1em 0; background: var(--bg); border-radius: 0 var(--r-sm) var(--r-sm) 0; color: var(--text2); }
.markdown-body ul, .markdown-body ol { margin: 0.6em 0; padding-left: 1.5em; }
.markdown-body li { margin: 0.3em 0; }
.markdown-body table { width: 100%; border-collapse: collapse; margin: 1em 0; font-size: 14px; }
.markdown-body th, .markdown-body td { padding: 8px 14px; border: 1px solid var(--border); text-align: left; }
.markdown-body th { background: var(--bg); font-weight: 600; color: var(--text); }
.markdown-body img { border-radius: var(--r); box-shadow: var(--shadow); margin: 1em 0; }
.markdown-body hr { border: none; height: 1px; background: var(--border); margin: 2em 0; }

.article-footer { margin-top: 40px; padding-top: 24px; border-top: 1px solid var(--border-light); display: flex; justify-content: space-between; gap: 16px; }
.article-footer-left, .article-footer-right { flex: 1; max-width: 50%; }
.article-footer-right { text-align: right; }
.post-nav-link { display: block; padding: 12px 16px; border-radius: var(--r); border: 1px solid var(--border); transition: all var(--t-fast); background: var(--bg); }
.post-nav-link:hover { border-color: var(--accent); background: var(--accent-light); transform: translateY(-1px); }
.post-nav-label { font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; color: var(--text3); margin-bottom: 4px; }
.post-nav-title { font-size: 14px; font-weight: 600; color: var(--text); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.post-nav-link:hover .post-nav-title { color: var(--accent); }

.site-footer { text-align: center; padding: 32px 24px; border-top: 1px solid var(--border); color: var(--text3); font-size: 13px; margin-top: auto; }

.music-player { position: fixed; left: 24px; bottom: 24px; z-index: 1001; pointer-events: none; }
.music-toggle {
  width: 48px; height: 48px; border-radius: 50%; border: 1px solid var(--border);
  background: var(--card); color: var(--accent); box-shadow: var(--shadow-lg);
  font-size: 24px; font-weight: 800; cursor: pointer; pointer-events: auto;
  display: flex; align-items: center; justify-content: center;
  transition: all var(--t);
}
.music-toggle:hover { transform: translateY(-2px) rotate(8deg); border-color: var(--accent); background: var(--accent-light); }
.music-panel {
  position: absolute; left: 0; bottom: 60px; width: min(380px, calc(100vw - 32px));
  background: var(--card); border: 1px solid var(--border); border-radius: var(--r-lg);
  box-shadow: var(--shadow-xl); overflow: hidden; pointer-events: auto;
  opacity: 0; transform: translateY(10px) scale(0.98);
  transition: opacity var(--t), transform var(--t); visibility: hidden;
}
.music-panel.open { opacity: 1; transform: translateY(0) scale(1); visibility: visible; }
.music-panel-header { display: flex; justify-content: space-between; gap: 12px; align-items: center; padding: 14px 16px; border-bottom: 1px solid var(--border); background: var(--bg); }
.music-title { font-size: 15px; font-weight: 800; color: var(--text); }
.music-subtitle { font-size: 12px; color: var(--text3); margin-top: 2px; }
.music-close { width: 32px; height: 32px; border: 1px solid var(--border); border-radius: var(--r-sm); background: var(--card); color: var(--text3); font-size: 20px; cursor: pointer; transition: all var(--t-fast); }
.music-close:hover { border-color: var(--accent); color: var(--accent); background: var(--accent-light); }
.music-config { display: grid; gap: 10px; padding: 14px 16px; border-bottom: 1px solid var(--border-light); }
.music-config label { display: grid; gap: 5px; font-size: 12px; font-weight: 700; color: var(--text3); }
.music-config input {
  width: 100%; min-height: 36px; border: 1px solid var(--border); border-radius: var(--r-sm);
  background: var(--bg2); color: var(--text); padding: 7px 10px; font-family: inherit; outline: none;
}
.music-config input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 14%, transparent); }
.music-fields { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.music-actions { display: flex; gap: 8px; }
.music-primary, .music-secondary {
  min-height: 36px; border-radius: var(--r-sm); padding: 7px 12px; font-size: 13px;
  font-family: inherit; font-weight: 800; cursor: pointer; transition: all var(--t-fast);
}
.music-primary { border: 1px solid var(--accent); background: var(--accent); color: var(--text-inv); }
.music-secondary { border: 1px solid var(--border); background: var(--bg); color: var(--text2); }
.music-primary:hover, .music-secondary:hover { transform: translateY(-1px); box-shadow: var(--shadow-md); }
.music-status { padding: 10px 16px; color: var(--text3); font-size: 12px; line-height: 1.5; border-bottom: 1px solid var(--border-light); }
.music-list { max-height: 220px; overflow-y: auto; padding: 8px; list-style: none; }
.music-empty { padding: 18px 10px; color: var(--text3); font-size: 13px; text-align: center; }
.music-track {
  width: 100%; display: flex; align-items: center; gap: 8px; text-align: left;
  border: none; background: transparent; color: var(--text2); padding: 8px 10px;
  border-radius: var(--r-sm); font-family: inherit; cursor: pointer; transition: all var(--t-fast);
}
.music-track:hover, .music-track.is-active { background: var(--accent-light); color: var(--accent); }
.music-track-index { flex: 0 0 24px; color: var(--text3); font-size: 12px; }
.music-track-name { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 13px; font-weight: 700; }
.music-audio { width: 100%; display: block; padding: 10px 12px 14px; }

#back-to-top { position: fixed; bottom: 32px; right: 32px; z-index: 999; width: 44px; height: 44px; border-radius: 50%; background: var(--card); border: 1px solid var(--border); color: var(--text2); font-size: 18px; cursor: pointer; display: flex; align-items: center; justify-content: center; box-shadow: var(--shadow-md); transition: all var(--t); opacity: 0; transform: translateY(12px); pointer-events: none; }
#back-to-top.visible { opacity: 1; transform: translateY(0); pointer-events: auto; }
#back-to-top:hover { background: var(--accent); color: var(--text-inv); border-color: var(--accent); transform: translateY(-2px); box-shadow: var(--shadow-lg); }

.search-overlay { position: fixed; inset: 0; z-index: 9998; background: rgba(0,0,0,0.4); backdrop-filter: blur(4px); display: flex; align-items: flex-start; justify-content: center; padding-top: 15vh; opacity: 0; pointer-events: none; transition: opacity var(--t); }
.search-overlay.open { opacity: 1; pointer-events: auto; }
.search-modal { width: 100%; max-width: 560px; margin: 0 16px; background: var(--card); border: 1px solid var(--border); border-radius: var(--r-lg); box-shadow: var(--shadow-xl); overflow: hidden; transform: scale(0.95) translateY(-10px); transition: transform var(--t); }
.search-overlay.open .search-modal { transform: scale(1) translateY(0); }
.search-header { display: flex; align-items: center; gap: 10px; padding: 12px 14px; border-bottom: 1px solid var(--border); }
.search-input-wrap { display: flex; align-items: center; padding: 12px 16px; border-bottom: 1px solid var(--border); }
.search-input-wrap .search-icon { font-size: 18px; color: var(--text3); margin-right: 10px; flex-shrink: 0; }
.search-input { flex: 1; background: none; border: none; outline: none; font-size: 16px; font-family: inherit; color: var(--text); }
.search-input::placeholder { color: var(--text3); }
.search-close { width: 32px; height: 32px; border: 1px solid var(--border); background: var(--bg); color: var(--text3); border-radius: var(--r-sm); font-size: 20px; line-height: 1; cursor: pointer; transition: all var(--t-fast); }
.search-close:hover { border-color: var(--accent); background: var(--accent-light); color: var(--accent); }
.search-esc-hint { font-size: 11px; color: var(--text3); padding: 2px 6px; background: var(--bg); border-radius: 4px; border: 1px solid var(--border); }
.search-results { max-height: 360px; overflow-y: auto; padding: 8px; }
.search-result-item { display: block; padding: 10px 12px; border-radius: var(--r-sm); color: var(--text); transition: all var(--t-fast); }
.search-result-item:hover { background: var(--accent-light); color: var(--text); }
.search-result-title { font-size: 14px; font-weight: 600; margin-bottom: 2px; }
.search-result-meta { font-size: 12px; color: var(--text3); display: flex; gap: 8px; }
.search-result-summary { margin-top: 4px; font-size: 12px; color: var(--text3); line-height: 1.45; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.search-result-item mark { color: var(--accent); background: color-mix(in srgb, var(--accent) 16%, transparent); border-radius: 3px; padding: 0 2px; }
.search-empty { text-align: center; padding: 32px 16px; color: var(--text3); font-size: 14px; }

.not-found-page { flex: 1; display: flex; align-items: center; justify-content: center; padding: 64px 24px; }
.not-found-panel { width: min(640px, 100%); text-align: center; background: var(--card); border: 1px solid var(--border); border-radius: var(--r-lg); padding: 48px 32px; box-shadow: var(--shadow-md); }
.not-found-code { font-size: 72px; font-weight: 800; line-height: 1; margin-bottom: 16px; background: var(--accent-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.not-found-panel h1 { font-size: 28px; margin-bottom: 10px; }
.not-found-panel p { color: var(--text2); max-width: 480px; margin: 0 auto 24px; }
.not-found-actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }
.primary-action, .secondary-action { min-height: 40px; display: inline-flex; align-items: center; justify-content: center; border-radius: var(--r-sm); padding: 8px 16px; font-size: 14px; font-family: inherit; font-weight: 700; cursor: pointer; transition: all var(--t-fast); }
.primary-action { border: 1px solid var(--accent); background: var(--accent); color: var(--text-inv); }
.secondary-action { border: 1px solid var(--border); background: var(--bg); color: var(--text2); }
.primary-action:hover, .secondary-action:hover { transform: translateY(-1px); box-shadow: var(--shadow-md); }

.reveal { opacity: 0; transform: translateY(20px); transition: opacity 0.6s ease-out, transform 0.6s ease-out; }
.reveal.visible { opacity: 1; transform: translateY(0); }
.reveal-delay-1 { transition-delay: 0.1s; }
.reveal-delay-2 { transition-delay: 0.2s; }
.reveal-delay-3 { transition-delay: 0.3s; }
.reveal-delay-4 { transition-delay: 0.4s; }

@media (max-width: 900px) {
  .article-page-layout { flex-direction: column; }
  .article-sidebar { flex: none; width: 100%; }
  .sidebar-inner { position: static; max-height: none; }
  .article-content-wrapper { padding: 24px; }
  [data-reader-width="wide"] .article-content-wrapper { padding-left: 24px; padding-right: 24px; }
  .article-footer { flex-direction: column; }
  .article-footer-left, .article-footer-right { max-width: 100%; }
}
@media (max-width: 768px) {
  .hero-section { padding: 40px 16px 32px; }
  .hero-avatar { width: 64px; height: 64px; font-size: 32px; }
  .hero-title { font-size: 26px; } .hero-desc { font-size: 14px; }
  .hero-stats { gap: 16px; } .stat-num { font-size: 20px; }
  .article-grid { grid-template-columns: 1fr; }
  .article-content-wrapper { padding: 20px 16px; }
  [data-reader-width="wide"] .article-content-wrapper { padding-left: 16px; padding-right: 16px; }
  .article-tools { gap: 6px; }
  .article-tool-btn { flex: 1 1 calc(50% - 6px); text-align: center; }
  .articles-container { padding: 24px 16px 48px; }
  .cat-tabs { padding: 8px 16px; } .tag-filter-inner { padding: 10px 16px; } .nav-inner { padding: 0 16px; }
  .search-modal { max-width: 100%; margin: 0 8px; }
  .music-player { left: 16px; bottom: 16px; }
  .music-panel { width: calc(100vw - 32px); bottom: 58px; }
  .music-fields { grid-template-columns: 1fr; }
  #back-to-top { bottom: 20px; right: 20px; width: 40px; height: 40px; }
}
@media (max-width: 480px) {
  .hero-section { padding: 32px 16px 24px; }
  .hero-avatar { width: 56px; height: 56px; font-size: 28px; }
  .hero-title { font-size: 22px; } .article-title { font-size: 20px; }
  .article-card { padding: 16px; } .section-header { margin-bottom: 14px; }
  .section-title { font-size: 17px; }
}

"""

JS_STRING = """
(function(){
  "use strict";
  var STORAGE_KEY = "anran-blog-theme";
  var READER_FONT_KEY = "anran-blog-reader-font";
  var READER_WIDTH_KEY = "anran-blog-reader-width";
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
    return Promise.resolve();
  }
  function flashButton(btn, text) {
    if (!btn) return;
    var old = btn.textContent;
    btn.textContent = text;
    btn.classList.add("is-done");
    window.setTimeout(function() {
      btn.textContent = old;
      btn.classList.remove("is-done");
    }, 1400);
  }
  function escapeHtml(str) {
    return String(str || "").replace(/[&<>"']/g, function(ch) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch];
    });
  }
  function highlight(text, q) {
    var safe = escapeHtml(text);
    if (!q) return safe;
    var escaped = q.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&");
    return safe.replace(new RegExp("(" + escaped + ")", "ig"), "<mark>$1</mark>");
  }
  function initTheme() {
    var t = localStorage.getItem(STORAGE_KEY) || "light";
    document.documentElement.setAttribute("data-theme", t);
    var btn = document.getElementById("themeToggle");
    if (btn) btn.textContent = t === "dark" ? "\u2600\uFE0F" : "\U0001F319";
  }
  function toggleTheme() {
    var cur = document.documentElement.getAttribute("data-theme");
    var next = cur === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem(STORAGE_KEY, next);
    var btn = document.getElementById("themeToggle");
    if (btn) btn.textContent = next === "dark" ? "\u2600\uFE0F" : "\U0001F319";
  }
  initTheme();
  document.addEventListener("click", function(e) {
    if (e.target.closest("#themeToggle")) toggleTheme();
  });
  function initReadingProgress() {
    var bar = document.getElementById("reading-progress");
    if (!bar) return;
    window.addEventListener("scroll", function() {
      var scrollTop = window.scrollY;
      var docHeight = document.documentElement.scrollHeight - window.innerHeight;
      if (docHeight <= 0) { bar.style.width = "0%"; return; }
      bar.style.width = Math.min(100, (scrollTop / docHeight) * 100) + "%";
    }, { passive: true });
  }
  initReadingProgress();
  function initBackToTop() {
    var btn = document.getElementById("back-to-top");
    if (!btn) return;
    window.addEventListener("scroll", function() {
      btn.classList.toggle("visible", window.scrollY > 400);
    }, { passive: true });
    btn.addEventListener("click", function() { window.scrollTo({ top: 0, behavior: "smooth" }); });
  }
  initBackToTop();
  function initReveal() {
    if (!window.IntersectionObserver) return;
    var els = document.querySelectorAll(".reveal");
    if (!els.length) return;
    var obs = new IntersectionObserver(function(entries) {
      entries.forEach(function(e) {
        if (e.isIntersecting) { e.target.classList.add("visible"); obs.unobserve(e.target); }
      });
    }, { threshold: 0.1, rootMargin: "0px 0px -40px 0px" });
    els.forEach(function(el) { obs.observe(el); });
  }
  initReveal();
  function initSearch() {
    var overlay = document.getElementById("searchOverlay");
    var input = document.getElementById("searchInput");
    var results = document.getElementById("searchResults");
    var buttons = document.querySelectorAll("#searchBtn, #searchBtn404");
    var closeBtn = document.getElementById("searchClose");
    var searchData = [];
    try {
      var script = document.getElementById("searchData");
      if (script) searchData = JSON.parse(script.textContent);
    } catch(e) {}
    function openSearch() {
      if (!overlay) return;
      overlay.classList.add("open");
      if (input) { input.value = ""; input.focus(); }
      if (results) results.innerHTML = "";
    }
    function closeSearch() { if (overlay) overlay.classList.remove("open"); }
    function performSearch(q) {
      if (!results) return;
      q = q.trim().toLowerCase();
      if (!q) { results.innerHTML = ""; return; }
      var hits = searchData.filter(function(item) {
        var tags = (item.tags || []).join(" ");
        return item.title.toLowerCase().indexOf(q) !== -1 ||
               item.summary.toLowerCase().indexOf(q) !== -1 ||
               item.category.toLowerCase().indexOf(q) !== -1 ||
               tags.toLowerCase().indexOf(q) !== -1 ||
               String(item.content || "").toLowerCase().indexOf(q) !== -1;
      }).slice(0, 12);
      if (!hits.length) {
        results.innerHTML = '<div class="search-empty">\u6CA1\u6709\u627E\u5230\u76F8\u5173\u6587\u7AE0</div>';
        return;
      }
      results.innerHTML = hits.map(function(item) {
        var tags = (item.tags || []).slice(0, 3).map(function(tag) { return "#" + escapeHtml(tag); }).join(" ");
        return '<a href="' + item.url + '" class="search-result-item">' +
               '<div class="search-result-title">' + escapeHtml(item.icon) + ' ' + highlight(item.title, q) + '</div>' +
               '<div class="search-result-meta"><span>' + escapeHtml(item.category) + '</span><span>\u00B7</span><span>' + escapeHtml(item.date) + '</span><span>' + tags + '</span></div>' +
               '<div class="search-result-summary">' + highlight(item.summary, q) + '</div></a>';
      }).join('');
    }
    buttons.forEach(function(btn) { btn.addEventListener("click", openSearch); });
    if (closeBtn) closeBtn.addEventListener("click", closeSearch);
    if (input) {
      input.addEventListener("input", function() { performSearch(this.value); });
      input.addEventListener("keydown", function(e) {
        if (e.key === "Escape") closeSearch();
        if (e.key === "Enter") { e.preventDefault(); performSearch(this.value); }
      });
    }
    if (overlay) {
      overlay.addEventListener("click", function(e) { if (e.target === overlay) closeSearch(); });
    }
    document.addEventListener("keydown", function(e) {
      if ((e.ctrlKey || e.metaKey) && e.key === "k") {
        e.preventDefault();
        if (overlay && overlay.classList.contains("open")) closeSearch();
        else openSearch();
      }
    });
  }
  initSearch();
  function initWebdavMusic() {
    var panel = document.getElementById("musicPanel");
    var toggle = document.getElementById("musicToggle");
    var close = document.getElementById("musicClose");
    var form = document.getElementById("musicConfig");
    var clear = document.getElementById("musicClear");
    var list = document.getElementById("musicList");
    var audio = document.getElementById("musicAudio");
    var status = document.getElementById("musicStatus");
    var urlInput = document.getElementById("musicUrl");
    var userInput = document.getElementById("musicUser");
    var passInput = document.getElementById("musicPass");
    if (!panel || !toggle || !form || !list || !audio) return;
    var MUSIC_KEY = "anran-blog-webdav-music";
    var tracks = [];
    var activeIndex = -1;
    var objectUrl = "";
    function setStatus(text) { if (status) status.textContent = text; }
    function openPanel() { panel.classList.add("open"); panel.setAttribute("aria-hidden", "false"); }
    function closePanel() { panel.classList.remove("open"); panel.setAttribute("aria-hidden", "true"); }
    function normalizeDir(url) { return url.endsWith("/") ? url : url + "/"; }
    function getConfig() {
      return {
        url: normalizeDir((urlInput.value || "").trim()),
        user: (userInput.value || "").trim(),
        pass: passInput.value || ""
      };
    }
    function authHeaders(cfg) {
      var headers = {};
      if (cfg.user || cfg.pass) {
        headers.Authorization = "Basic " + btoa(unescape(encodeURIComponent(cfg.user + ":" + cfg.pass)));
      }
      return headers;
    }
    function saveConfig(cfg) {
      localStorage.setItem(MUSIC_KEY, JSON.stringify(cfg));
    }
    function loadConfig() {
      try {
        var cfg = JSON.parse(localStorage.getItem(MUSIC_KEY) || "{}");
        if (cfg.url) urlInput.value = cfg.url;
        if (cfg.user) userInput.value = cfg.user;
        if (cfg.pass) passInput.value = cfg.pass;
        if (cfg.url) setStatus("已读取本地配置，点击“读取歌单”加载音乐。");
      } catch(e) {}
    }
    function firstByName(el, name) {
      return el.getElementsByTagNameNS("*", name)[0] || el.getElementsByTagName(name)[0];
    }
    function filenameFromHref(href) {
      var clean = href.split("?")[0].replace(/\/$/, "");
      var part = clean.split("/").pop() || "未知曲目";
      try { return decodeURIComponent(part); } catch(e) { return part; }
    }
    function hrefToUrl(baseDir, href) {
      var base = new URL(baseDir);
      if (/^https?:\/\//i.test(href)) return href;
      if (href.charAt(0) === "/") return new URL(href, base.origin).href;
      return new URL(href, baseDir).href;
    }
    function webdavToPublicUrl(url) {
      try {
        var u = new URL(url);
        u.pathname = u.pathname.replace(/^\/dav\//, "/d/");
        return u.href;
      } catch(e) {
        return url;
      }
    }
    function describeFetchError(err) {
      if (!err || err.name !== "TypeError") return err && err.message ? err.message : "播放失败";
      if (location.protocol === "https:" && /^http:\/\//i.test((tracks[activeIndex] || {}).url || "")) {
        return "当前博客是 HTTPS，但音乐源是 HTTP，浏览器会拦截混合内容。请给 OpenList 配 HTTPS，或本地用 HTTP 预览。";
      }
      return "浏览器拦截了音频请求，常见原因是 WebDAV 音频 GET 没有允许跨域，或文件直链需要额外登录。";
    }
    async function fetchAudioViaProxy(track, cfg) {
      var basePath = location.pathname.indexOf("/my-blogs/") === 0 ? "/my-blogs" : "";
      var res = await fetch(basePath + "/music-proxy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          url: track.url,
          user: cfg.user,
          pass: cfg.pass
        })
      });
      if (!res.ok) throw new Error("代理播放失败：" + res.status + " " + res.statusText);
      return await res.blob();
    }
    function renderTracks() {
      if (!tracks.length) {
        list.innerHTML = '<li class="music-empty">没有找到 mp3/flac/wav/ogg/m4a/aac 音频文件</li>';
        return;
      }
      list.innerHTML = tracks.map(function(track, index) {
        return '<li><button type="button" class="music-track' + (index === activeIndex ? ' is-active' : '') + '" data-index="' + index + '">' +
          '<span class="music-track-index">' + String(index + 1).padStart(2, "0") + '</span>' +
          '<span class="music-track-name">' + escapeHtml(track.name) + '</span></button></li>';
      }).join("");
    }
    async function loadWebdav() {
      var cfg = getConfig();
      if (!cfg.url || cfg.url === "/") {
        setStatus("请先填写 WebDAV 目录地址。");
        return;
      }
      saveConfig(cfg);
      setStatus("正在读取 WebDAV 歌单...");
      list.innerHTML = "";
      var headers = authHeaders(cfg);
      headers.Depth = "1";
      headers["Content-Type"] = "application/xml; charset=utf-8";
      var res = await fetch(cfg.url, {
        method: "PROPFIND",
        headers: headers,
        body: '<?xml version="1.0" encoding="utf-8"?><d:propfind xmlns:d="DAV:"><d:prop><d:displayname/><d:getcontenttype/></d:prop></d:propfind>'
      });
      if (!res.ok) throw new Error("WebDAV 读取失败：" + res.status + " " + res.statusText);
      var text = await res.text();
      var doc = new DOMParser().parseFromString(text, "application/xml");
      var responses = Array.prototype.slice.call(doc.getElementsByTagNameNS("*", "response"));
      var audioRe = /\.(mp3|flac|wav|ogg|m4a|aac)$/i;
      tracks = responses.map(function(item) {
        var hrefEl = firstByName(item, "href");
        if (!hrefEl) return null;
        var href = hrefEl.textContent || "";
        var name = filenameFromHref(href);
        if (!audioRe.test(name)) return null;
        var url = hrefToUrl(cfg.url, href);
        return { name: name, url: url, publicUrl: webdavToPublicUrl(url) };
      }).filter(Boolean);
      tracks.sort(function(a, b) { return a.name.localeCompare(b.name, "zh-CN"); });
      activeIndex = -1;
      renderTracks();
      setStatus(tracks.length ? "已加载 " + tracks.length + " 首音乐。" : "目录里没有找到可播放音频。");
    }
    async function playTrack(index) {
      var track = tracks[index];
      if (!track) return;
      activeIndex = index;
      renderTracks();
      setStatus("正在加载：" + track.name);
      var cfg = getConfig();
      try {
        var res = await fetch(track.url, { headers: authHeaders(cfg), mode: "cors" });
        if (!res.ok) throw new Error("音频读取失败：" + res.status + " " + res.statusText);
        var blob = await res.blob();
        if (objectUrl) URL.revokeObjectURL(objectUrl);
        objectUrl = URL.createObjectURL(blob);
        audio.src = objectUrl;
        audio.play().catch(function() {});
        setStatus("正在播放：" + track.name);
      } catch(err) {
        try {
          var proxiedBlob = await fetchAudioViaProxy(track, cfg);
          if (objectUrl) URL.revokeObjectURL(objectUrl);
          objectUrl = URL.createObjectURL(proxiedBlob);
          audio.src = objectUrl;
          audio.play().catch(function() {});
          setStatus("正在播放：" + track.name + "（代理模式）");
        } catch(proxyErr) {
          if (objectUrl) { URL.revokeObjectURL(objectUrl); objectUrl = ""; }
          audio.src = track.publicUrl;
          audio.play().then(function() {
            setStatus("正在播放：" + track.name + "（直链模式）");
          }).catch(function() {
            setStatus(describeFetchError(err) + " 如果不改 OpenList，请用项目里的 serve_blog.py 启动本地代理预览。");
          });
        }
      }
    }
    toggle.addEventListener("click", function() {
      if (panel.classList.contains("open")) closePanel(); else openPanel();
    });
    if (close) close.addEventListener("click", closePanel);
    form.addEventListener("submit", function(e) {
      e.preventDefault();
      loadWebdav().catch(function(err) {
        setStatus(err.message + "。请确认 WebDAV 地址、账号密码和 CORS 设置。");
      });
    });
    if (clear) {
      clear.addEventListener("click", function() {
        localStorage.removeItem(MUSIC_KEY);
        urlInput.value = ""; userInput.value = ""; passInput.value = "";
        tracks = []; activeIndex = -1; audio.removeAttribute("src"); renderTracks();
        setStatus("配置已清空。");
      });
    }
    list.addEventListener("click", function(e) {
      var btn = e.target.closest(".music-track");
      if (!btn) return;
      playTrack(Number(btn.getAttribute("data-index"))).catch(function(err) {
        setStatus(err.message + "。");
      });
    });
    audio.addEventListener("ended", function() {
      if (activeIndex >= 0 && activeIndex + 1 < tracks.length) {
        playTrack(activeIndex + 1).catch(function(err) { setStatus(err.message + "。"); });
      }
    });
    loadConfig();
  }
  initWebdavMusic();
  function initTagFilters() {
    var filters = document.querySelectorAll(".tag-filter");
    var cards = document.querySelectorAll(".article-card");
    if (!filters.length || !cards.length) return;
    function applyFilter(tag) {
      filters.forEach(function(btn) {
        btn.classList.toggle("is-active", btn.getAttribute("data-tag") === tag);
      });
      cards.forEach(function(card) {
        var tags = card.getAttribute("data-tags") || "";
        var match = tag === "all" || tags.indexOf("|" + tag + "|") !== -1;
        card.classList.toggle("is-hidden", !match);
      });
      document.querySelectorAll(".category-section").forEach(function(section) {
        var visible = section.querySelector(".article-card:not(.is-hidden)");
        section.style.display = visible ? "" : "none";
      });
    }
    filters.forEach(function(btn) {
      btn.addEventListener("click", function() {
        applyFilter(btn.getAttribute("data-tag") || "all");
      });
    });
  }
  initTagFilters();
  function initCodeCopy() {
    var blocks = document.querySelectorAll(".markdown-body pre");
    if (!blocks.length) return;
    blocks.forEach(function(pre) {
      if (pre.parentNode && pre.parentNode.classList && pre.parentNode.classList.contains("code-block-wrap")) return;
      var wrap = document.createElement("div");
      wrap.className = "code-block-wrap";
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-code-btn";
      btn.textContent = "\u590D\u5236";
      btn.setAttribute("aria-label", "\u590D\u5236\u4EE3\u7801");
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      wrap.appendChild(btn);
      btn.addEventListener("click", function() {
        var code = pre.innerText || "";
        copyText(code).then(function() { flashButton(btn, "\u5DF2\u590D\u5236"); });
      });
    });
  }
  initCodeCopy();
  function initArticleTools() {
    var root = document.documentElement;
    var currentFont = Number(localStorage.getItem(READER_FONT_KEY) || "0");
    var currentWidth = localStorage.getItem(READER_WIDTH_KEY) || "normal";
    function applyReaderPrefs() {
      root.setAttribute("data-font-scale", String(currentFont));
      root.setAttribute("data-reader-width", currentWidth);
      var widthBtn = document.getElementById("widthToggle");
      if (widthBtn) widthBtn.textContent = currentWidth === "wide" ? "\u2194 \u6807\u51C6" : "\u2194 \u5BBD\u7248";
    }
    applyReaderPrefs();
    var copyLink = document.getElementById("copyPageLink");
    var fontDec = document.getElementById("fontDec");
    var fontInc = document.getElementById("fontInc");
    var widthToggle = document.getElementById("widthToggle");
    if (copyLink) {
      copyLink.addEventListener("click", function() {
        copyText(window.location.href).then(function() { flashButton(copyLink, "\u5DF2\u590D\u5236"); });
      });
    }
    if (fontDec) {
      fontDec.addEventListener("click", function() {
        currentFont = Math.max(-1, currentFont - 1);
        localStorage.setItem(READER_FONT_KEY, String(currentFont));
        applyReaderPrefs();
      });
    }
    if (fontInc) {
      fontInc.addEventListener("click", function() {
        currentFont = Math.min(2, currentFont + 1);
        localStorage.setItem(READER_FONT_KEY, String(currentFont));
        applyReaderPrefs();
      });
    }
    if (widthToggle) {
      widthToggle.addEventListener("click", function() {
        currentWidth = currentWidth === "wide" ? "normal" : "wide";
        localStorage.setItem(READER_WIDTH_KEY, currentWidth);
        applyReaderPrefs();
      });
    }
  }
  initArticleTools();
  function initTOC() {
    if (!window.IntersectionObserver) return;
    var links = document.querySelectorAll(".sidebar-inner .toc a");
    if (!links.length) return;
    var headings = [];
    links.forEach(function(link) {
      var href = link.getAttribute("href");
      if (href && href.charAt(0) === "#") {
        var el = document.getElementById(href.slice(1));
        if (el) headings.push({ el: el, link: link });
      }
    });
    if (!headings.length) return;
    var obs = new IntersectionObserver(function(entries) {
      entries.forEach(function(e) {
        if (e.isIntersecting) {
          links.forEach(function(l) { l.classList.remove("active"); });
          var matched = null;
          for (var i = 0; i < headings.length; i++) {
            if (headings[i].el === e.target) { matched = headings[i]; break; }
          }
          if (matched) matched.link.classList.add("active");
        }
      });
    }, { threshold: 0.2, rootMargin: "-80px 0px 0px 0px" });
    headings.forEach(function(h) { obs.observe(h.el); });
  }
  initTOC();
})();
"""

build()
