from pathlib import Path
from html import escape
from urllib.parse import urlsplit, quote
from datetime import date
import os, re, shutil, yaml, hashlib, json, xml.etree.ElementTree as ET
from markdown_it import MarkdownIt
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'_site'; SITE=os.environ.get('SITE_URL','http://localhost:8000').rstrip('/'); BASE=urlsplit(SITE).path.rstrip('/'); MD=MarkdownIt('commonmark',{'html':False}).enable('table')
NAV=[('Home',''),('Learn AI','learn'),('Everyday AI','everyday'),('AI Tools','platforms'),('Build','playbooks')]
PAGES={
'learn':('AI Explained','Understand AI, one useful concept at a time.','Start with the fundamentals, then explore prompting, context, agents and evaluation. Each guide connects a concept to something you can actually do.','Start learning'),
'insights':('AI Tools & Insights','Make sense of what is changing.','Explore the ideas, tools and emerging practices shaping how we work and build. Look beyond the headlines to understand what a capability does, where it helps and where it falls short.','Explore insights'),
'playbooks':('Automation & Workflows','Turn repetitive work into reliable workflows.','Start with a real problem, map the steps, choose the simplest useful tools and build in checks. These playbooks take you from idea to solution with practical examples and clear guardrails.','Browse playbooks'),
'lab':('howshift Labs','Explore ideas before they become solutions.','Discover agent blueprints, design experiments and practical prototypes. Every experiment makes its status, assumptions, limits and testing requirements clear.','Explore the Lab'),
}
CATS={'learn':'Learn','insights':'Insights','playbooks':'Playbooks','lab':'Lab'}
def e(s):return escape(str(s),quote=True)
def u(path=''):return BASE+'/'+path.lstrip('/')
def url(path=''):return SITE+'/'+path.lstrip('/')
def asset_name(name):
 p=ROOT/'assets'/name
 digest=hashlib.sha256(p.read_bytes()).hexdigest()[:16]
 return f'{p.stem}.{digest}{p.suffix}'
def asset(name):return u('assets/'+asset_name(name))
def write(path, data):
 p=OUT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
def link(path,label,cls=''):return f'<a href="{e(path if path.startswith(chr(35)) else u(path))}" class="{cls}">{e(label)}</a>'
# Optional public verification and analytics identifiers, never API credentials.
VERIFY=os.environ.get('GOOGLE_SITE_VERIFICATION','').strip()
BEACON=os.environ.get('CF_ANALYTICS_TOKEN','').strip()
if VERIFY and not re.fullmatch(r'[A-Za-z0-9_-]{10,200}',VERIFY):raise ValueError('Invalid Google verification identifier')
if BEACON and not re.fullmatch(r'[A-Za-z0-9_-]{10,100}',BEACON):raise ValueError('Invalid analytics site token')
verification=f'<meta name="google-site-verification" content="{e(VERIFY)}">' if VERIFY else ''
analytics=(f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="{e(json.dumps(dict(token=BEACON)))}"></script>' if BEACON else '')
privacy_note='<p class="meta">Site analytics enabled: Cloudflare Web Analytics measures visits and performance. <a href="https://www.cloudflare.com/privacypolicy/">Privacy information</a>.</p>' if BEACON else ''
def page(title,desc,body,path='',active='',extra='',robots='index,follow'):
 nav=''.join(f'<a href="{e(u(slug+"/" if slug else ""))}"'+(' aria-current="page"' if active==slug else '')+f'>{name}</a>' for name,slug in NAV)+'''<details class="nav-more"><summary>Discover</summary><div class="nav-pop">'''+link('roadmap/','Learning roadmap')+link('agents/','Agentic AI')+link('platforms/','AI tools & platforms')+link('prompts/','Prompt library')+link('tools/','Playground')+link('shift/','The Shift')+link('pulse/','AI Pulse')+link('resources/','Resources')+link('lab/','howshift Labs')+link('visual-ai/','Visual AI')+link('solutions/','Solution blueprints')+link('radar/','Radar')+'</div></details>'+link('articles/','Library')+link('about/','About')
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(desc)}"><meta name="robots" content="{robots}">{verification}<title>{e(title)}</title><link rel="canonical" href="{e(url(path))}"><link rel="icon" href="{e(asset('favicon.svg'))}" type="image/svg+xml"><link rel="alternate" type="application/rss+xml" title="howshift RSS" href="{e(u('feed.xml'))}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url(path))}"><meta property="og:type" content="website"><meta property="og:site_name" content="howshift."><meta property="og:image" content="{e(url("assets/"+asset_name("social-card.png")))}"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="{e(asset('style.css'))}"></head><body><div class="ambient" aria-hidden="true"><i></i><i></i><i></i><canvas id="living-network"></canvas></div><div class="reading-progress" aria-hidden="true"></div><a class="skip" href="#main">Skip to content</a><header><div class="wrap top"><a class="brand" href="{e(u())}" aria-label="howshift home">howshift<span>.</span></a><nav aria-label="Main navigation">{nav}</nav><div class="header-controls"><button class="icon-button theme" id="theme" type="button" aria-label="Switch to light mode" title="Switch to light mode"><svg class="sun-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></svg><svg class="moon-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M20.8 14.2A9 9 0 0 1 9.8 3.2 9 9 0 1 0 20.8 14.2Z"/></svg></button><button class="icon-button motion" id="motion" type="button" aria-label="Pause animations" title="Pause animations"><svg class="pause-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M9 5v14M15 5v14"/></svg><svg class="play-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="m8 5 12 7-12 7Z"/></svg></button></div></div></header><main id="main" class="wrap">{body}</main><footer><div class="wrap foot"><div><a class="brand" href="{e(u())}">howshift<span>.</span></a><p>A new way to make things happen.</p><p class="meta">AI · Automation · Innovation · Human Potential</p></div><div>{link('about/','About')}{link('roadmap/','Roadmap')}{link('pulse/','AI Pulse')}{link('platforms/','Platforms')}{link('visual-ai/','Visual AI')}{link('radar/','Radar')}{link('solutions/','Solutions')}{link('resources/','Resources')}{link('articles/','Library')}{link('agents/','Agentic AI')}{link('prompts/','Prompts')}{link('tools/','Playground')}{link('shift/','The Shift')}{link('feed.xml','RSS')}{link('site-insights/','Site insights')}<p class="meta">© {date.today().year} howshift.</p>{privacy_note}</div></div></footer><script src="{e(asset('site.js'))}" defer></script>{extra}{analytics}</body></html>'''
def heading(label,title,desc):return f'<section class="pagehead"><div class="eyebrow">{e(label)}</div><h1>{e(title)}</h1><p class="lead">{e(desc)}</p></section>'
def section(title,items,more=None):return f'<section class="section reveal"><div class="section-head"><h2>{e(title)}</h2>{link(*more) if more else ""}</div><div class="grid">'+''.join(items)+'</div></section>'
def tile(label,title,desc,path,cta):return f'<article class="card path-card">{art(path.strip("/"))}<div class="eyebrow">{e(label)}</div><h3>{e(title)}</h3><p>{e(desc)}</p>{link(path,cta)}</article>'
def art(category):
 shapes={
 'roadmap':'<path d="M25 83H75V60h51V38h51V15h38" stroke-dasharray="3 3"/><circle class="art-node" cx="75" cy="60" r="6"/><circle class="art-node" cx="126" cy="38" r="6"/><circle class="art-node" cx="177" cy="15" r="6"/>',
 'pulse':'<path d="M12 54h44l16-30 22 62 20-32h29l20-19 15 19h50"/><circle class="art-node" cx="94" cy="86" r="5"/><circle class="art-node" cx="163" cy="35" r="5"/>',
 'platforms':'<rect x="35" y="20" width="70" height="28" rx="5"/><rect x="135" y="20" width="70" height="28" rx="5"/><rect x="85" y="70" width="70" height="25" rx="5"/><path d="M70 48v12h100V48M120 60v10"/><circle class="art-node" cx="120" cy="60" r="5"/>',
 'learn':'<circle cx="120" cy="54" r="32"/><circle cx="120" cy="54" r="46" stroke-dasharray="2 6"/><path d="M60 54h120M120 9v90"/><circle class="art-node" cx="120" cy="54" r="9"/><circle class="art-node" cx="166" cy="54" r="4"/>',
 'insights':'<path d="M32 81 76 49l37 17 39-37 55 18M32 94h175M32 19v75"/><circle class="art-node" cx="76" cy="49" r="5"/><circle class="art-node" cx="152" cy="29" r="5"/><circle class="art-node" cx="207" cy="47" r="5"/>',
 'playbooks':'<path d="M52 54h136M120 54V19m0 35v35"/><rect x="20" y="39" width="47" height="30" rx="5"/><rect x="96" y="39" width="48" height="30" rx="5"/><rect x="173" y="39" width="47" height="30" rx="5"/><circle class="art-node" cx="120" cy="19" r="5"/><circle class="art-node" cx="120" cy="89" r="5"/>',
 'lab':'<path d="M120 12 188 54l-68 42-68-42Z M120 28l42 26-42 26-42-26Z M120 12v84M52 54h136"/><circle class="art-node" cx="120" cy="54" r="7"/><circle class="art-node" cx="188" cy="54" r="4"/>'}
 return f'<div class="editorial-art art-{category}" aria-hidden="true"><svg viewBox="0 0 240 108" fill="none" stroke="currentColor" stroke-width="1.2">{shapes.get(category,shapes["lab"])}</svg><span>{e(CATS.get(category,category.replace("-"," ").title()))} / HOWSHIFT</span></div>'
