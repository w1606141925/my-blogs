#!/usr/bin/env python3
"""Read template files and rebuild generate_blog.py"""
import os, json

BLOG_DIR = r'D:\WorkSpace\github\my-blogs'

# Read all template files
with open(os.path.join(BLOG_DIR, '_new_css.css'), 'r', encoding='utf-8') as f:
    new_css = f.read()
with open(os.path.join(BLOG_DIR, '_new_js.js'), 'r', encoding='utf-8') as f:
    new_js = f.read()
with open(os.path.join(BLOG_DIR, '_new_gen_article.py'), 'r', encoding='utf-8') as f:
    new_gen_article = f.read()
with open(os.path.join(BLOG_DIR, '_new_gen_homepage.py'), 'r', encoding='utf-8') as f:
    new_gen_homepage = f.read()
with open(os.path.join(BLOG_DIR, '_new_build.py'), 'r', encoding='utf-8') as f:
    new_build = f.read()

# Read the source file
with open(os.path.join(BLOG_DIR, 'generate_blog.py'), 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find section boundaries
for i, line in enumerate(lines):
    stripped = line.strip()
    if stripped.startswith('CSS_STRING'):
        css_start = i
    elif stripped.startswith('JS_STRING'):
        js_start = i
    elif stripped.startswith('def gen_article') and i > 300:
        art_start = i
    elif stripped.startswith('def gen_homepage') and i > 300:
        home_start = i
    elif stripped.startswith('def build') and i > 300:
        build_start = i

print(f'CSS start: {css_start}, JS start: {js_start}')
print(f'art: {art_start}, home: {home_start}, build: {build_start}')
print(f'Total lines: {len(lines)}')

# Build new file
new_lines = []
# 0..css_start: keep as-is
new_lines.extend(lines[:css_start])

# New CSS_STRING
new_lines.append('CSS_STRING = """' + new_css + '"""\n')

# Everything between old CSS_STRING end and JS_STRING
# Skip old CSS closing and old JS lines

# Add constants section
for i in range(js_start + 1, len(lines)):
    stripped = lines[i].strip()
    if not stripped or stripped.startswith('#'):
        new_lines.append(lines[i])
    elif stripped.startswith('BLOG_DIR') or stripped.startswith('CONTENT') or stripped.startswith('ARTICLES') or stripped.startswith('JS_DIR'):
        new_lines.append(lines[i])
    elif stripped.startswith('def ') and i > 300:
        break
    elif stripped.strip():
        new_lines.append(lines[i])

# New JS_STRING
new_lines.append('\nJS_STRING = """' + new_js + '"""\n')

# Add template functions
new_lines.append('\n' + new_gen_article + '\n')
new_lines.append('\n' + new_gen_homepage + '\n')

# gen_css and gen_js stubs
new_lines.append('def gen_css():\n')
new_lines.append('    return CSS_STRING\n')
new_lines.append('\n')
new_lines.append('def gen_js():\n')
new_lines.append('    return JS_STRING\n')
new_lines.append('\n')

# New build()
new_lines.append(new_build + '\n')
new_lines.append('\nbuild()\n')

# Write back
with open(os.path.join(BLOG_DIR, 'generate_blog.py'), 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print(f'Done! Written {len(new_lines)} lines')
print(f'CSS length: {len(new_css)}')
print(f'JS length: {len(new_js)}')
