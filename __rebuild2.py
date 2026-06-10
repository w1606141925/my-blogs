import os, re

BLOG_DIR = 'D:\WorkSpace\github\my-blogs'

def unescape_text(text):
    def replace_u(m):
        return chr(int(m.group(1), 16))
    text = re.sub(r'\\u([0-9a-fA-F]{4})', replace_u, text)
    text = re.sub(r'\\U([0-9a-fA-F]{8})', replace_u, text)
    return text

with open(os.path.join(BLOG_DIR, 'generate_blog.py'), 'r', encoding='utf-8') as f:
    orig_lines = f.readlines()

with open(os.path.join(BLOG_DIR, '_new_gen_article.py'), 'r', encoding='utf-8') as f:
    new_gen_article = f.read()
with open(os.path.join(BLOG_DIR, '_new_gen_homepage.py'), 'r', encoding='utf-8') as f:
    new_gen_homepage = f.read()
with open(os.path.join(BLOG_DIR, '_new_build.py'), 'r', encoding='utf-8') as f:
    new_build = f.read()
with open(os.path.join(BLOG_DIR, '_new_css.css'), 'r', encoding='utf-8') as f:
    new_css = f.read()
with open(os.path.join(BLOG_DIR, '_new_js.js'), 'r', encoding='utf-8') as f:
    new_js = f.read()

new_gen_article = unescape_text(new_gen_article)
new_gen_homepage = unescape_text(new_gen_homepage)
new_build = unescape_text(new_build)

orig_text = ''.join(orig_lines)
orig_text = unescape_text(orig_text)
orig_lines = orig_text.split('\n')

# Find sections
def find_fn(lines, name):
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith('def ' + name + '('):
            return i
    return -1

getcat_start = find_fn(orig_lines, 'get_cat')
slug_start = find_fn(orig_lines, 'slugify')
md_start = find_fn(orig_lines, 'md2html')
art_start = find_fn(orig_lines, 'gen_article')
home_start = find_fn(orig_lines, 'gen_homepage')
const_start = -1
const_end = -1
for i, line in enumerate(orig_lines):
    if line.strip().startswith('CATEGORIES ='):
        const_start = i
    if i > const_start and line.strip().startswith('CSS_STRING ='):
        const_end = i
        break

print('get_cat={}, slugify={}, md2html={}'.format(getcat_start, slug_start, md_start))
print('gen_article={}, gen_homepage={}'.format(art_start, home_start))
print('CATEGORIES={}, CSS_STRING={}'.format(const_start, const_end))

# Verify helper functions exist
if getcat_start < 0 or slug_start < 0 or md_start < 0:
    print('ERROR: Helper functions not found!')
    print('First 30 lines of unescaped orig:')
    for i in range(30):
        print('  {:3d}: {}'.format(i, orig_lines[i]))
    exit(1)

new_lines = []
new_lines.append('import os, re, html as h, json, markdown')
new_lines.append('')
new_lines.append('BLOG_DIR = ' + repr(BLOG_DIR))
new_lines.append('CONTENT_DIR = os.path.join(BLOG_DIR, "blogs")')
new_lines.append('ARTICLES_DIR = os.path.join(BLOG_DIR, "articles")')
new_lines.append('JS_DIR = os.path.join(BLOG_DIR, "js")')
new_lines.append('')

# Helper functions
for j in range(getcat_start, art_start):
    new_lines.append(orig_lines[j])
new_lines.append('')

# New gen_article
new_lines.append(new_gen_article.strip())
new_lines.append('')

# New gen_homepage
new_lines.append(new_gen_homepage.strip())
new_lines.append('')

# gen_css / gen_js stubs
new_lines.append('def gen_css():')
new_lines.append('    return CSS_STRING')
new_lines.append('')
new_lines.append('def gen_js():')
new_lines.append('    return JS_STRING')
new_lines.append('')

# New build()
new_lines.append(new_build.strip())
new_lines.append('')

# Constants
for j in range(const_start, const_end):
    new_lines.append(orig_lines[j])

# CSS_STRING
new_lines.append('CSS_STRING = """')
new_lines.append(new_css)
new_lines.append('"""')
new_lines.append('')

# JS_STRING
new_lines.append('JS_STRING = """')
new_lines.append(new_js)
new_lines.append('"""')
new_lines.append('')

# build() call
new_lines.append('build()')
new_lines.append('')

output = '\n'.join(new_lines)
with open(os.path.join(BLOG_DIR, 'generate_blog.py'), 'w', encoding='utf-8') as f:
    f.write(output)

print('Written {} lines, {} bytes'.format(len(new_lines), len(output.encode())))
try:
    compile(output, 'generate_blog.py', 'exec')
    print('Compilation OK!')
except SyntaxError as e:
    print('ERROR: {}'.format(e))
    out_lines = output.split('\n')
    for n in range(max(0, e.lineno-3), min(len(out_lines), e.lineno+3)):
        marker = '>>>' if n+1 == e.lineno else '   '
        print('{} {}: {}'.format(marker, n+1, out_lines[n]))
except Exception as e:
    print('OTHER ERROR: {}: {}'.format(type(e).__name__, e))