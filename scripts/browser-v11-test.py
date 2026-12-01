from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit,unquote
import mimetypes,os
root=Path(__file__).resolve().parents[1];dist=root/'dist';out=Path(os.environ.get('HS_SCREENSHOTS',str(root.parent/'howshift-v11-screenshots')));out.mkdir(exist_ok=True)
import re,base64
# Inlined generated assets because this execution environment blocks navigations.
def rendered(path):
 s=(dist/path).read_text()
 s=re.sub(r'<link rel="stylesheet" href="[^"]+">',lambda m:'<style>'+ (dist/'assets/style.css').read_text()+'</style>',s)
 s=re.sub(r'<script src="(?:\.\./)?assets/([^"/]+)" defer></script>',lambda m:'<script>'+ (dist/'assets'/m[1]).read_text()+'</script>',s)
 s=re.sub(r'src="(?:\.\./)?assets/(category-[^"]+\.svg)"',lambda m:'src="data:image/svg+xml;base64,'+base64.b64encode((dist/'assets'/m[1]).read_bytes()).decode()+'"',s)
 return s
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox']);ctx=b.new_context(viewport={'width':1440,'height':1000},reduced_motion='no-preference');page=ctx.new_page();errors=[]
 def load(path):
  global page
  page.close();page=ctx.new_page();page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(rendered(path));page.wait_for_timeout(100)
 load('index.html');assert page.locator('html').get_attribute('data-theme')=='light';assert page.locator('.orbit').evaluate('(e)=>getComputedStyle(e).animationName')=='spin';page.screenshot(path=str(out/'homepage.png'),full_page=True,animations='disabled');page.screenshot(path=str(out/'hero.png'),animations='disabled');page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='dark';page.screenshot(path=str(out/'dark.png'),animations='disabled');page.locator('#theme').click();page.locator('#motion').click();assert page.locator('.orbit').evaluate('(e)=>getComputedStyle(e).animationName')=='none';page.locator('#motion').click();page.locator('#everyday').hover();assert page.locator('#mega').is_visible();page.locator('#discover-form button').click();assert 'Not sure where to start' in page.locator('#discover-results').inner_text();page.locator('#discover-query').fill('zzzzzz');page.locator('#discover-form button').click();assert 'no direct topic match' in page.locator('#discover-results').inner_text();page.locator('[data-tool=recipe]').click();assert page.locator('#discover-results a[href="tools.html#recipe"]').is_visible();page.locator('#discover-query').fill('plan a vacation');page.locator('#discover-form button').click();assert page.locator('#discover-results a[href="tools.html#travel"]').is_visible();page.screenshot(path=str(out/'discovery.png'),animations='disabled')
 load('about.html');assert 'Curious people.' in page.locator('main').inner_text();page.screenshot(path=str(out/'about.png'),full_page=True,animations='disabled')
 load('search.html');page.locator('#search-query').fill('transformer');assert page.locator('[data-search]:visible').count()>0
 load('tools.html');assert page.locator('#tool-nav button').count()==17
 for tool in page.locator('#tool-nav button').all():
  tool.click();assert page.get_by_role('heading',name='How to use this tool').is_visible();page.get_by_role('button',name='Try an example').click();assert 'Your result will appear' not in page.locator('output').inner_text()
 page.locator('[data-id=budget]').click();page.get_by_role('button',name='Try an example').click();assert 'Remaining: 900.00' in page.locator('output').inner_text();page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(out/'budget.png'),full_page=True,animations='disabled');page.locator('[data-id=productivity]').click();page.get_by_role('button',name='Try an example').click();assert '2.00 hours' in page.locator('output').inner_text();page.locator('[data-id=quiz]').click();page.get_by_role('button',name='Try an example').click();assert '3/3 correct' in page.locator('output').inner_text()
 load('learn.html');assert page.locator('#lesson-progress').count()==1;assert page.locator('.academy-level').count()==6;assert page.locator('[data-lesson-mark]').count()==46;page.screenshot(path=str(out/'academy.png'),animations='disabled')
 load('prompts.html');assert page.locator('.prompt-card:visible').count()==59;page.locator('#prompt-category').select_option('Business');assert page.locator('.prompt-card:visible').count()==3;page.locator('#prompt-category').select_option('');page.locator('#prompt-search').fill('vacation');assert page.locator('.prompt-card:visible').count()>0;page.screenshot(path=str(out/'prompts.png'),animations='disabled')
 load('lab.html');assert page.locator('#lab-nav button').count()==10
 for lab in page.locator('#lab-nav button').all():
  lab.click();page.get_by_role('button',name='Run experiment').click();assert len(page.locator('.lab-output').inner_text())>30
 page.get_by_role('button',name='Predict the next word').click();assert page.locator('.lab-bar').count()==4;page.screenshot(path=str(out/'lab.png'),animations='disabled');page.get_by_role('button',name='Simulate an AI agent').click();page.locator('.lab-controls select').nth(1).select_option('Rejected');assert 'Stop: rejected' in page.locator('.lab-output').inner_text()
 load('articles/plan-a-week-of-meals.html');assert 'Monday: chicken and rice' in page.locator('.worked-example').inner_text();page.screenshot(path=str(out/'article.png'),animations='disabled')
 load('articles/large-language-models.html');page.locator('details summary').click(force=True);assert page.locator('details').get_attribute('open') is not None

 load('saved.html');assert page.locator('#saved-empty').is_visible()
 for w,h in [(390,844),(768,1024)]:
  ctx.close();ctx=b.new_context(viewport={'width':w,'height':h});page=ctx.new_page();load('index.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.locator('#menu').click();assert page.locator('#nav').is_visible();page.locator('#everyday').click();assert page.locator('#mega').is_visible();page.locator('#menu').click();page.screenshot(path=str(out/f'home-{w}.png'),animations='disabled');load('tools.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');load('prompts.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');load('lab.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors
 print('PASS: light/dark toggle, motion, hover/menu, discovery topic matching, search, 17 instructions and example runs, budget/time/quiz results, saved/lesson progress UI, six Academy levels, 59 prompts and filters, 10 Lab simulations, sample agent rejection, guide output, knowledge-check reveal, desktop/tablet/mobile layout, no uncaught JS errors. Real navigation, persistent storage, clipboard not verified.');b.close()
