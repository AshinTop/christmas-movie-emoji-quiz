from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import threading,json,sys,html,os
root=Path(__file__).resolve().parent
artifacts=root/'test-artifacts';artifacts.mkdir(exist_ok=True)
bank=[[q['emojis'],q['titleZh'],q['titleEn']] for q in json.loads((root/'services/questionBank.js').read_text().split('= ',1)[1].strip().rstrip(';'))]
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path.startswith('/host?'):
   from urllib.parse import parse_qs,urlsplit
   q=parse_qs(urlsplit(self.path).query);w=int(q['w'][0]);h=int(q['h'][0]);s=f'<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;background:#252525"><header style="height:36px;color:white">Crazy3D test host</header><iframe title="game" style="border:0;display:block;width:{w}px;height:{h}px" src="/index.html"></iframe></body></html>'.encode();self.send_response(200);self.send_header('Content-type','text/html');self.end_headers();self.wfile.write(s)
  else:super().do_GET()
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(root/'dist')));threading.Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}'
checks=[]; failures=[]
# Chromium's URL policy in the execution sandbox blocks even localhost. Inline the exact build assets
# in a real iframe; only storage is shimmed for the opaque srcdoc origin.
inline=os.environ.get('QUIZ_SRCDOC')=='1'
source=(root/'dist/index.html').read_text()
source=source.replace('<link rel="stylesheet" href="./quiz.css">','<style>'+(root/'dist/quiz.css').read_text()+'</style>')
source=source.replace('<script async src="https://www.googletagmanager.com/gtag/js?id=G-FYH1DCCV0N"></script>','')
js=(root/'dist/quiz.js').read_text().replace("import { QUESTION_BANK } from './services/questionBank.js';",(root/'dist/services/questionBank.js').read_text().replace('export const','const',1),1)
source=source.replace('<script type="module" src="./quiz.js"></script>','<script>const memory=new Map();Object.defineProperty(window,"localStorage",{value:{getItem:k=>memory.get(k)??null,setItem:(k,v)=>memory.set(k,String(v)),removeItem:k=>memory.delete(k)}});</script><script type="module">'+js+'</script>')
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None),args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in ([(320,300),(390,300),(390,460),(320,360),(390,400),(360,520)] if os.environ.get('QUIZ_COMPACT')=='1' else [(1280,720),(1000,520),(800,450),(640,360),(844,390),(390,844),(375,667),(360,520),(320,480),(320,360),(390,400),(320,300),(390,300),(390,460)]):
  for lang in ('en','zh'):
   ctx=browser.new_context(viewport={'width':w,'height':h+36},is_mobile=w<500,has_touch=w<500,accept_downloads=True)
   ctx.route('https://www.googletagmanager.com/**',lambda r:r.abort());p=ctx.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)));(p.set_content(f'<html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0"><div style="height:36px">Test host</div><iframe style="display:block;border:0;width:{w}px;height:{h}px" srcdoc="{html.escape(source,quote=True)}"></iframe></body></html>') if inline else p.goto(f'{url}/host?w={w}&h={h}'));f=p.frame_locator('iframe');f.locator('#ranked').wait_for();f.locator('#'+lang).click()
   def check(screen):
    d=f.locator('#app').evaluate('''el=>{let s=el.querySelector('.stage'),p=el.querySelector('.panel');let b=p.getBoundingClientRect();let controls=[...p.querySelectorAll('button,input')].map(x=>({id:x.id||x.textContent,r:x.getBoundingClientRect()}));return {stage:s.scrollHeight-s.clientHeight,panel:p.scrollHeight-p.clientHeight,horizontal:p.scrollWidth-p.clientWidth,overflow:controls.filter(x=>x.r.top<0||x.r.bottom>el.clientHeight+1||x.r.left<0||x.r.right>el.clientWidth+1).map(x=>x.id),h:el.clientHeight,panelH:b.height}}''')
    checks.append([w,h,lang,screen,d]);
    if d['stage']>1 or d['panel']>1 or d['horizontal']>1 or d['overflow']:failures.append(checks[-1])
   check('menu');f.locator('#name').fill('Test <&>');f.locator('#ranked').click();check('ranked');f.locator('#answer').fill('draft text');f.locator('#exit').click();f.locator('#cancel').click();assert f.locator('#answer').input_value()=='draft text';f.locator('#'+('zh' if lang=='en' else 'en')).click();assert f.locator('#answer').input_value()=='draft text';f.locator('#'+lang).click();q=f.locator('.clue').get_attribute('aria-label');row=next(x for x in bank if x[0]==q);f.locator('#answer').fill(row[1] if lang=='en' else row[2]);f.locator('#submit').click();assert f.locator('#score').inner_text()=='1';check('correct');f.locator('#next').click();f.locator('#answer').fill('never-a-real-movie-12345');f.locator('#submit').click();assert f.locator('#score').inner_text()=='1';check('wrong');f.locator('#next').click();f.locator('#skip').click();check('skip');f.locator('#next').click();f.locator('#exit').click();f.locator('#confirm').click();check('result');assert f.locator('.result-score').inner_text()=='1';f.locator('#review').click();assert f.locator('dialog .row').count()==3;f.locator('#close').click();f.locator('#board').click();assert 'Test <&>' in f.locator('dialog').inner_text();f.locator('#close').click();
   if (w,h,lang)==(390,844,'zh'):
    p.locator('iframe').screenshot(path=str(artifacts/'movie-quiz-result.png'))
    if not inline:
     with p.expect_download() as dl:f.locator('#save').click()
     assert dl.value.suggested_filename=='Christmas-Quiz-Result.png'
   f.locator('#home').click();f.locator('#practice').click();check('practice');
   if (w,h,lang)==(390,844,'zh'):p.locator('iframe').screenshot(path=str(artifacts/'movie-quiz-mobile.png'))
   if (w,h,lang)==(1280,720,'en'):p.locator('iframe').screenshot(path=str(artifacts/'movie-quiz-desktop.png'))
   for i in range(10):
    q=f.locator('.clue').get_attribute('aria-label');row=next(x for x in bank if x[0]==q);choice=f.locator('[data-option]').get_by_text(row[1 if lang=='zh' else 2].strip(),exact=True);assert choice.count()==1,(row,choice.count());choice.click();assert f.locator('#score').inner_text()==str(i+1);check('practice-feedback');f.locator('#next').click();
    if i<9:check('practice')
   assert f.locator('.result-score').inner_text()=='10';check('practice-result');f.locator('#board').click();assert f.locator('dialog .row').count()==1;assert f.locator('dialog .row').inner_text().endswith('1');f.locator('#close').click();assert not errs,errs;ctx.close();print(w,h,lang,'PASS gameplay',flush=True)
 browser.close()
print('LAYOUT',len(checks),'checks',len(failures),'failures')
print(json.dumps(failures[:35],ensure_ascii=False,indent=1));(artifacts/('test-compact-results.json' if os.environ.get('QUIZ_COMPACT')=='1' else 'test-results.json')).write_text(json.dumps({'checks':len(checks),'failures':failures},ensure_ascii=False));sys.exit(bool(failures))