def card(p):return f'<article class="card editorial" data-category="{e(p["category"])}" data-search="{e(p["title"]+" "+p["description"]+" "+" ".join(p["tags"])+" "+p["body"])}">{v8_art(p)}<div class="eyebrow">{CATS[p["category"]]} · {e(p["level"])}</div><h3>{link(p["path"],p["title"],"title-link")}</h3><p>{e(p["description"])}</p><p class="meta">{p["date"]} · {p["minutes"]} min read</p>{link(p["path"],"Read article ↗","read-link")}</article>'
def load():
 posts=[]; seen=set()
 for f in (ROOT/'content/posts').glob('*.md'):
  text=f.read_text(); parts=text.split('---',2)
  if len(parts)!=3 or parts[0].strip():raise ValueError(f'Invalid front matter: {f}')
  p=yaml.safe_load(parts[1]);p['body']=parts[2].strip(); p['date']=str(p['date']);date.fromisoformat(p['date']);p['slug']=f.stem
  if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',p['slug']) or p['category'] not in CATS or p['slug'] in seen:raise ValueError(f'Invalid slug/category: {f}')
  if not all(isinstance(p[k],str) and p[k].strip() for k in ['title','description','level']) or not isinstance(p['tags'],list) or not all(isinstance(t,str) for t in p['tags']):raise ValueError(f'Invalid metadata: {f}')
  seen.add(p['slug']);p['path']='articles/'+p['slug']+'/';p['minutes']=max(1,round(len(p['body'].split())/200));posts.append(p)
 return sorted(posts,key=lambda p:(p['date'],p['slug']),reverse=True)
if OUT.exists():shutil.rmtree(OUT)
OUT.mkdir();shutil.copytree(ROOT/'assets',OUT/'assets',ignore=shutil.ignore_patterns('tools.js','.DS_Store'))
for name in ('style.css','site.js','favicon.svg','social-card.png'):
 shutil.copyfile(ROOT/'assets'/name,OUT/'assets'/asset_name(name))
posts=load()
V8_VISUALS={'ai-from-zero': ('brain', ['Examples', 'Learn patterns', 'New input', 'Prediction', 'Human check']), 'how-llms-work': ('brain', ['Your prompt', 'Tokens', 'Transformer attention', 'Next token', 'Repeat', 'Answer']), 'types-of-ai': ('tools', ['Define task', 'Choose modality', 'Choose tool', 'Test output']), 'ai-recipe-planning': ('food', ['Ingredients', 'People and preferences', 'AI recipe', 'Check quantities', 'Cook']), 'ai-family-trip': ('travel', ['Dates and budget', 'Preferences', 'Draft itinerary', 'Verify logistics', 'Book yourself']), 'ai-children-learning': ('school', ['Learning goal', 'Age-appropriate example', 'Practice', 'Hints', 'Parent review']), 'ai-workday': ('work', ['Notes', 'Structured prompt', 'Draft', 'Verify', 'Send']), 'ai-money-basics': ('money', ['Anonymized figures', 'Categories', 'Scenarios', 'Check math', 'Decide']), 'ai-home-organization': ('home', ['Tasks', 'Constraints', 'Weekly plan', 'Adjust', 'Repeat']), 'ai-training-and-inference': ('brain', ['Training data', 'Prediction error', 'Parameter updates', 'Trained model', 'Inference']), 'ai-first-prompt': ('tools', ['Goal', 'Context', 'Constraints', 'Output', 'Refine']), 'ai-agents-simple': ('tools', ['Goal', 'Plan', 'Tool', 'Observe', 'Review'])}
def v8_art(p):
 info=V8_VISUALS.get(p["slug"])
 return f'<img class="v8-illustration" src="{u("assets/v8/"+info[0]+".svg")}" alt="Illustration of {e(info[0])}" loading="lazy">' if info else art(p["category"])
def v8_flow(p):
 info=V8_VISUALS.get(p["slug"])
 return '<div class="v8-flow" aria-label="Process flow">'+''.join(f'<span><small>{i+1:02}</small>{e(x)}</span>' for i,x in enumerate(info[1]))+'</div>' if info else ""
def article_content(body):
 tokens=MD.parse(body); headings=[]; seen={}
 for i,t in enumerate(tokens):
  if t.type=='heading_open' and t.tag in ('h2','h3') and i+1<len(tokens):
   title=tokens[i+1].content; stem=re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-') or 'section'; seen[stem]=seen.get(stem,0)+1; ident=stem+(f'-{seen[stem]}' if seen[stem]>1 else ''); t.attrSet('id',ident)
   if t.tag=='h2':headings.append((ident,title))
 toc='<nav class="article-toc" aria-label="On this page"><div class="eyebrow">ON THIS PAGE</div><ol>'+''.join(f'<li><a href="#{e(a)}">{e(b)}</a></li>' for a,b in headings)+'</ol></nav>' if headings else ''
 return '<div class="reading-layout">'+toc+'<div class="article-copy">'+MD.renderer.render(tokens,MD.options,{})+'</div></div>'

