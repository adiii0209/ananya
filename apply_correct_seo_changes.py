import bs4
import copy

with open('index.html', 'r', encoding='utf-8') as f:
    soup = bs4.BeautifulSoup(f, 'html.parser')

# Elements to remove in the SEO section
to_remove = ['LB6Rwp92bVdW1y5j', 'LB40TbjTXfmR3Y2L', 'LBQdxXBgP8wbFqnQ']
for el_id in to_remove:
    el = soup.find(id=el_id)
    if el:
        el.decompose()

# The element to replace
right_cat = soup.find(id='LBBNzdJH3Y0n9dby')

# The template
laptop_template = soup.find(id='LBzCqd1zmJH3vj2b')

if right_cat and laptop_template:
    new_laptop = copy.copy(laptop_template)
    new_laptop['id'] = 'LB_laptop_seo'
    new_laptop['style'] = 'width: 583.199px; height: 334.516px; transform: translate(477px, 572px);'
    
    # Replace video with image
    vid = new_laptop.find('video')
    if vid:
        img = soup.new_tag('img')
        img['class'] = '_7_i_XA'
        img['draggable'] = 'false'
        img['src'] = './images/imageseo.png'
        img['style'] = 'object-fit: contain; width: 100%; height: 100%; display: block;'
        vid.replace_with(img)
        
    # Insert new laptop before the right cat
    right_cat.insert_before(new_laptop)
    # Remove right cat
    right_cat.decompose()

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))
