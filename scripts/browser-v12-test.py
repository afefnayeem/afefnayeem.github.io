from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit,unquote,parse_qs
import mimetypes,os
root=Path(__file__).resolve().parents[1]/'dist'
shots=Path(os.environ.get('HS_SCREENSHOTS',str(root.parent.parent/'howshift-v12-screenshots')));shots.mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox']);ctx=b.new_context(viewport={'width':1440,'height':1000});errors=[]
 def serve(route):
  url=urlsplit(route.request.url);file=(root/unquote(url.path.lstrip('/') or 'index.html')).resolve()
  if not file.is_relative_to(root) or not file.is_file():return route.fulfill(status=404,body='Not found')
  route.fulfill(status=200,content_type=mimetypes.guess_type(file)[0] or 'application/octet-stream',body=file.read_bytes())
 ctx.route('https://howshift.test/**',serve);page=ctx.new_page();page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)))
 def home():page.goto('https://howshift.test/');assert page.locator('#discover-form').count()==1
 def submit(text=None,chip=None,enter=False):
  home()
  if chip:page.locator('[data-idea]').get_by_text(chip,exact=True).count();page.get_by_role('button',name=chip,exact=True).click();assert page.locator('#discover-query').input_value()==chip
  elif text is not None:page.locator('#discover-query').fill(text)
  if enter:page.locator('#discover-query').press('Enter')
  else:page.locator('#discover-form button').click()
  page.wait_for_url('**/discover.html?*');assert page.locator('#discovery-summary').inner_text()!='Explore the library below.'
  assert page.locator('[data-discovery-card]:visible').count()>0
 submit();assert 'Not sure' in page.locator('#discovery-summary').inner_text()
 submit(chip='Plan my family meals');assert page.locator('[data-result-group=guide] [data-area=Home]:visible').count()>0;assert page.locator('a[href="tools.html#recipe"]:visible').count()>0;page.screenshot(path=str(shots/'discovery.png'))
 submit('plan a vacation',enter=True);assert page.locator('[data-result-group=guide] [data-area=Travel]:visible').count()>0;assert page.locator('a[href="tools.html#travel"]:visible').count()>0
 submit('zzzzzzzz');assert 'No direct match' in page.locator('#discovery-summary').inner_text()
 submit('RAG');assert page.locator('[data-result-group=lesson] a[href="articles/retrieval-augmented-generation.html"]:visible').count()>0
 page.goto('https://howshift.test/learn.html');assert page.locator('.academy-level').count()==8;assert page.locator('[data-lesson-mark]').count()==62;page.screenshot(path=str(shots/'academy.png'))
 page.goto('https://howshift.test/articles/computer-vision.html');assert page.locator('.academy-diagram .step').count()>=4;page.locator('details summary').click();assert page.locator('details').get_attribute('open') is not None;page.locator('[data-complete]').click();page.goto('https://howshift.test/learn.html');assert page.locator('#lesson-progress').get_attribute('value')=='1'
 page.goto('https://howshift.test/articles/retrieval-augmented-generation.html');page.screenshot(path=str(shots/'rag-lesson.png'),full_page=True)
 for w,h in [(390,844),(768,1024)]:
  page.set_viewport_size({'width':w,'height':h});submit(chip='Plan a vacation');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(shots/f'discovery-{w}.png'));page.goto('https://howshift.test/learn.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors
 print('PASS: browser route-backed native form navigation (button, Enter, empty, suggestion, unknown, RAG); topic results; 8 modules/62 lessons; lesson completion persistence; 390/768px layout; no uncaught JS errors.')
 b.close()
