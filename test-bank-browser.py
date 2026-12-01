from pathlib import Path
from playwright.sync_api import sync_playwright
import html,json
root=Path(__file__).resolve().parent
src=(root/'dist/index.html').read_text().replace('<link rel="stylesheet" href="./quiz.css">','<style>'+(root/'dist/quiz.css').read_text()+'</style>').replace('<script async src="https://www.googletagmanager.com/gtag/js?id=G-FYH1DCCV0N"></script>','')
js=(root/'dist/quiz.js').read_text().replace("import { QUESTION_BANK } from './services/questionBank.js';",(root/'dist/services/questionBank.js').read_text().replace('export const','const',1),1)
qa=r'''
window.runBankQA=()=>{
 const ensure=(condition,message)=>{if(!condition)throw Error(message)};
 const stats={questions:uniqueBank.length,typed:0,choices:0,aliasChecks:0,layoutChecks:0,overflow:[]};
 const layout=(label,q)=>{stats.layoutChecks++;const stage=get('app').querySelector('.stage'),panel=get('app').querySelector('.panel'),box=get('app').getBoundingClientRect();const controls=[...panel.querySelectorAll('button,input')].filter(el=>{const b=el.getBoundingClientRect();return b.bottom>box.bottom+1||b.right>box.right+1||b.top<box.top-1||b.left<box.left-1});if(stage.scrollHeight-stage.clientHeight>1||panel.scrollHeight-panel.clientHeight>1||panel.scrollWidth-panel.clientWidth>1||controls.length)stats.overflow.push({label,title:q.titleEn,stage:stage.scrollHeight-stage.clientHeight,panel:panel.scrollHeight-panel.clientHeight,controls:controls.map(x=>x.textContent)})};
 for(const q of uniqueBank){for(const a of [q.titleEn,q.titleZh,...q.acceptableAnswers]){ensure(match(q,a),'alias failed '+a);ensure(uniqueBank.filter(x=>match(x,a)).length===1,'alias collision '+a);stats.aliasChecks++}for(let repeat=0;repeat<5;repeat++){const options=pickOptions(q);ensure(options.length===4&&options.filter(x=>x===q).length===1,'option count');ensure(new Set(options.map(x=>normalize(x.titleEn))).size===4&&new Set(options.map(x=>normalize(x.titleZh))).size===4,'duplicate option');ensure(options.filter(x=>match(q,x.titleEn)||match(q,x.titleZh)).length===1,'ambiguous option');stats.choices++}}
 get('ranked').click();clearInterval(timer);state.qs=[...uniqueBank];state.deadline=Date.now()+3600000;render();
 for(const q of uniqueBank){const el=get('answer');ensure(state.qs[state.index]===q,'question order');el.value=lang==='en'?q.titleZh:q.titleEn;el.dispatchEvent(new Event('input',{bubbles:true}));el.form.requestSubmit();ensure(state.feedback?.correct,'typed failed '+q.titleEn);stats.typed++;layout('typed feedback',q);get('next').click()}
 ensure(screen==='result'&&state.score===uniqueBank.length,'full score');get('home').click();get('practice').click();state.qs=[...uniqueBank];state.index=0;state.options=pickOptions(state.qs[0]);render();
 for(const q of uniqueBank){layout('choice options',q);const index=state.options.indexOf(q);ensure(index>=0,'missing correct choice');get('app').querySelector(`[data-option="${index}"]`).click();ensure(state.feedback?.correct,'choice failed '+q.titleEn);layout('choice feedback',q);get('next').click()}
 ensure(screen==='result'&&state.score===uniqueBank.length,'full choice score');return stats;
};'''
source=src.replace('<script type="module" src="./quiz.js"></script>','<script>const memory=new Map();Object.defineProperty(window,"localStorage",{value:{getItem:k=>memory.get(k)??null,setItem:(k,v)=>memory.set(k,String(v)),removeItem:k=>memory.delete(k)}});</script><script type="module">'+js+'\n'+qa+'</script>')
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(320,300),(390,460),(844,390),(1280,720)]:
  for lang in ['en','zh']:
   p=b.new_page(viewport={'width':w,'height':h},is_mobile=w<500,has_touch=w<500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(f'<meta name="viewport" content="width=device-width,initial-scale=1"><iframe style="position:absolute;inset:0;border:0;width:{w}px;height:{h}px" srcdoc="{html.escape(source,quote=True)}"></iframe>');f=p.frame_locator('iframe');f.locator('#ranked').wait_for();f.locator('#'+lang).click();result=f.locator('#app').evaluate('()=>window.runBankQA()');result.update(w=w,h=h,lang=lang,pageErrors=errors);results.append(result);print(w,h,lang,'typed',result['typed'],'options',result['choices'],'layout',result['layoutChecks'],'overflow',len(result['overflow']),'errors',errors,flush=True);p.close()
 b.close()
(root/'bank-test-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print('TOTAL',sum(r['typed'] for r in results),sum(r['choices'] for r in results),sum(r['layoutChecks'] for r in results),'overflow',sum(len(r['overflow']) for r in results));assert not any(r['overflow'] or r['pageErrors'] for r in results)
