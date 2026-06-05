import os, re
d = r'D:\WorkSpace\github\my-blogs'
fp = os.path.join(d, 'generate_blog.py')
with open(fp, encoding='utf-8') as f:
    code = f.read()

# Find the gen_article function boundaries
start = code.find('def gen_article(fn, md, cat):')
end = code.find('\ndef gen_homepage', start)
gen_article_code = code[start:end]
print("gen_article starts at:", start)
print("gen_article ends at:", end)
print("Length:", len(gen_article_code))

# Find the template f-string in gen_article
# The template starts after 'return f"""'
tmpl_start = gen_article_code.find('return f"""')
if tmpl_start < 0:
    tmpl_start = gen_article_code.find("return f'''")
print("Template starts at char:", tmpl_start, "in gen_article")
print("Template type:", "triple double" if 'return f"""' in gen_article_code else "triple single")