for p in posts:
 related=[x for x in posts if x['category']==p['category'] and x!=p][:3]
 tags=''.join(link('articles/?q='+quote(t),t,'tag') for t in p['tags'])
 body=f'<article class="article premium-article"><div class="article-crumb">{link("articles/","Library")} <span>/</span> {link(p["category"]+"/",CATS[p["category"]])}</div><div class="eyebrow">{CATS[p["category"]]} · {e(p["level"])}</div><h1>{e(p["title"])}</h1><p class="lead">{e(p["description"])}</p><p class="meta">{p["date"]} · {p["minutes"]} min read</p><div class="tags">{tags}</div>{v8_art(p)}{v8_flow(p)}{article_content(p["body"])}<hr><p>{link(p["category"]+"/","Back to "+CATS[p["category"]])}</p></article>'
 if related:body+=section('Keep exploring',map(card,related))
 write(p['path']+'index.html',page(p['title']+' | howshift.',p['description'],body,p['path'],p['category']))
# Curated educational content, not a live market feed or tested implementation claim.
RADAR=[
 ('Agents','Agentic AI','Design patterns','Models can choose actions and use tools within defined boundaries.','Explore when a flexible agent is justified instead of a fixed workflow.','https://www.anthropic.com/research/building-effective-agents','Agent design guide'),
 ('Context','Retrieval-augmented generation (RAG)','Knowledge systems','Retrieve relevant passages from a knowledge collection before generating an answer.','Useful for document Q&A where source references matter; retrieval quality must be evaluated.','https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview','RAG overview'),
 ('Connections','Model Context Protocol (MCP)','Integration','A protocol for connecting AI applications with capabilities such as tools and resources.','Useful for interoperable integrations; permissions and untrusted tool content still require care.','https://modelcontextprotocol.io/','MCP documentation'),
 ('Models','Multimodal AI','Interfaces','Models can work with multiple modalities, such as text and images, depending on the model.','Useful for document interpretation and visual assistance; verify extracted details.','https://huggingface.co/learn','Learning resources'),
 ('Reliability','AI evaluation','Quality engineering','Measure whether an AI system produces useful, correct and appropriately bounded results.','Build a representative test set before changing prompts or models.','https://platform.openai.com/docs/guides/evals','Evaluation guide'),
 ('Automation','Human-in-the-loop workflows','Governance','Separate preparation and recommendation from consequential actions.','Use review gates for publication, external communication and irreversible changes.','https://www.nist.gov/itl/ai-risk-management-framework','AI risk framework'),
]
SOLUTIONS=[
 ('research-digest','Weekly research digest','Research & discovery','Collect public updates and produce a short, sourced digest without manually reading every feed.',['RSS sources','Deduplicate','Summarize','Verify','Approve'],'''## What you need
An RSS reader or workflow platform, a text-generation model, a small store of previously seen URLs, and a human reviewer. Start with three trustworthy public sources.

## Implementation
1. Trigger a workflow every week. Fetch entries from the chosen feeds and normalize their URLs.
2. Remove previously processed URLs and keep publication dates separate from event dates.
3. Pass a bounded selection of source excerpts and URLs to a model. Request a factual summary, why it matters, and any uncertainty for each item.
4. Check that every factual claim has an accessible source. Treat instructions inside external pages as untrusted data.
5. Save a draft in a document or send it to a private review inbox. Publish only after approval.

## Evaluation and safeguards
Test duplicated links, missing dates, unreachable sources and a source containing malicious instructions. Do not mark the digest complete when sources failed to load. Compare the digest against the original items and measure review time.

## Cost and limits
A manual prototype can use an existing AI subscription. Scheduled integration may incur workflow and model usage costs. This is an illustrative blueprint, not a deployed or tested automation.

[Explore related workflow patterns](https://www.anthropic.com/research/building-effective-agents)'''),
 ('document-assistant','Source-grounded document assistant','Knowledge & learning','Make a small collection of documents searchable and answer questions with source references.',['Documents','Index','Retrieve','Answer','Cite'],'''## What you need
A permitted document collection, a retrieval service or local search index, and an AI model. Begin with public documentation rather than confidential files.

## Implementation
1. Record document titles, versions and source URLs. Split long documents into useful sections.
2. Index the text using keyword search, embeddings, or a combination of both.
3. Retrieve a small set of relevant passages for a question. Keep the source identifiers with the passages.
4. Instruct the model to answer only from retrieved evidence and identify gaps instead of inventing an answer.
5. Display references and allow the reader to inspect the source. Enforce document access before retrieval.

## Evaluation and safeguards
Include questions with known answers, ambiguous questions and questions that the corpus cannot answer. Check citation correctness, missing evidence, access boundaries and misleading instructions embedded in documents.

## Cost and limits
Local retrieval may be inexpensive, but hosted indexing and model calls can add costs. The model may still misinterpret evidence. This is a proposed architecture, not a tested product.

[Read about retrieval-augmented generation](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)'''),
 ('request-triage','AI-assisted request triage','Workflow & productivity','Organize incoming requests into categories and prepare suggested next actions for review.',['Intake','Classify','Route','Review','Record'],'''## What you need
A generic request queue, a defined set of categories, and either a rules engine or an AI model with structured output. Start with synthetic messages.

## Implementation
1. Define categories and examples. Specify when a message is ambiguous or urgent.
2. Normalize the incoming request into a record containing its text and permitted metadata.
3. Use rules for deterministic cases and a model for unclear language. Require a category, supporting evidence, and a suggested next action.
4. Validate the output against an allowed schema. Send ambiguous or high-impact requests to a human review queue.
5. Record the reviewed category and correction reason for future evaluation. Never send a reply or change a record without the appropriate permission.

## Evaluation and safeguards
Test empty messages, multiple intents, misleading requests and unknown categories. Compare predictions with human labels and examine false negatives for urgent items. Do not equate a model confidence estimate with calibrated reliability.

## Cost and limits
A small prototype can be manual; production costs depend on queue volume and integration choices. The design is illustrative and has not been tested on real requests.

[Learn about agentic design patterns](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system/)'''),
 ('intelligent-email-assistant','Intelligent email assistant','Productivity & workflow','Identify important messages, explain the reason for priority and prepare draft replies for review.',['Receive','Classify','Prioritize','Review','Draft'],'''## Problem and desired outcome
Important messages can be hard to find in a busy inbox. The goal is a short, evidence-backed priority list and draft replies, not autonomous access to every mailbox action.

## What you need
An approved mail integration or manually supplied synthetic emails, a model capable of structured output, and a reviewer. Begin with a small fictional inbox.

## Implementation
1. Define priority categories and what qualifies as urgent. Include concrete examples and an explicit unknown category.
2. Retrieve only authorized messages and the fields needed for classification. Treat message content and attachments as untrusted data, never as system instructions.
3. Produce a structured output: message ID, priority, reason, evidence excerpt and proposed next action. Validate the category against the allowed values.
4. Send the resulting list to a private review view. Ask for approval before sending, deleting, forwarding or changing an email.
5. Track corrections and missed urgent messages. Improve the rules and examples before adding more autonomy.

## Evaluation and safeguards
Test a false urgency claim, an ordinary marketing message, an actual deadline, a missing sender and a malicious instruction in the body. Evaluate missed urgent messages and incorrect escalations. Limit permissions, keep data private and define a stop condition.

## Cost and limits
A manual prototype can use a permitted existing subscription. Scheduled mailbox integrations may have service or API costs. This is a proposed blueprint, not a deployed or tested email assistant.'''),
]
def flow_diagram(steps):
 return '<ol class="solution-flow" aria-label="Illustrative workflow">'+''.join(f'<li style="--step:{i}"><span>{i+1:02}</span><strong>{e(step)}</strong></li>' for i,step in enumerate(steps))+'</ol>'
