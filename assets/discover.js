(()=>{
 const q=new URLSearchParams(location.search).get('q')?.trim().slice(0,250)||'';
 const field=document.querySelector('#results-query');field.value=q;
 const rules=[['Learn',/\b(llm|rag|machine learning|neural networks?|tokens?|language models?|artificial intelligence|learn about ai|computer vision|how ai works|what is ai)\b/],['Education',/child|school|study|math|student|teacher|homework|tutor|worksheet/],['Home',/meal|cook|recipe|grocer|dinner|garden|clean|household|food/],['Travel',/vacation|holiday|travel|trip|flight|packing|itinerary/],['Finance',/budget|money|financ|saving|expense|bill|mortgage/],['Innovation',/automat|agent|workflow|build.*assistant|build.*ai/],['Business',/business|marketing|customer service|entrepreneur/],['Technology',/computer|laptop|smartphone|digital files|device|troubleshoot/],['Wellness',/health|wellness|sleep|fitness|exercise|medical|doctor/],['Shopping',/shop|product|compare|buy|purchase|review/],['Work',/email|work|meeting|spreadsheet|career|presentation|resume|interview/],['Creativity',/creat|artwork|image|story|music|design|video|draw|photo/]];
 const exact={'plan my family meals':'Home','help my child learn':'Education','make a budget':'Finance','write a better email':'Work','plan a vacation':'Travel','compare products':'Shopping','build an ai assistant':'Innovation','learn about ai':'Learn'};
 const low=q.toLowerCase();let area=exact[low]||rules.find(([a,r])=>r.test(low))?.[0];
 const terms=low.match(/[a-z0-9]+/g)?.filter(x=>!['a','an','the','to','how','my','i','for','with','of','and','in','me','can','help','want','ai','plan','make'].includes(x))||[];
 const groups={guide:6,tool:2,prompt:4,lesson:4};let shown=0,matched=0;
 const synonyms={vacation:['holiday','travel','trip'],meals:['meal','recipe','dinner','grocery'],child:['kids','children','student'],llm:['language model','transformer'],rag:['retrieval','knowledge'],image:['vision','multimodal','photo'],budget:['spending','expenses']};
 for(const [kind,limit] of Object.entries(groups)){
  const host=document.querySelector(`[data-result-group="${kind}"]`);const cards=[...host.querySelectorAll('[data-discovery-card]')];
  const ranked=cards.map((el,i)=>{let text=el.dataset.words.toLowerCase(),score=terms.reduce((n,t)=>n+([t,...(synonyms[t]||[])].some(w=>text.includes(w))?3:0),0);if(area&&el.dataset.area===area)score+=5;return {el,i,score}}).sort((a,b)=>b.score-a.score||a.i-b.i);
  let picks=q?ranked.filter(x=>x.score>0):ranked;if(q&&picks.length)matched+=picks.length;
  if(!picks.length&&kind==='lesson')picks=ranked.filter(x=>/what is artificial intelligence|prompt engineering|generative ai/i.test(x.el.dataset.words));
  if(!picks.length&&kind==='tool')picks=ranked.filter(x=>x.el.dataset.area==='Creativity');
  const chosen=new Set(picks.slice(0,limit).map(x=>x.el));ranked.forEach(({el})=>{el.hidden=!chosen.has(el);host.append(el)});shown+=chosen.size;
  if(!chosen.size){const msg=document.createElement('p');msg.textContent='No direct match in this section. Try a broader topic or explore the full library.';host.append(msg)}
 }
 document.querySelector('#discovery-summary').textContent=q?(matched?`${shown} starting points for “${q}”. Explore the suggestions below.`:`No direct match for “${q}”. Try the prompt builder, browse all categories, or use a broader search.`):'Not sure where to start? Here are some ideas to explore.';
})();
