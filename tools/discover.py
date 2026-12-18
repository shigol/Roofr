import re, requests, sys
UA={"User-Agent":"Mozilla/5.0 (Macintosh) Chrome/120"}
s=open('/tmp/rk/raw/sitemap.xml').read()
want=('blog','product-blog','product-blogs','masterclass','case-studies','faqs','g2','reviews','implementation')
urls=[l for l in re.findall(r'<loc>(.*?)</loc>',s) if l.split('/')[3:4] and l.split('/')[3] in want]
urls+=['https://roofr.com/masterclass','https://roofr.com/faqs','https://roofr.com/g2','https://roofr.com/reviews','https://roofr.com/case-studies','https://roofr.com/implementation','https://roofr.com/blog']
# help center: collections -> articles (2 levels)
seen=set(); todo=['https://help.roofr.com/en/']; arts=set()
while todo:
    u=todo.pop()
    if u in seen: continue
    seen.add(u)
    try: h=requests.get(u,headers=UA,timeout=30).text
    except Exception: continue
    for l in set(re.findall(r'https://help\.roofr\.com/en/(?:collections|articles)/[^"#?\s<]+',h)):
        if '/articles/' in l: arts.add(l)
        elif l not in seen: todo.append(l)
urls+=sorted(arts)+['https://help.roofr.com/en/']
# academy: crawl same-host links
seen=set(); todo=['https://academy.roofr.com/','https://academy.roofr.com/courses','https://academy.roofr.com/lessons']; ac=set()
while todo and len(seen)<400:
    u=todo.pop()
    if u in seen: continue
    seen.add(u)
    try: h=requests.get(u,headers=UA,timeout=30).text
    except Exception: continue
    ac.add(u)
    for l in set(re.findall(r'href="(/[^"#?]*|https://academy\.roofr\.com/[^"#?]*)"',h)):
        if l.startswith('/'): l='https://academy.roofr.com'+l
        if l.startswith('https://academy.roofr.com') and l not in seen: todo.append(l)
urls+=sorted(ac)
urls=list(dict.fromkeys(u.rstrip('/') if not u.endswith('/en/') else u for u in urls))
open(sys.argv[1],'w').write('\n'.join(urls))
import collections
print(len(urls), collections.Counter((u.split('/')[2].split('.')[0], u.split('/')[3] if len(u.split('/'))>3 else '') for u in urls).most_common(30))