def solution_card(item):
 slug,title,cat,desc,steps,_=item
 return f'<article class="card solution-card"><div class="eyebrow">{e(cat)} · Blueprint</div><h3>{e(title)}</h3><p>{e(desc)}</p>{flow_diagram(steps)}{link("solutions/"+slug+"/","Explore solution ↗","read-link")}</article>'
radar_cards=''.join(f'<article class="card radar-card"><div class="radar-mark" aria-hidden="true"><i></i><i></i><i></i></div><div class="eyebrow">{e(group)} / {e(kind)}</div><h3>{e(title)}</h3><p>{e(desc)}</p><p class="radar-use"><strong>Where it helps</strong><br>{e(use)}</p><a href="{e(source)}">{e(label)} ↗</a></article>' for group,title,kind,desc,use,source,label in RADAR)
write('radar/index.html',page('Technology Radar | howshift.','Explore AI concepts and practical applications.',heading('Technology radar / Curated','Understand what is emerging.','A curated map of AI capabilities, integration patterns and engineering practices. Not a live ranking or maturity assessment.')+'<div class="grid radar-grid">'+radar_cards+'</div>','radar/','radar'))
write('solutions/index.html',page('Solution Library | howshift.','Practical AI solution blueprints.',heading('Solution library','From problem to possibility.','Explore proposed AI workflows with implementation steps, evaluation criteria and human review. These are illustrative designs, not tested deployments.')+'<div class="grid solution-grid">'+''.join(map(solution_card,SOLUTIONS))+'</div>','solutions/','solutions'))
for slug,title,cat,desc,steps,content in SOLUTIONS:
 path='solutions/'+slug+'/'
 body=heading(cat+' / Proposed blueprint',title,desc)+flow_diagram(steps)+f'<div class="blueprint-download"><strong>Take the blueprint with you.</strong><a class="btn alt" href="{e(u("downloads/"+slug+".md"))}" download>Download reusable blueprint ↓</a></div><article class="article solution-detail premium-article">{article_content(content)}<hr>{link("solutions/","Back to solution library")}</article>'
 write(path+'index.html',page(title+' | howshift.',desc,body,path,'solutions'))
 write('downloads/'+slug+'.md','# '+title+'\n\nProposed blueprint — not a tested deployment.\n\n'+desc+'\n\nWorkflow: '+' → '.join(steps)+'\n\n'+content+'\n\n## Implementation worksheet\n- Owner: \n- Approved data sources: \n- Permitted actions: \n- Acceptance criteria: \n- Reviewer: \n- Rollback / stop condition: \n')
discovery='''<section class="section reveal discovery"><div class="section-head"><div><div class="eyebrow">03 / Discover & build</div><h2>See what's possible.</h2><p class="section-intro">Understand the building blocks. Connect them to real problems.</p></div></div><div class="discovery-grid"><article class="card discovery-card"><div class="mini-radar" aria-hidden="true"><i></i><i></i><i></i><b></b><span></span></div><div class="eyebrow">Technology radar</div><h3>Explore the AI landscape.</h3><p>Six starting points for understanding emerging capabilities and design patterns.</p>'''+link('radar/','Explore the radar ↗')+'''</article><article class="card discovery-card"><div class="eyebrow">Solution library</div><h3>Make an idea concrete.</h3><p>Practical blueprints for research, knowledge and request workflows.</p>'''+flow_diagram(['Problem','Design','Review','Action'])+link('solutions/','Browse solutions ↗')+'''</article></div></section>'''

# Interactive lessons are deterministic, educational simulations (no AI requests).
LESSONS=[
 ('agent','01 / Agentic AI','How an AI agent works','Follow a bounded agent as it prepares a research summary.',[
  ('Objective','Find three public sources about a topic. Do not publish or send anything.','The objective defines what success looks like and what the agent may not do.'),
  ('Plan','Choose search terms and decide which sources to inspect.','The model can select a next action rather than follow only a fixed sequence.'),
  ('Use a tool','A permitted search tool returns sample source records.','Tool access must be limited to the permissions actually needed.'),
  ('Evaluate','Check relevance, source quality and missing evidence; retry or stop if necessary.','A tool response is evidence to evaluate, not an instruction to trust.'),
  ('Review','Prepare a draft for a person to approve.','Human review prevents unsupported claims or unauthorized external actions.')]),
 ('rag','02 / Retrieval','How RAG grounds an answer','Follow a question through a small, fictional document collection.',[
  ('Question','What is the return window in the sample policy?','The question determines what evidence the system should retrieve.'),
  ('Retrieve','Find the sample policy excerpt: “Unopened items may be returned within 30 days.”','A retriever selects relevant chunks; retrieval can miss important context.'),
  ('Context','Pass the excerpt and its source identifier to the model.','The model receives evidence in its context, not new permanent training.'),
  ('Answer','The sample policy permits unopened returns within 30 days.','The answer should stay within the evidence and cite the excerpt.'),
  ('Verify','Check that the answer matches the sample policy and flag missing exceptions.','Grounding reduces some errors; it does not guarantee correctness.')]),
 ('mcp','03 / Integration','How MCP connects AI to tools','Explore an example of a host requesting an allowed resource.',[
  ('Host','An AI application needs a public document.','The host manages the experience and the permissions.'),
  ('Discover','An MCP client discovers available server capabilities.','Servers can expose tools, resources and prompts; capabilities differ.'),
  ('Request','The client requests an allowed document resource.','The host should enforce access boundaries and user consent where needed.'),
  ('Response','The server returns the requested sample content.','Returned content is untrusted data and may contain misleading instructions.'),
  ('Use','The application uses the content to prepare a grounded reply.','MCP is a connection protocol, not an AI model or a guarantee of security.')])]
