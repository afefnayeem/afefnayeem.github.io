# Optional rendering test: pip install playwright; requires Chromium. Inlines built local assets for restricted environments.
from playwright.sync_api import sync_playwright
from pathlib import Path
import re,os
root=Path(__file__).resolve().parents[1]/'dist';out=Path(os.environ.get('HS_SCREENSHOTS',str(root.parent/'screenshots')));out.mkdir(exist_ok=True);results=[]
def rendered(path,hash=''):
 s=(root/path).read_text();s=re.sub(r'<link rel="stylesheet" href="[^"]+">',lambda m:'<style>'+ (root/'assets/style.css').read_text()+'</style>',s);s=re.sub(r'<script src="(?:\.\./)?assets/([^"/]+)" defer></script>',lambda m:'<script>'+ (root/'assets'/m[1]).read_text()+'</script>',s);return s
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),headless=True,args=['--no-sandbox']);context=browser.new_context(viewport={'width':1440,'height':1000});page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_default_timeout(3000)
 def load(path):
  # New page avoids stale listeners. about:blank storage is unavailable, so persistence not tested.
  global page
  page.close();page=context.new_page();page.set_default_timeout(3000);page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(rendered(path));page.wait_for_timeout(100)
 load('index.html');assert page.locator('html').get_attribute('data-theme')=='light';page.screenshot(path=str(out/'homepage-desktop.png'),full_page=True,animations='disabled');page.screenshot(path=str(out/'homepage-hero.png'),animations='disabled');assert page.locator('.orbit').evaluate('(e)=>getComputedStyle(e).animationName')=='spin';page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='dark';page.screenshot(path=str(out/'homepage-dark.png'),animations='disabled');page.locator('#theme').click();page.locator('#motion').click();assert page.locator('.orbit').evaluate('(e)=>getComputedStyle(e).animationName')=='none';page.locator('#motion').click();page.locator('#everyday').hover();assert page.locator('#mega').is_visible();results.append('Desktop: light default, dark toggle, animation CSS, pause, hover menu.')
 load('search.html');page.locator('#search-query').fill('budget');assert int(page.locator('#search-count').inner_text().split()[0])>0;page.locator('#search-category').select_option('Finance');assert page.locator('[data-search]:visible').count()>0;assert all(x=='Finance' for x in page.locator('[data-search]:visible').evaluate_all('(es)=>es.map(e=>e.dataset.category)'));results.append('Search and category filter.')
 load('tools.html');page.locator('[data-id=budget]').click();page.locator('#field-0').fill('4200');page.locator('#field-1').fill('1500');page.locator('#field-2').fill('1050');page.locator('#field-3').fill('250');page.locator('#field-4').fill('500');page.get_by_role('button',name='Generate result').click();assert '900.00' in page.locator('output').inner_text();page.screenshot(path=str(out/'budget-tool.png'),full_page=True,animations='disabled');results.append('Budget calculator 4200 - 3300 = 900.')
 # Tool selector uses history.replaceState; about:blank does not allow a URL path change, so test via same-origin fragment, which is allowed.
 for b in page.locator('#tool-nav button').all():
  b.click()
  for field in page.locator('#tool-host input,#tool-host textarea').all():field.fill('12' if field.get_attribute('type')=='number' else 'Sample')
  page.get_by_role('button',name='Generate result').click();assert 'Your result will appear' not in page.locator('output').inner_text()
 results.append('All 17 tool forms produce output with sample inputs (not exhaustive correctness tests).')
 load('learn.html');page.screenshot(path=str(out/'learn-ai.png'),full_page=True,animations='disabled');load('articles/what-happens-when-you-ask-an-ai-a-question.html');page.get_by_role('button',name='Highlight next stage').click();assert page.locator('#pipeline .active').count()==1;page.screenshot(path=str(out/'ai-lesson.png'),full_page=True,animations='disabled');load('articles/make-dinner-from-what-you-already-have.html');page.screenshot(path=str(out/'everyday-guide.png'),full_page=True,animations='disabled');results.append('Lesson diagram interaction and guide render.')
 for w,h in [(390,844),(768,1024)]:
  load('index.html');page.set_viewport_size({'width':w,'height':h});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.locator('#menu').click();assert page.locator('#nav').is_visible();page.locator('#everyday').click();assert page.locator('#mega').is_visible();page.locator('#menu').click();page.screenshot(path=str(out/f'homepage-{w}.png'),full_page=True,animations='disabled');results.append(f'{w}px viewport: no horizontal overflow, mobile menu and category expansion.')
  if w==390:page.screenshot(path=str(out/'homepage-mobile-hero.png'),animations='disabled')
 browser.close()
 print('Page errors:',errors);print('\n'.join(results));(root.parent/'docs/browser-results.txt').write_text('\n'.join(results)+'\nPage errors: '+repr(errors)+'\nDirect file and localhost navigation blocked by environment policy. Tests used inlined assets and set_content; real navigation, storage persistence and clipboard were not verified.\n')
