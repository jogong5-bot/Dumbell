// 포스터 시험: 진짜 기록 사본(review/ux2/tmp/poster/d.json)으로 날마다 결과 카드·포스터를 만들어 봄. 바깥 요청은 막음(가짜 기록이 안 섞이게). node design/poster/check.js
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
// lose: 하체를 4kg 가볍게 한 날(파랑이어야 함)
D.sets.push(...D.sets.filter(s=>s.date==='2026-12-27'&&(s.ex==='sumo'||s.ex==='rdl')).map(s=>({...s,w:s.w-4,ts:s.ts+10*864e5,date:'2027-01-06'})))
const cases={lose:s=>s.date==='2027-01-06',gap:s=>s.date==='2027-01-05',small:s=>s.date==='2026-12-28',d25:s=>s.date==='2026-12-25',d27:s=>s.date==='2026-12-27',d26:s=>s.date==='2026-12-26',d24:s=>s.date==='2026-12-24',one:s=>s.date==='2026-12-24'&&s===D.sets.find(x=>x.date==='2026-12-24')}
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
 if(n==='d27'||n==='d26'){ // 내 사진: 세로·가로 사진, 되돌리기, 다시 열어도 남는지
  const before=await p.locator('#shareShot img').getAttribute('src');await p.setInputFiles('#picFile',O+(n==='d27'?'me_v.jpg':'me_h.jpg'));await p.waitForFunction(s=>{const i=document.querySelector('#shareShot img');return i&&i.src!==s},before)
  await p.waitForTimeout(400);fs.writeFileSync(O+n+'_me.png',await save('운동 포스터'));if(n==='d27')await p.screenshot({path:O+'dlg_me.png'})
  const lum=await p.locator('#shareShot img').evaluate(i=>{const c=document.createElement('canvas');c.width=c.height=40;const x=c.getContext('2d');x.drawImage(i,150,200,780,350,0,0,40,40);const a=x.getImageData(0,0,40,40).data;let lo=255,hi=0;for(let k=1;k<a.length;k+=4){lo=Math.min(lo,a[k]);hi=Math.max(hi,a[k])}return hi-lo});console.log(lum>60?'사진 보임':'✘ 사진이 안 보임',lum)
  await p.reload();await p.waitForTimeout(900);await p.locator('#endBtn').click();await p.waitForTimeout(900);console.log('다시 열어도 내 사진',await p.locator('#picDel').isVisible(),'저장 크기',await p.evaluate(()=>localStorage.getItem('dumbbell-poster-pic').length))
  await p.click('#picDel');await p.waitForTimeout(900);const B2=await save('운동 포스터');fs.writeFileSync(O+n+'_back.png',B2);console.log('되돌림',B.equals(B2)||'점 비교 필요',await p.locator('#picAdd').innerText())
  await p.setInputFiles('#picFile',{name:'x.jpg',mimeType:'image/jpeg',buffer:Buffer.from('no')});await p.waitForTimeout(400);console.log('깨진 사진 →',await p.locator('#toast').innerText().catch(()=>'?'),await p.locator('#shareShot img').count())}
 await p.click('[data-kind=fire]');const F=await save('불꽃 포스터');fs.writeFileSync(O+n+'_fire.png',F);if(n==='d27'){await p.waitForTimeout(300);await p.screenshot({path:O+'dlg_fire.png'})}
 await p.click('[data-kind=card]');await p.click('[data-kind=fire]');const F2=await save('불꽃 포스터');fs.writeFileSync(O+n+'_fire2.png',F2);console.log(n,'불꽃: 다시 열어도 같음',F.equals(F2)||'점 비교 필요(_fire·_fire2)','사진 단추 숨김',!(await p.locator('#posterPic').isVisible()),await p.locator('#shareSave').getAttribute('download'))
 await p.click('[data-kind=poster]');await save('운동 포스터')
 const over=await p.evaluate(()=>{const d=document.querySelector('#shareDlg');return[d.scrollHeight-d.clientHeight,d.scrollWidth-d.clientWidth]})
 await p.click('[data-kind=card]');const A2=await save('운동 결과 카드')
 for(let i=0;i<3;i++){await p.click('[data-kind=poster]');await p.click('[data-kind=card]')}await p.click('[data-kind=poster]');await save('운동 포스터');await p.waitForTimeout(1200)
 if(!A.equals(A2)){fs.writeFileSync(O+n+'_a.png',A);fs.writeFileSync(O+n+'_b.png',A2)}
 console.log(n,day.length+'세트','카드 그대로',A.equals(A2),'넘침',over,'빨리 누름 사진 수',await p.locator('#shareShot img').count(),await p.locator('#shareSave').getAttribute('download'),'오류',err)
 await c.close()}));
// 요일 색 일곱 가지: 12/27 기록을 하루씩 민 사본
const S27=D.sets.filter(cases.d27);await Promise.all([1,2,3,4,5,6].map(async k=>{const sh=S27.map(s=>({...s,ts:s.ts+k*864e5,date:new Date(s.ts+k*864e5+324e5).toISOString().slice(0,10)})),last=sh[sh.length-1].ts
 const c=await b.newContext({viewport:{width:382,height:660},timezoneId:'Asia/Seoul'}),p=await c.newPage();await c.route('**/*',r=>/^blob:/.test(r.request().url())||r.request().url().startsWith(base)?r.continue():r.abort());await p.clock.setSystemTime(last+60000)
 await p.addInitScript(([s,l])=>{localStorage.setItem('dumbbell-custom-v3',s);localStorage.setItem('dumbbell-ended',String(l));localStorage.setItem('dumbbell-card-kind','poster')},[JSON.stringify({...D,sets:sh}),last])
 await p.goto(base);await p.waitForTimeout(900);await p.click('#endBtn');await p.waitForSelector('#shareShot img');fs.writeFileSync(O+'w'+k+'.png',Buffer.from(await p.locator('#shareShot img').evaluate(async i=>{const a=new Uint8Array(await(await fetch(i.src)).arrayBuffer());let s='';a.forEach(x=>s+=String.fromCharCode(x));return btoa(s)}),'base64'));await c.close()}))
await b.close();sv.close()})().catch(e=>{console.error(e);process.exit(1)})