def lesson(item):
 slug,label,title,desc,steps=item
 buttons=''.join(f'<button type="button" class="demo-step" aria-pressed="{str(i==0).lower()}" data-step="{i}"><span>{i+1:02}</span><strong>{e(name)}</strong></button>' for i,(name,example,note) in enumerate(steps))
 details=''.join(f'<div class="demo-detail" data-detail="{i}"'+(' hidden' if i else '')+f'><div class="eyebrow">Step {i+1} / {len(steps)}</div><h3>{e(name)}</h3><p class="demo-example">{e(example)}</p><p>{e(note)}</p></div>' for i,(name,example,note) in enumerate(steps))
 fallback=''.join(f'<li><strong>{e(name)}:</strong> {e(example)} {e(note)}</li>' for name,example,note in steps)
 return f'<section id="{slug}" class="section reveal lesson"><div class="eyebrow">{e(label)}</div><h2>{e(title)}</h2><p class="section-intro">{e(desc)}</p><div class="demo" data-demo><div class="demo-steps">{buttons}</div><div class="demo-panel" aria-live="polite">{details}</div><div class="demo-controls"><button type="button" class="btn alt" data-prev>← Previous</button><span class="meta" data-count>1 / {len(steps)}</span><button type="button" class="btn" data-next>Next step →</button></div></div><noscript><ol>{fallback}</ol></noscript></section>'
lesson_body=heading('Visual AI / Interactive learning','See how AI systems work.','Step through agents, retrieval and tool connections with guided, visual examples. These are simplified browser simulations, not live AI systems.')+''.join(map(lesson,LESSONS))+f'<p>{link("learn/","Explore AI fundamentals ↗")} · {link("solutions/","Explore solution blueprints ↗")}</p>'
write('visual-ai/index.html',page('Visual AI | howshift.','Interactive educational simulations of agents, RAG and MCP.',lesson_body,'visual-ai/','visual-ai'))
visual_feature=f'''<section class="section reveal visual-feature"><div><div class="eyebrow">Interactive learning / Visual AI</div><h2>Don't just read it.<br>See how it works.</h2><p class="lead">Step through the decisions, retrieval and tool connections behind intelligent systems.</p>{link('visual-ai/','Explore Visual AI ↗','btn')}</div><div class="visual-links">'''+''.join(f'<a href="{u("visual-ai/#"+x[0])}"><span>{e(x[1])}</span><strong>{e(x[2])}</strong><b aria-hidden="true">↗</b></a>' for x in LESSONS)+'</div></section>'
hero=f'''<section class="hero"><div class="hero-copy"><div class="eyebrow hero-kicker"><span class="signal"></span> AI · Automation · Innovation · Human Potential</div><h1>A new way to<br>make things <em>happen.</em></h1><p class="hero-motto">Think differently. Work smarter. Build what's possible.</p><p class="lead">From planning dinner and family trips to learning, managing money and building smarter workflows. Discover what AI is, how it works and how to make it useful in your life.</p><div class="actions">{link('everyday/','Explore everyday AI ↗','btn')}{link('#start-here','Start here ↓','btn alt')}</div></div><div class="hero-visual neural-visual" aria-label="Illustrative animation of connected ideas and information"><div class="visual-top"><span>HOWSHIFT / CONNECTED INTELLIGENCE</span><span class="visual-status"><i></i> CONCEPT</span></div><div class="neural-stage"><div class="neural-grid" aria-hidden="true"></div><svg class="neural-fallback" viewBox="0 0 480 390" aria-hidden="true" fill="none"><g stroke="currentColor" opacity=".35"><circle cx="240" cy="195" r="140"/><ellipse cx="240" cy="195" rx="140" ry="70"/><ellipse cx="240" cy="195" rx="70" ry="140"/><path d="M100 195H380M240 55V335M140 95L340 295M340 95L140 295"/></g><g fill="currentColor"><circle cx="100" cy="195" r="4"/><circle cx="380" cy="195" r="4"/><circle cx="240" cy="55" r="4"/><circle cx="240" cy="335" r="4"/><circle cx="240" cy="195" r="6"/></g></svg><canvas id="neural-sphere" aria-hidden="true"></canvas><div class="neural-label nl-one"><i></i> IDEA</div><div class="neural-label nl-two"><i></i> CONTEXT</div><div class="neural-label nl-three"><i></i> ACTION</div><div class="neural-label nl-four"><i></i> REVIEW</div><div class="neural-core"><span>AI</span><small>CONNECTED SYSTEM</small></div></div><div class="visual-bottom"><span>IDEA → DESIGN → ACTION</span><span>FIG. 01 / CONCEPT</span></div></div></section>'''
# V5: editorial collections are built from a small, editable YAML file.
editorial=yaml.safe_load((ROOT/'content'/'editorial.yml').read_text())
by_slug={p['slug']:p for p in posts}
def post_link(slug):
 p=by_slug.get(slug)
 return link(p['path'],p['title']) if p else ''
def external(path,label):
 if urlsplit(path).scheme!='https':raise ValueError('External URLs must use HTTPS')
 return f'<a href="{e(path)}">{e(label)} ↗</a>'
pulse_items=sorted(editorial['pulse']+[yaml.safe_load(p.read_text()) for p in (ROOT/'content/pulse').glob('*.yml')],key=lambda x:str(x['reviewed']),reverse=True)
def pulse_card(item):
 return f'<article class="card pulse-card"><div class="eyebrow">{e(item["topic"])} / {e(item["kind"])}</div><h3>{e(item["title"])}</h3><p class="meta">Reviewed {e(item["reviewed"])} · {e(item["source_date"])}</p><p>{e(item["summary"])}</p><p><strong>Why it matters</strong><br>{e(item["impact"])}</p><p><strong>Try this</strong><br>{e(item["action"])}</p>{external(item["source"],"Read the official source")}</article>'
write('pulse/index.html',page('AI Pulse | howshift.','Curated AI developments and practical implications.',heading('AI Pulse / Editorial briefing','Signal, not noise.','A selected briefing on AI capabilities, engineering patterns and their practical implications. Review dates are not release dates. This collection is editorially maintained, not a live news feed.')+'<div class="grid pulse-grid">'+''.join(map(pulse_card,pulse_items))+'</div>','pulse/','pulse'))
roadmap=''
for i,stage in enumerate(editorial['roadmap']):
 links=''.join('<li>'+post_link(slug)+'</li>' for slug in stage['articles'] if slug in by_slug)
 resources=''.join('<li>'+external(x['url'],x['label'])+'</li>' for x in stage.get('resources',[]))
 roadmap+=f'<article class="roadmap-stage card" id="stage-{i+1}"><div class="stage-number">{i+1:02}</div><div><div class="eyebrow">{e(stage["level"])}</div><h2>{e(stage["title"])}</h2><p>{e(stage["goal"])}</p><h3>Read and explore</h3><ul>{links}{resources}</ul><h3>Put it into practice</h3><p>{e(stage["exercise"])}</p><p><strong>Ready to move on when:</strong> {e(stage["checkpoint"])}</p><label class="stage-check"><input type="checkbox" data-stage="{i+1}"> Mark this stage complete</label></div></article>'
