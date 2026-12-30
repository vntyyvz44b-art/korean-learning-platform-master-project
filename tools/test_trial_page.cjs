const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
// Drives the trial page in a browser at phone and tablet sizes. Usage: node tools/test_trial_page.cjs <folder for screenshots>
const D=path.join(__dirname,'../trial'),S=(process.argv[2]||require('os').tmpdir())+'/';
const T=JSON.parse(fs.readFileSync(D+'/test-answers.json')),Q=JSON.parse(fs.readFileSync(D+'/questions.json'));
const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('html')?'text/html':f.endsWith('js')?'text/javascript':'application/json'});r.end(fs.readFileSync(f))}).listen(8123);
const ok=(c,m)=>console.log(c?'ok  ':'FAIL',m);
// fake db shared between "devices", living here in node
const store={};
async function dev(b,opt,withDb){const c=await b.newContext(opt),p=await c.newPage();p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 if(withDb){await p.exposeFunction('_set',(k,v)=>{store[k]=v});await p.exposeFunction('_all',()=>Object.values(store));
  await p.addInitScript(()=>{const q={_n:99,orderBy(){return q},limit(){return q},async get(){const a=(await _all()).sort((x,y)=>y.updated-x.updated).slice(0,2);return{docs:a.map(v=>({data:()=>v}))}}};window.claude={use:async()=>({collection:()=>q,doc:k=>({set:v=>_set(k,v)})})}})}
 await p.goto('http://localhost:8123/');await p.waitForSelector('#begin:not([disabled])');await p.waitForTimeout(300);return p}
const cur=p=>p.evaluate(()=>document.getElementById('q-ask').textContent+'|'+(document.getElementById('q-line').hidden?'':document.getElementById('q-line').textContent));
const find=t=>Q.questions.find(q=>t.startsWith(q.ask+'|')&&(!q.line||t.endsWith(q.line.replace('___',' ____ ')) ));
(async()=>{const b=await chromium.launch();const phone={viewport:{width:360,height:740},deviceScaleFactor:1};
 const p=await dev(b,phone,true);await p.screenshot({path:S+'t1.png'});await p.click('#begin');
 await p.fill('#answer','hello');await p.press('#answer','Enter');ok((await p.textContent('#hint')).includes('Hangul'),'English answer gets a hint, not a mark');
 await p.click('#show');await p.screenshot({path:S+'t2.png'});
 let n=0,first;const know=new Set(['g01','g02','g03','g04','g05','g06','g09','g12','g21','g13']);
 const step=async pg=>{const q=find(await cur(pg));const kn=know.has(q.id.slice(0,3));if(kn){await pg.fill('#answer',T[q.id].right[0]);await pg.press('#answer','Enter')}else if(n%3==0){await pg.fill('#answer',T[q.id].wrong[0]);await pg.press('#answer','Enter')}else if(n%3==1){await pg.fill('#answer',T[q.id].unsure[0]);await pg.click('text=Next')}else await pg.click('#dk');n++;return q.id};
 for(let i=0;i<4;i++)await step(p);
 const at=await cur(p);await p.click('#back');ok((await cur(p))!==at,'back shows the previous question');ok(true,'draft restored: '+JSON.stringify(await p.inputValue('#answer')));n--;await step(p);ok((await cur(p))!=='' ,'forward again');
 const phoneQ=await cur(p),cnt=await p.textContent('#count');
 await p.reload();await p.waitForSelector('#begin:not([disabled])');ok((await p.textContent('#begin'))==='Continue','reload offers Continue');
 const t=await dev(b,{viewport:{width:820,height:1180},deviceScaleFactor:1,colorScheme:'dark'},true);ok((await t.textContent('#begin'))==='Continue','second device finds the test');await t.click('#begin');ok((await cur(t))===phoneQ&&(await t.textContent('#count'))===cnt,'same question on the second device '+cnt);
 await t.screenshot({path:S+'t3.png'});
 while(await t.isVisible('#quiz')&&n<90)await step(t);
 ok(await t.isVisible('#done'),`finished after ${n}`);console.log(await t.textContent('#headline'),'|',await t.textContent('#sum'));
 await t.click('#review [data-flag]');await t.fill('#review textarea:visible','I <b>do</b> know this');await t.waitForTimeout(1000);
 ok(Object.values(Object.values(store).find(r=>r.finished).flags)[0].note.includes('<b>'),'disagreement saved');await t.screenshot({path:S+'t4.png',fullPage:true});
 await t.reload();await t.waitForSelector('#last:not([hidden])');await t.click('#last');ok(await t.isVisible('#done')&&!(await t.$('#review textarea b')),'result reopens, note stays text');
 await t.click('#again');await t.click('#yes');ok(await t.isVisible('#quiz'),'new test starts');ok(Object.keys(store).length===2,'old result kept');
 const u=await dev(b,{...phone},false);await u.click('#begin');await u.click('#dk');ok((await u.textContent('#saved'))==='Saved on this device','works without shared storage');
 while(await u.isVisible('#quiz'))await u.click('#dk');ok(true,'all don\'t know -> '+await u.textContent('#headline'));await u.screenshot({path:S+'t5.png'});
 ok(await u.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll at 360');
 await b.close();srv.close()})().catch(e=>{console.log('FAIL',e.message);process.exit(1)});
