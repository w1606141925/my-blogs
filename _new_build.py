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
    total = len(articles)
    for idx, a in enumerate(articles):
        slug = slugify(a['fn'])
        prev_a = articles[idx - 1] if idx > 0 else None
        next_a = articles[idx + 1] if idx < total - 1 else None
        html = gen_article(a['fn'], a['md'], a['cat'], prev_a, next_a)
        with open(os.path.join(ARTICLES_DIR, f'{slug}.html'), 'w', encoding='utf-8') as f:
            f.write(html)
    search_index = []
    for a in articles:
        name = a['fn'].replace('.md', '')
        sl = slugify(a['fn'])
        summ = ASUMM.get(a['fn'], '')
        icon = AICONS.get(a['fn'], '\U0001F4C4')
        search_index.append({
            'title': name,
            'url': f'/my-blogs/articles/{sl}.html',
            'summary': summ,
            'category': a['cat'],
            'date': a['date'],
            'icon': icon
        })
    search_json = json.dumps(search_index, ensure_ascii=False)
    with open(os.path.join(BLOG_DIR, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(gen_homepage(articles, search_json))
    with open(os.path.join(BLOG_DIR, 'style.css'), 'w', encoding='utf-8') as f:
        f.write(gen_css())
    with open(os.path.join(JS_DIR, 'theme.js'), 'w', encoding='utf-8') as f:
        f.write(gen_js())
    with open(os.path.join(BLOG_DIR, 'favicon.svg'), 'w', encoding='utf-8') as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><text y=".9em" font-size="90">\U0001F4DD</text></svg>')
    print(f'\\nDone! {len(articles)} articles in {len(CATEGORIES)} categories.')
    print('Open index.html to view.')