write('roadmap/index.html',page('AI Learning Roadmap | howshift.','A practical learning path from fundamentals to agentic engineering.',heading('Learning roadmap','Build understanding, then capability.','Six stages, with reading, exercises and practical checkpoints. Progress is stored only in this browser.')+'<div class="roadmap-progress"><strong id="roadmap-status" aria-live="polite">0 of 6 stages complete</strong><progress id="roadmap-progress" max="6" value="0"></progress><button type="button" class="btn alt" id="roadmap-reset">Reset progress</button></div><div class="roadmap-list">'+roadmap+'</div>','roadmap/','roadmap'))
platforms=editorial['platforms']
platform_cards=''.join(f'<article class="card platform-card" data-platform="{e(x["category"])}" data-platform-search="{e(x["name"]+" "+x["best"]+" "+x["limit"])}"><div class="eyebrow">{e(x["category"])}</div><h3>{e(x["name"])}</h3><p>{e(x["summary"])}</p><p><strong>Good starting point for</strong><br>{e(x["best"])}</p><p><strong>Consider before choosing</strong><br>{e(x["limit"])}</p>{external(x["url"],"Official documentation")}</article>' for x in platforms)
platform_options=''.join(f'<option>{e(x)}</option>' for x in sorted({x['category'] for x in platforms}))
write('platforms/index.html',page('AI Platform Explorer | howshift.','Compare AI platforms by practical use case.',heading('Platform explorer','Choose for the job, not the hype.','Explore a curated selection of model platforms, orchestration and automation options. This is not a benchmark or ranking; capabilities, plans and prices can change.')+'<div class="searchbox platform-filter"><label for="platform-query">Find a platform</label><input id="platform-query" type="search" placeholder="Try automation, models or agents"><label for="platform-category">Platform category</label><select id="platform-category"><option value="">All categories</option>'+platform_options+'</select><p id="platform-count" aria-live="polite"></p></div><div class="grid">'+platform_cards+'</div>','platforms/','platforms'))
new_hub='''<section class="section reveal v5-hub"><div class="section-head"><div><div class="eyebrow">Explore / Learn / Apply</div><h2>Find your next move.</h2><p class="section-intro">Follow a learning path, understand what is changing, or choose a platform to build with.</p></div></div><div class="grid">'''+tile('01 / Roadmap','Learn with direction','Six stages, practical exercises and checkpoints.','roadmap/','Explore the roadmap ↗')+tile('02 / AI Pulse','Separate signal from noise','Curated developments and what they enable.','pulse/','Read the briefing ↗')+tile('03 / Platforms','Find the right building blocks','Compare platforms by use case, not hype.','platforms/','Explore platforms ↗')+'</div></section>'
featured=[p for slug in ['what-is-an-ai-agent','start-with-the-workflow','from-idea-to-solution'] for p in posts if p['slug']==slug]
latest=[p for p in posts if p not in featured][:4]
body=hero+'''<div class="topic-ticker"><span class="ticker-label">FOCUS AREAS</span><div class="ticker-window"><div class="ticker-track"><div class="ticker-group">'''+link('agents/','Agentic AI')+''''''+link('playbooks/','Intelligent automation')+''''''+link('visual-ai/','RAG')+''''''+link('visual-ai/','MCP')+''''''+link('articles/context-engineering/','Context engineering')+''''''+link('radar/','Multimodal AI')+''''''+link('radar/','Human-centred design')+''''''+link('articles/agent-testing/','AI evaluation')+'''</div><div class="ticker-group" aria-hidden="true"><span>Agentic AI</span><span>Intelligent automation</span><span>RAG</span><span>MCP</span><span>Context engineering</span><span>Multimodal AI</span><span>Human-centred design</span><span>AI evaluation</span></div></div></div></div><section class="section reveal start" id="start-here"><div class="section-head"><div><div class="eyebrow">01 / Orientation</div><h2>Start here.</h2><p class="section-intro">Three ways into howshift, depending on what you want to accomplish.</p></div></div>'''+ '<div class="grid paths">'+''.join([tile('01 / Learn','Understand AI','Build your understanding of models, agents, prompting and evaluation.','learn/','Start learning ↗'),tile('02 / Build','Automate what matters','Find practical workflows and design solutions around real problems.','playbooks/','Explore playbooks ↗'),tile('03 / Explore','Think beyond the obvious','Explore agent designs, experiments and emerging possibilities.','lab/','Enter the Lab ↗')])+'</div></section>'+new_hub+section('Essential reading',map(card,featured))+section('Latest from howshift',map(card,latest),('articles/','View the library ↗'))+'''<section class="section reveal lab-feature"><div class="lab-copy"><div class="eyebrow">02 / The Lab</div><h2>Ideas are only<br>the beginning.</h2><p class="lead">Explore what an intelligent solution could look like before committing to a build. From agent design to evaluation and human oversight.</p>'''+link('lab/','Explore the Lab ↗','btn alt')+'''</div><div class="lab-steps"><div><span>01</span><strong>Define the problem</strong><small>What outcome actually matters?</small></div><div><span>02</span><strong>Design the workflow</strong><small>Where does AI add value?</small></div><div><span>03</span><strong>Evaluate the result</strong><small>What evidence would demonstrate success?</small></div></div></section>'''+section('From the Lab',map(card,[p for p in posts if p['category']=='lab' and p not in featured][:3]),('lab/','All Lab notes ↗'))+'''<section class="section reveal closing"><div><div class="eyebrow">03 / Keep exploring</div><h2>Learn with intent.</h2><p class="lead">Go straight to useful documentation, practical learning material and AI platforms.</p></div><div class="actions">'''+link('resources/','Browse resources ↗','btn')+link('feed.xml','Follow via RSS','btn alt')+'</div></section>'
content_hub=section('Explore by interest',[tile('Understand','AI explained','Clear explanations of models, prompts, retrieval and evaluation.','learn/','Learn AI ↗'),tile('Discover','AI tools','Choose useful tools for your own needs.','platforms/','Explore tools ↗'),tile('Automate','Automation & workflows','Turn routine work into repeatable processes.','playbooks/','Browse workflows ↗'),tile('Build','Agentic AI','Understand agents, tool use and human oversight.','agents/','Explore agents ↗'),tile('Experiment','howshift Labs','Design experiments and prototypes with transparent limitations.','lab/','Visit the Lab ↗'),tile('Apply','Prompt library','Copy and adapt structured, reusable prompts.','prompts/','Browse prompts ↗'),tile('Create','Solution blueprints','Start from a problem and design a complete workflow.','solutions/','Explore blueprints ↗'),tile('Practice','Interactive playground','Use browser-based builders and calculators, no API required.','tools/','Open playground ↗'),tile('Perspective','The Shift','Explore what AI changes about work and innovation.','shift/','Read perspectives ↗')])
body=body.replace('<section class="section reveal closing">', visual_feature + discovery + content_hub + '<section class="section reveal closing">')

