// 포스터 시험: 진짜 기록 사본(review/ux2/tmp/poster/d.json)으로 날마다 결과 카드·포스터를 만들어 봄. 바깥 요청은 막음(가짜 기록이 안 섞이게). node design/poster/check.js
const path=require('path'),os=require('os'),fs=require('fs'),http=require('http')
const npx=path.join(os.homedir(),'AppData/Local/npm-cache/_npx'),dirs=[path.join(os.homedir(),'AppData/Roaming/npm/node_modules'),...(fs.existsSync(npx)?fs.readdirSync(npx).map(d=>path.join(npx,d,'node_modules')):[])]
let chromium;for(const d of dirs)for(const n of ['playwright-core','playwright'])if(!chromium)try{chromium=require(path.join(d,n)).chromium}catch(e){}
const R=path.join(__dirname,'../..'),O=path.join(R,'review/ux2/tmp/poster/'),D=JSON.parse(fs.readFileSync(O+'d.json','utf8'))
const TY={'.html':'text/html; charset=utf-8','.jpg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2'}
const sv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':TY[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0)
const cases={d27:s=>s.date==='2026-12-27',d26:s=>s.date==='2026-12-26',d24:s=>s.date==='2026-12-24',one:s=>s.date==='2026-12-24'&&s===D.sets.find(x=>x.date==='2026-12-24')}
;(async()=>{const b=await chromium.launch({channel:'chrome'}),base='http://127.0.0.1:'+sv.address().port+'/'
await Promise.all(Object.entries(cases).map(async([n,f])=>{
 const day=D.sets.filter(f),last=day[day.length-1].ts,sets=n==='one'?day:D.sets.filter(s=>s.ts<=last)
 const c=await b.newContext({viewport:{width:382,height:660},deviceScaleFactor:2,locale:'ko-KR',timezoneId:'Asia/Seoul'}),p=await c.newPage(),err=[];p.on('pageerror',e=>err.push(String(e)))
 let cut=false;await c.route('**/*',r=>{const u=r.request().url();return !u.startsWith(base)&&!u.startsWith('blob:')||cut&&u.includes('/poster/')?r.abort():r.continue()})
 await p.clock.setSystemTime(last+60000)
 await p.addInitScript(([s,l])=>{if(!localStorage.getItem('dumbbell-custom-v3')){localStorage.setItem('dumbbell-custom-v3',s);localStorage.setItem('dumbbell-ended',String(l))}},[JSON.stringify({...D,sets}),last])
 await p.goto(base);await p.waitForTimeout(900)
 await p.locator('#endBtn').click({timeout:5000});await p.waitForSelector('#shareShot img')
 const save=async k=>{await p.waitForFunction(k=>document.querySelector('#shareShot img')?.alt===k,k);const u=await p.locator('#shareShot img').evaluate(async i=>{const r=await fetch(i.src),a=new Uint8Array(await r.arrayBuffer());let s='';a.forEach(x=>s+=String.fromCharCode(x));return btoa(s)});return Buffer.from(u,'base64')}
 const A=await save('운동 결과 카드')
 if(n==='d24'){cut=true;await p.click('[data-kind=poster]');await p.waitForTimeout(700);console.log('그림 못 받을 때 →',await p.locator('#shareShot img').getAttribute('alt'),'|',await p.locator('#shareKind [aria-pressed=true]').innerText());cut=false}
 await p.click('[data-kind=poster]');const B=await save('운동 포스터');fs.writeFileSync(O+n+'.png',B)
 await p.waitForTimeout(300);if(n==='d27')await p.screenshot({path:O+'dlg.png'})
 if(n==='d27')console.log('가로 넘침, 새 단추 숨기면',await p.evaluate(()=>{const d=document.querySelector('#shareDlg'),s=document.querySelector('#shareKind');s.style.display='none';const v=d.scrollWidth-d.clientWidth;s.style.display='';return v}))
 const over=await p.evaluate(()=>{const d=document.querySelector('#shareDlg');return[d.scrollHeight-d.clientHeight,d.scrollWidth-d.clientWidth]})
 await p.click('[data-kind=card]');const A2=await save('운동 결과 카드')
 for(let i=0;i<3;i++){await p.click('[data-kind=poster]');await p.click('[data-kind=card]')}await p.click('[data-kind=poster]');await p.waitForTimeout(1200)
 if(!A.equals(A2)){fs.writeFileSync(O+n+'_a.png',A);fs.writeFileSync(O+n+'_b.png',A2)}
 console.log(n,day.length+'세트','카드 그대로',A.equals(A2),'넘침',over,'빨리 누름 사진 수',await p.locator('#shareShot img').count(),await p.locator('#shareSave').getAttribute('download'),'오류',err)
 await c.close()}));await b.close();sv.close()})().catch(e=>{console.error(e);process.exit(1)})
