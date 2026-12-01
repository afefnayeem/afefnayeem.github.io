from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]/'dist';errors=[];checks=0
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.fragments=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:
   if d['id'] in self.ids:errors.append(f'Duplicate ID: {p} {d["id"]}')
   self.ids.add(d['id'])
  for k in ('href','src'):
   if k in d:self.links.append(d[k])
for p in sorted(root.rglob('*.html')):
 h=Parser();h.feed(p.read_text())
 for url in h.links:
  u=urlsplit(url)
  if u.scheme or u.netloc:continue
  if not u.path:
   if u.fragment and u.fragment not in h.ids:errors.append(f'Missing local fragment {p}: {url}')
   continue
  dest=(p.parent/unquote(u.path)).resolve();checks+=1
  if not dest.is_file():errors.append(f'Missing {p}: {url}')
for name in ['rss.xml','sitemap.xml']:ET.parse(root/name)
assert not errors,'\n'.join(errors)
print(f'PASS: {checks} local link/asset references, HTML ID checks, RSS and sitemap XML parsing.')