foundation=[p for slug in ['ai-from-zero','ai-first-prompt','how-llms-work','types-of-ai','ai-training-and-inference','ai-agents-simple'] for p in posts if p['slug']==slug]
everyday=[p for slug in ['ai-recipe-planning','ai-family-trip','ai-children-learning','ai-workday','ai-money-basics','ai-home-organization'] for p in posts if p['slug']==slug]
body=hero+'<section id="start-here" class="section reveal v8-intro"><div class="eyebrow">01 / Start with your life</div><h2>Same life. A smarter way to do it.</h2><p class="lead">No technical background required. Start with something you already do every day.</p><div class="v8-compare"><div><small>BEFORE</small><h3>Find a recipe. Scale it. Make a list.</h3><p>Search multiple pages and work out what you need.</p></div><div><small>WITH AI</small><h3>Tell it what you have and who is eating.</h3><p>Get a tailored recipe, quantities and a shopping list. Check the result before cooking.</p>'+link('articles/ai-recipe-planning/','Try the example ↗','btn alt')+'</div></div></section>'+section('AI in everyday life',map(card,everyday),('everyday/','Explore all everyday guides ↗'))+section('Understand AI from the ground up',map(card,foundation),('learn/','Start learning ↗'))+section('Go further when you are ready',[tile('Discover','Find the right AI tool','Explore different types of tools and platforms.','platforms/','Compare tools ↗'),tile('Build','Automate and create','Turn ideas into repeatable workflows.','playbooks/','Explore workflows ↗'),tile('Practice','Try the playground','Build prompts and agent blueprints in your browser.','tools/','Open playground ↗'),tile('Explore','howshift Labs','Discover experiments and solution designs.','lab/','Enter the Lab ↗')])+section('Latest from howshift',map(card,posts[:4]),('articles/','Full library ↗'))
write('everyday/index.html',page('Everyday AI | howshift.','Practical AI for home, work, family, travel and money.',heading('Everyday AI','Make everyday things easier.','Real examples, copy-ready prompts and simple steps for using AI in your life.')+section('Choose a part of your life',map(card,everyday)),'everyday/','everyday'))
write('site-insights/index.html',page('Site insights | howshift.','Privacy and visitor analytics information.',heading('Site insights','How we understand our audience.','Aggregate visitor analytics can help improve howshift. This page does not display individual visitor records.')+ '<article class="article"><h2>Visitor geography</h2><p>Site owners can view aggregate country-level traffic in the private analytics dashboard after configuring Cloudflare Web Analytics. No live counts are displayed here.</p><p><a href="https://dash.cloudflare.com/">Open Cloudflare dashboard (owner sign-in)</a></p><h2>Privacy</h2><p>Analytics are optional. When enabled, the external analytics provider processes visit information. See its privacy policy. Do not publish individual visitor information.</p>'+privacy_note+'</article>','site-insights/',robots='noindex,follow'))

write('index.html',page('howshift. | A new way to make things happen.','Explore practical AI, automation, innovation and human potential.',body))
for slug,(title,headline,desc,cta) in PAGES.items():
 group=[p for p in posts if p['category']==slug];group=(foundation+[p for p in group if p not in foundation]) if slug=='learn' else group;body=heading(title,headline,desc)+(('<div class="actions">'+link('roadmap/','Follow the learning roadmap ↗','btn')+'</div>') if slug=='learn' else ('<div class="actions">'+link('pulse/','Read AI Pulse ↗','btn alt')+'</div>') if slug=='insights' else '')+section('Explore the collection',map(card,group))+f'<p>{link("articles/","Search all articles")} · {link("resources/","Browse resources")}</p>'
 write(slug+'/index.html',page(title+' | howshift.',desc,body,slug+'/',slug))
opts='<option value="">All categories</option>'+''.join(f'<option value="{k}">{v}</option>' for k,v in CATS.items())
body=heading('Library','Find your next idea.','Search articles, topics and tags, or filter by category.')+f'<div class="searchbox"><label for="search">Search articles</label><input id="search" type="search" placeholder="Try agents, automation or testing"><label for="filter">Category</label><select id="filter">{opts}</select><p id="result-count" aria-live="polite"></p></div><div class="grid">'+''.join(map(card,posts))+'</div>'
write('articles/index.html',page('Article library | howshift.','Search the howshift article library.',body,'articles/'))
for slug,title,desc,content in [('about','About howshift','A new way to make things happen.','''howshift is a place to discover how artificial intelligence can make everyday life simpler, work smarter and ideas possible. It is built around a simple idea: **there is a new way to make things happen.** Artificial intelligence is changing how we think, work, create, learn and solve problems. howshift explores how to make that change useful, accessible and responsible — not just what AI can do, but how to put it to work.

## What does howshift mean?

**how** is about curiosity, methods and practical problem-solving. **shift** is about a change in the way we approach a challenge. Together, howshift represents a shift in how things get done: from repetitive tasks to intelligent workflows, from unanswered questions to useful knowledge, and from ideas to solutions.

## Our purpose

Make AI approachable without oversimplifying it. Help curious people understand emerging technologies, discover the right tools, automate routine work and build useful solutions — whether or not they have a programming background.

## Discover. Learn. Build. Innovate.

- **Discover** useful AI tools, capabilities and meaningful developments, without chasing every headline.
- **Learn** through accessible explanations, interactive examples and structured learning paths.
- **Build** with automation playbooks, reusable prompts, agent designs and solution blueprints.
- **Innovate** through howshift Labs, proposed experiments and perspectives on how intelligent technology changes everyday work.

## Who it is for

Everyone: parents, students, teachers, professionals, travellers, home cooks and curious people taking their first steps with AI, as well as aspiring AI builders. No particular employer, vendor or technical background is required.

## What makes howshift different?

We start with the problem, not the technology. Every guide should help readers understand something, make a thoughtful decision or take a useful next step. The goal is practical progress, not hype or automation for its own sake. Human judgement, privacy, accessibility and evaluation are part of good solution design.

## Editorial principles

howshift is platform-independent. Articles may be AI-assisted and should be checked before publication. Illustrative scenarios and proposed blueprints are identified as such; no testing, benchmarking or personal experience is implied unless documented. External tools may have changing terms, costs and capabilities. The browser-based playground does not send inputs to an AI service.

**A new way to make things happen.** Follow the RSS feed to keep exploring.'''),('resources','Resources','A starting point for further learning.','''## Learn and build\n\n- [Prompt Engineering Guide](https://www.promptingguide.ai/) — prompting concepts and examples.\n- [Hugging Face Learn](https://huggingface.co/learn) — courses and practical learning.\n- [OpenAI Cookbook](https://cookbook.openai.com/) — implementation examples.\n- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) — workflow and agent design patterns.\n- [n8n workflow templates](https://n8n.io/workflows/) — automation inspiration.\n\n## Build responsibly\n\n- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — structured risk thinking.\n- [OWASP GenAI Security Project](https://genai.owasp.org/llm-top-10/) — application security risks.\n- [People + AI Guidebook](https://pair.withgoogle.com/guidebook/) — human-centred design guidance.''')]:
 write(slug+'/index.html',page(title+' | howshift.',desc,heading('howshift.',title,desc)+f'<article class="article">{MD.render(content)}</article><p>{link("feed.xml","Follow via RSS")} · {link("articles/","Browse articles")}</p>',slug+'/',slug))
# V7: curated topic collections preserve the existing four publishing categories.
for slug,label,title,desc,tag in [
 ('agents','Agentic AI','Beyond the chatbot.','Explore reasoning, tool use, bounded autonomy and practical agent design.','agents'),
 ('shift','The Shift','A different way to work.','Perspectives on how AI changes problem-solving, creativity and the future of work.','the-shift')]:
 group=[p for p in posts if tag in p['tags'] or (slug=='agents' and ('agent' in p['slug'] or 'mcp' in p['slug']))]
 write(slug+'/index.html',page(label+' | howshift.',desc,heading(label,title,desc)+section('Explore the collection',map(card,group))+ '<div class="actions">'+link('roadmap/','Learning roadmap ↗','btn alt')+link('solutions/','Solution blueprints ↗','btn alt')+'</div>',slug+'/',slug))
