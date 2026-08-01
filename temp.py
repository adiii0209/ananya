import bs4

with open('index.html', 'r', encoding='utf-8') as f:
    soup = bs4.BeautifulSoup(f, 'html.parser')

for vid in soup.find_all('video'):
    src = vid.get('src', '')
    if 'vid55' in src or 'vid56' in src or 'vid57' in src or 'vid41' in src:
        parent = vid.find_parent(class_='DF_utQ')
        print(src + ': ' + (parent.get('id') if parent else 'None'))

for a in soup.find_all('a'):
    text = a.get_text().strip()
    if 'blog post' in text or 'press release' in text:
        parent = a.find_parent(class_='DF_utQ')
        print(text + ': ' + (parent.get('id') if parent else 'None'))

for span in soup.find_all('span'):
    text = span.get_text().strip()
    if 'press release' in text:
        parent = span.find_parent(class_='DF_utQ')
        print(text + ': ' + (parent.get('id') if parent else 'None'))
