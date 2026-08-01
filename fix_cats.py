import bs4

with open('index.html', 'r', encoding='utf-8') as f:
    soup = bs4.BeautifulSoup(f, 'html.parser')

# Find left cat video
vid55 = soup.find(lambda tag: tag.name == 'video' and 'vid55' in tag.get('src', ''))
if vid55:
    img = soup.new_tag('img')
    img['class'] = vid55.get('class')
    img['draggable'] = 'false'
    img['src'] = './images/img49.png'
    img['style'] = vid55.get('style')
    vid55.replace_with(img)

# Find right cat video
vid56 = soup.find(lambda tag: tag.name == 'video' and 'vid56' in tag.get('src', ''))
if vid56:
    img = soup.new_tag('img')
    img['class'] = vid56.get('class')
    img['draggable'] = 'false'
    img['src'] = './images/img50.png'
    img['style'] = vid56.get('style')
    vid56.replace_with(img)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))