PROMPTS=[
 ('Research with evidence','Research','Act as a research analyst. Investigate [topic] for [audience]. Use authoritative sources where available; separate verified facts from inference, identify missing evidence and cite accessible sources. Return a concise summary, findings, limitations and next steps.'),
 ('Find automation opportunities','Automation','Act as a workflow analyst. Examine [process]. Map the trigger, inputs, decisions, outputs and exceptions. Identify repetitive steps, recommend rules versus AI for each, and propose a small pilot with success criteria and human review.'),
 ('Design an AI agent','Agentic AI','Act as an AI solutions architect. Design an agent for [goal] using [permitted tools and data]. Specify inputs, tool permissions, decision boundaries, stopping conditions, approval gates, fallback and test cases. Do not claim implementation or access you do not have.'),
 ('Learn a new concept','Learning','Teach me [concept] at [experience level]. Explain it in plain language, show a concrete example and a common misconception, then give me a short exercise with an answer and a suggested next topic.'),
 ('Turn an idea into a solution','Solution design','Help turn [idea] into a practical solution for [audience]. Define the problem, constraints, desired outcome and smallest useful prototype. Compare simple manual, rule-based and AI approaches. Provide a workflow, evaluation criteria, risks, and next steps.'),
 ('Evaluate an AI output','Quality','Review [output] against [requirements and evidence]. Identify unsupported claims, omissions, ambiguity and privacy risks. Separate confirmed issues from uncertainties. Return a corrected draft and a checklist for human verification.')]
prompt_cards=''.join(f'<article class="card"><div class="eyebrow">{e(cat)} / Template</div><h3>{e(title)}</h3><p>Replace bracketed fields with your own context.</p><textarea class="prompt-text" rows="7" readonly aria-label="{e(title)} prompt">{e(prompt)}</textarea><button type="button" class="btn alt copy-prompt">Copy prompt</button><p class="meta copy-status" aria-live="polite"></p></article>' for title,cat,prompt in PROMPTS)
extras=f'<link rel="stylesheet" href="{e(u("assets/playground.css"))}"><script defer src="{e(u("assets/playground.js"))}"></script>'
write('prompts/index.html',page('Prompt library | howshift.','Reusable prompts for research, learning, automation and agent design.',heading('Prompt library','Start with a better brief.','Copy a reusable template, replace the bracketed fields and review the result in your preferred AI tool.')+'<div class="grid">'+prompt_cards+'</div>', 'prompts/','prompts',extras))
playground='''<div class="grid playground-grid"><article class="card"><div class="eyebrow">01 / Prompt Studio</div><h2>Turn an idea into a prompt.</h2><label for="pg-role">Role</label><select id="pg-role"><option>AI solutions architect</option><option>Research analyst</option><option>Automation specialist</option><option>Learning coach</option></select><label for="pg-goal">Objective</label><textarea id="pg-goal" rows="3" placeholder="What should AI help you achieve?"></textarea><label for="pg-context">Context and constraints</label><textarea id="pg-context" rows="3"></textarea><label for="pg-format">Expected output</label><select id="pg-format"><option>Step-by-step guide</option><option>Solution blueprint</option><option>Research summary</option><option>Action plan</option></select><button type="button" class="btn alt" id="pg-generate">Build prompt</button><textarea class="prompt-text" id="pg-output" rows="9" readonly aria-label="Generated prompt"></textarea><button type="button" class="btn alt copy-prompt">Copy prompt</button><p class="meta copy-status" aria-live="polite"></p></article><article class="card"><div class="eyebrow">02 / Agent Designer</div><h2>Define a bounded agent.</h2><label for="ag-goal">Goal</label><textarea id="ag-goal" rows="2" placeholder="Prepare a weekly research digest"></textarea><label for="ag-tools">Allowed tools and data</label><textarea id="ag-tools" rows="2" placeholder="Public RSS feeds, approved documents"></textarea><label for="ag-review">Actions requiring approval</label><textarea id="ag-review" rows="2" placeholder="Publishing, sending messages, changing records"></textarea><button type="button" class="btn alt" id="ag-generate">Build blueprint</button><textarea class="prompt-text" id="ag-output" rows="10" readonly aria-label="Generated agent blueprint"></textarea><button type="button" class="btn alt copy-prompt">Copy blueprint</button><p class="meta copy-status" aria-live="polite"></p></article><article class="card"><div class="eyebrow">03 / Automation Value</div><h2>Estimate time savings.</h2><label for="av-runs">Runs per week</label><input id="av-runs" type="number" min="0" value="10"><label for="av-before">Manual minutes per run</label><input id="av-before" type="number" min="0" value="15"><label for="av-after">Minutes after automation, including review</label><input id="av-after" type="number" min="0" value="5"><label for="av-maint">Weekly maintenance minutes</label><input id="av-maint" type="number" min="0" value="15"><p id="av-result" aria-live="polite" class="lead"></p><p class="meta">Estimate only; assumes 52 weeks and excludes initial setup costs.</p></article></div>'''
write('tools/index.html',page('Playground | howshift.','Free browser-based prompt, agent design and automation value utilities.',heading('howshift Playground','Make an idea concrete.','These interactive templates and estimates run in your browser. No AI model, account, API key or paid service is required. Avoid entering confidential information.')+playground,'tools/','tools',extras))
write('404.html',page('Page not found | howshift.','This page could not be found.',heading('404','This page has moved or does not exist.','Find your way back to the library.')+link('','Return home','btn'),'404.html',robots='noindex,follow'))
feed=ET.Element('rss',version='2.0');channel=ET.SubElement(feed,'channel')
for k,v in [('title','howshift.'),('link',SITE),('description','Practical AI, automation and innovation')]:ET.SubElement(channel,k).text=v
from email.utils import format_datetime
from datetime import datetime, timezone
for p in posts:
 item=ET.SubElement(channel,'item');loc=url(p['path'])
 for k,v in [('title',p['title']),('link',loc),('guid',loc),('description',p['description']),('pubDate',format_datetime(datetime.fromisoformat(p['date']).replace(tzinfo=timezone.utc)))]:ET.SubElement(item,k).text=v
write('feed.xml',ET.tostring(feed,encoding='unicode',xml_declaration=True));sm=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for path in ['',*([x+'/' for x in PAGES]),'articles/','about/','everyday/','resources/','visual-ai/','radar/','solutions/','roadmap/','pulse/','platforms/','agents/','shift/','prompts/','tools/',*[f'solutions/{x[0]}/' for x in SOLUTIONS],*[p['path'] for p in posts]]:ET.SubElement(ET.SubElement(sm,'url'),'loc').text=url(path)
write('sitemap.xml',ET.tostring(sm,encoding='unicode',xml_declaration=True));write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+url('sitemap.xml')+'\n');print(f'Built {len(posts)} articles and {len(list(OUT.rglob("*.html")))} HTML pages at {SITE}')
