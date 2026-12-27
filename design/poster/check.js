// 결과 포스터 시험: 진짜 기록 사본(review/ux2/tmp/poster/d.json)으로 날마다 그려 봄 → out_<날>.png. 바깥 요청은 막음. node design/poster/check.js
const path=require('path'),os=require('os'),fs=require('fs'),http=require('http')
const npx=path.join(os.homedir(),'AppData/Local/npm-cache/_npx'),dirs=[path.join(os.homedir(),'AppData/Roaming/npm/node_modules'),...(fs.existsSync(npx)?fs.readdirSync(npx).map(d=>path.join(npx,d,'node_modules')):[])]
let chromium;for(const d of dirs)for(const n of ['playwright-core','playwright'])if(!chromium)try{chromium=require(path.join(d,n)).chromium}catch(e){}
const R=path.join(__dirname,'../..'),O=path.join(R,'review/ux2/tmp/poster/'),D=JSON.parse(fs.readFileSync(O+'d.json','utf8'))
const TY={'.html':'text/html; charset=utf-8','.jpg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2'}
const sv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':TY[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0)
// small: 27일 앞 5세트만 다음 날에 한 척 = 살살 한 날(불꽃이 작아야 함)
D.sets.push(...D.sets.filter(s=>s.date==='2026-12-27').slice(0,5).map(s=>({...s,ts:s.ts+864e5,date:'2026-12-28'})))
// gap: 여드레 쉬고 온 날
D.sets.push(...D.sets.filter(s=>s.date==='2026-12-28').map(s=>({...s,ts:s.ts+8*864e5,date:'2027-01-05'})))
// 요일 다 보기: 27일 기록을 월~토로 민 것은 아래 week
// lose: 하체를 4kg 가볍게 한 날(파랑이어야 함)
D.sets.push(...D.sets.filter(s=>s.date==='2026-12-27'&&(s.ex==='sumo'||s.ex==='rdl')).map(s=>({...s,w:s.w-4,ts:s.ts+10*864e5,date:'2027-01-06'})))
// best: 26일 횟수 운동을 2kg 더 무겁게 한 날(신기록 → 사자)
D.sets.push(...D.sets.filter(s=>s.date==='2026-12-26'&&!(s.s>0)&&s.w>0).map(s=>{const w=s.w+2,e=w*(30+s.r)/40;return{...s,w,C:undefined,P:e,Pr:e,ts:s.ts+13*864e5,date:'2027-01-08'}}))
const cases={best:s=>s.date==='2027-01-08',lose:s=>s.date==='2027-01-06',gap:s=>s.date==='2027-01-05',small:s=>s.date==='2026-12-28',d25:s=>s.date==='2026-12-25',d27:s=>s.date==='2026-12-27',d26:s=>s.date==='2026-12-26',d24:s=>s.date==='2026-12-24',one:s=>s.date==='2026-12-24'&&s===D.sets.find(x=>x.date==='2026-12-24')}
;(async()=>{const b=await chromium.launch({channel:'chrome'}),base='http://127.0.0.1:'+sv.address().port+'/'
const open1=async(sets,last,vp={width:382,height:660})=>{const c=await b.newContext({viewport:vp,deviceScaleFactor:2,locale:'ko-KR',timezoneId:'Asia/Seoul'}),p=await c.newPage(),st={err:[],cut:false};p.on('pageerror',e=>st.err.push(String(e)))
 await c.route('**/*',r=>{const u=r.request().url();return !u.startsWith(base)&&!u.startsWith('blob:')||st.cut&&u.includes('/poster/')?r.abort():r.continue()});await p.clock.setSystemTime(last+60000)
 await p.addInitScript(([s,l])=>{localStorage.setItem('dumbbell-custom-v3',s);localStorage.setItem('dumbbell-ended',String(l))},[JSON.stringify({...D,sets}),last]);await p.goto(base);await p.waitForTimeout(700);return{c,p,st}}
const img=p=>p.waitForSelector('#shareShot img').then(()=>p.locator('#shareShot img').evaluate(async i=>{const a=new Uint8Array(await(await fetch(i.src)).arrayBuffer());let s='';a.forEach(x=>s+=String.fromCharCode(x));return btoa(s)})).then(s=>Buffer.from(s,'base64'))
const S27=D.sets.filter(cases.d27),jobs=Object.entries(cases).map(([n,f])=>async()=>{
 const day=D.sets.filter(f),last=day[day.length-1].ts,{c,p,st}=await open1(n==='one'?day:D.sets.filter(s=>s.ts<=last),last)
 if(n==='d24'){st.cut=true;await p.click('#endBtn');await p.waitForFunction(()=>document.querySelector('#shareGo').textContent==='다시 받기');console.log('그림 못 받을 때 →',await p.locator('#shareSub').innerText(),'| 저장 단추 숨김',!(await p.locator('#shareSave').isVisible()));st.cut=false;await p.click('#shareGo')}else await p.click('#endBtn')
 const A=await img(p);fs.writeFileSync(O+'out_'+n+'.png',A);await p.waitForTimeout(200);if(n==='d26'||n==='d27')await p.screenshot({path:O+'dlg_'+n+'.png'})
 const over=await p.evaluate(()=>{const d=document.querySelector('#shareDlg');return[d.scrollHeight-d.clientHeight,d.scrollWidth-d.clientWidth]})
 await p.evaluate(()=>{document.querySelector('#shareDlg').close()});for(let i=0;i<3;i++)await p.evaluate(()=>{document.querySelector('#endBtn').click()});const B=await img(p);fs.writeFileSync(O+'re_'+n+'.png',B);await p.waitForTimeout(900)
 console.log(n,day.length+'세트','다시 열어도 같음',A.equals(B)||'점 비교(out_·re_)','사진 수',await p.locator('#shareShot img').count(),'넘침',over,await p.locator('#shareSave').getAttribute('download'),'남은 옛 단추',await p.locator('#shareKind,#posterPic').count(),'평가',(await p.locator('#shareSay').innerText()).replace(/\n+/g,' / '),'오류',st.err);await c.close()})
jobs.push(...[1,2,3,4,5].map(k=>async()=>{const sh=S27.map(s=>({...s,ts:s.ts+k*864e5,date:new Date(s.ts+k*864e5+324e5).toISOString().slice(0,10)})),last=sh[sh.length-1].ts,{c,p}=await open1(sh,last);await p.click('#endBtn');fs.writeFileSync(O+'out_w'+k+'.png',await img(p));await c.close()}))
await Promise.all([0,1,2,3,4].map(async()=>{while(jobs.length)await jobs.shift()()}))
await b.close();sv.close()})().catch(e=>{console.error(e);process.exit(1)})
