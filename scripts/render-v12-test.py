from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,os
root=Path(__file__).resolve().parents[1]/'dist'; shots=root.parent.parent/'howshift-v12-screenshots';shots.mkdir(exist_ok=True)
def render(path,query=''):
 s=(root/path).read_text();s=re.sub(r'<link rel="stylesheet" href="[^\"]+">',lambda m:'<style>'+ (root/'assets/style.css').read_text()+'</style>',s)
 def js(m):
  x=(root/'assets'/m[1]).read_text()
  if m[1].startswith('discover.'):x=x.replace('location.search',json.dumps('?q='+query))
  return '<script>'+x+'</script>'
 return re.sub(r'<script src="(?:\.\./)?assets/([^"/]+)" defer></script>',js,s)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000});page.set_default_timeout(3000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(render('index.html'));page.get_by_role('button',name='Plan my family meals',exact=True).click();assert page.locator('#discover-query').input_value()=='Plan my family meals';assert page.locator('#discover-form').get_attribute('action')=='discover.html';assert page.locator('#discover-form').get_attribute('method')=='get'
 for query,expected in [('', 'Not sure'),('Plan my family meals','starting points'),('plan a vacation','starting points'),('zzzzzzzz','No direct match'),('RAG','starting points')]:
  page.set_content(render('discover.html',query));assert expected in page.locator('#discovery-summary').inner_text();assert page.locator('[data-discovery-card]:visible').count()>0
  if query=='Plan my family meals':assert page.locator('a[href="tools.html#recipe"]:visible').count()>0;page.evaluate('window.scrollTo({top:0,behavior:"instant"})');page.wait_for_timeout(600);page.screenshot(path=str(shots/'discovery.png'))
  if query=='plan a vacation':assert page.locator('a[href="tools.html#travel"]:visible').count()>0
  if query=='RAG':assert page.locator('a[href="articles/retrieval-augmented-generation.html"]:visible').count()>0
 page.set_content(render('learn.html'));assert page.locator('.academy-level').count()==8;assert page.locator('[data-lesson-mark]').count()==62;page.evaluate('window.scrollTo({top:0,behavior:"instant"})');page.wait_for_timeout(600);page.screenshot(path=str(shots/'academy.png'))
 page.set_content(render('articles/computer-vision.html'));assert page.locator('.academy-diagram .step').count()>=4;page.locator('details summary').click();assert page.locator('details').get_attribute('open') is not None;page.evaluate('window.scrollTo({top:0,behavior:"instant"})');page.wait_for_timeout(600);page.screenshot(path=str(shots/'vision-lesson.png'),full_page=True)
 page.set_content(render('articles/retrieval-augmented-generation.html'));page.evaluate('window.scrollTo({top:0,behavior:"instant"})');page.wait_for_timeout(600);page.screenshot(path=str(shots/'rag-lesson.png'),full_page=True)
 for w,h in [(390,844),(768,1024)]:
  page.set_viewport_size({'width':w,'height':h});page.set_content(render('discover.html','plan a vacation'));assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.evaluate('window.scrollTo({top:0,behavior:"instant"})');page.wait_for_timeout(600);page.screenshot(path=str(shots/f'discovery-{w}.png'));page.set_content(render('learn.html'));assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors
 print('PASS: rendered-page chip selection, native form attributes, five simulated URL queries, matching results, 62 lessons, eight modules, knowledge check, mobile/tablet overflow checks. Navigation and persistence not verified.');b.close()
