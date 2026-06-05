import os, re
d = r'D:\WorkSpace\github\my-blogs'
fp = os.path.join(d, 'generate_blog.py')
with open(fp, encoding='utf-8') as f:
    code = f.read()

# ===== 1. Modify gen_article template =====
# Find the current article page template and modify to two-column layout
# The current layout:
# <main class="article-page">
# <article class="article-content-wrapper">
# ... article header ...
# <div class="toc-wrapper">...
# <div class="article-body markdown-body">...
# ... article footer ...
# </article>
# </main>
#
# New layout:
# <main class="article-page-layout">
# <aside class="article-sidebar">
#   <div class="sidebar-inner">
#     <div class="toc-title">\u76EE\u5F55</div>
#     {toc}
#   </div>
# </aside>
# <div class="article-main">
# <article class="article-content-wrapper">
# ... article header ...
# <div class="article-body markdown-body">...
# ... article footer ...
# </article>
# </div>
# </main>

# Replace the article page wrapper
old_wrapper = '<main class="article-page">\n<article class="article-content-wrapper">'
new_wrapper = '<main class="article-page-layout">\n<aside class="article-sidebar">\n<div class="sidebar-inner">\n<div class="toc-title">\u76EE\u5F55</div>\n{toc}\n</div>\n</aside>\n<div class="article-main">\n<article class="article-content-wrapper">'
code = code.replace(old_wrapper, new_wrapper)

# Replace the closing wrapper
old_close = '</article>\n</main>\n<footer'
new_close = '</article>\n</div>\n</main>\n<footer'
code = code.replace(old_close, new_close)

# Remove the old toc-wrapper since TOC is now in sidebar
code = code.replace('<div class="toc-wrapper"><div class="toc-title">\u76EE\u5F55</div>{toc}</div>\n', '')

# ===== 2. Add sidebar CSS to gen_css =====
# The CSS is returned as a string, find the section to insert sidebar styles
# Find a good insertion point - before .site-footer
sidebar_css = '''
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
'''

old_css_end = '.site-footer'
insert_pos = code.rfind(old_css_end)
if insert_pos > 0:
    code = code[:insert_pos] + sidebar_css + '\n' + code[insert_pos:]
    print('CSS inserted before .site-footer')
else:
    print('Could not find .site-footer in CSS')

with open(fp, 'w', encoding='utf-8') as f:
    f.write(code)
print('Patched generate_blog.py!')