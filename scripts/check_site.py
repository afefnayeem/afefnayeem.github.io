"""Validate generated HTML, local assets and links; no external requests."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import sys
ROOT=Path(__file__).resolve().parents[1]/'_site'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.refs.append(a[k])
files={p:Page() for p in ROOT.rglob('*.html')}
for p,parser in files.items():parser.feed(p.read_text())
errors=[]
for p,parser in files.items():
 for ref in parser.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  dest=(ROOT/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)) if u.path else p
  if dest.is_dir():dest=dest/'index.html'
  dest=dest.resolve()
  if not dest.is_relative_to(ROOT.resolve()) or not dest.is_file():errors.append(f'{p.relative_to(ROOT)}: {ref} missing');continue
  if u.fragment and dest in files and unquote(u.fragment) not in files[dest].ids:errors.append(f'{p.relative_to(ROOT)}: {ref} missing anchor')
for name in ('sitemap.xml','feed.xml'):ET.parse(ROOT/name)
if not files or errors:sys.exit('\n'.join(errors) or 'No HTML pages built')
print(f'Validated {len(files)} pages, internal links, anchors, local assets, sitemap and RSS.')
