import bs4

with open('index.html', 'r', encoding='utf-8') as f:
    soup = bs4.BeautifulSoup(f, 'html.parser')

to_remove = ['LB6Rwp92bVdW1y5j', 'LB40TbjTXfmR3Y2L']
for el_id in to_remove:
    el = soup.find(id=el_id)
    if el:
        el.decompose()

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))
