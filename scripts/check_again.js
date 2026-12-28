// '한 번 더' 시험: 어제 끝낸 바이셉 컬을 오늘 또. node scripts/check_again.js  (사진 review/ux2/tmp/again_*.png)
const path=require('path'),os=require('os'),fs=require('fs')
const npx=path.join(os.homedir(),'AppData/Local/npm-cache/_npx'),dirs=[path.join(os.homedir(),'AppData/Roaming/npm/node_modules'),...(fs.existsSync(npx)?fs.readdirSync(npx).map(d=>path.join(npx,d,'node_modules')):[])]
let chromium;for(const d of dirs)for(const n of ['playwright-core','playwright'])if(!chromium)try{chromium=require(path.join(d,n)).chromium}catch(e){}
const R=path.join(__dirname,'..'),O=path.join(R,'review/ux2/tmp/'),D=JSON.parse(fs.readFileSync(O+'poster/d.json','utf8'))
const ok=(n,a,b)=>{const y=JSON.stringify(a)===JSON.stringify(b);console.log(y?'통과':'실패',n,JSON.stringify(a),y?'':'기대 '+JSON.stringify(b));if(!y)process.exitCode=1}
const ORD=['frog','chintuck','sumo','rdl','lateral','rcurl','row','crunch','rfly','wrist','curl','neck','l2h'],T0=Date.parse('2027-01-10T19:00:00+09:00')
const mk=(ex,day,h,s,w,k)=>[0,1,2].map(i=>({id:ex+day+i+(k||''),ex,date:day,ts:Date.parse(day+'T'+h+':00:00+09:00')+i*120000,w,r:10,...(s?{s,g:40}:{}),...(k?{sk:k}:{})}))
const Y='2027-01-09'
;(async()=>{const b=await chromium.launch({channel:'chrome'}),html=fs.readFileSync(R+'/index.html','utf8')
const open=async(ex,sets,cyc,vp=[382,660])=>{const c=await b.newContext({viewport:{width:vp[0],height:vp[1]},locale:'ko-KR',timezoneId:'Asia/Seoul'}),p=await c.newPage(),err=[];p.on('pageerror',e=>err.push(String(e)))
 await c.route('**/*',r=>r.request().url()==='http://dumb.test/'?r.fulfill({contentType:'text/html; charset=utf-8',body:html}):r.abort());await p.clock.install({time:T0})
 await p.addInitScript(s=>{if(!localStorage.getItem('dumbbell-custom-v3'))localStorage.setItem('dumbbell-custom-v3',s);delete window.AudioContext;delete window.webkitAudioContext},JSON.stringify({...D,idx:ORD.indexOf(ex),sets,dayDate:'2027-01-10',cyc,prevCyc:undefined}))
 await p.goto('http://dumb.test/');await p.clock.runFor(1500)
 const click=async q=>{await p.evaluate(q=>document.querySelector(q).click(),q);await p.clock.runFor(1000)},st=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('dumbbell-custom-v3'))),tx=q=>p.evaluate(q=>{const e=document.querySelector(q);return e.hidden?null:e.innerText.replace(/\s+/g,' ').trim()},q)
 const set=async s=>{await click('#kGo');await p.clock.runFor(2000+s*1000);await p.evaluate(()=>document.querySelector('#runv').click());await p.clock.runFor(500);if(await p.evaluate(()=>!document.querySelector('#runv').hidden)){await p.clock.runFor(3000+s*1000);await p.evaluate(()=>document.querySelector('#runv').click())}await p.clock.runFor(2000)}
 return{c,p,err,click,st,tx,set}}
const cy=(...e)=>({id:'c',s:Object.fromEntries(e),n:{}}),curl=mk('curl',Y,20,40,8)
{const{c,p,err,click,st,tx,set}=await open('curl',curl,cy(['curl',Y]))
 ok('끝낸 운동에 버튼',await tx('#againK'),'한 번 더 8×45초 ↑');await p.screenshot({path:O+'again_1.png'})
 const cnt=await tx('#dayPos');await click('#againK');ok('다음 목표',[await p.inputValue('#wIn'),await p.inputValue('#rIn')],['8','45']);ok('버튼 숨음',await tx('#againK'),null);ok('완료 수 그대로',await tx('#dayPos'),cnt);await p.screenshot({path:O+'again_2.png'})
 await click('#kUndo');ok('되돌리기 = 완료로',[(await st()).cyc.s.curl,(await st()).sets.length,!!(await st()).cyc.again?.curl],[Y,3,false])
 await click('#againK');await p.evaluate(()=>document.querySelector('#backBtn').hidden);await p.keyboard.press('Tab');await p.evaluate(()=>document.querySelector('#kNext').click());await p.clock.runFor(800);ok('안 하고 넘기면 완료로',(await st()).cyc.s.curl,Y)
 await p.evaluate(()=>document.querySelector('#kPrev').click());await p.clock.runFor(800);await click('#againK')
 await set(47);await p.reload();await p.clock.runFor(1500);ok('껐다 켜도 이어서',await tx('#dayPos'),cnt);await set(47);await set(47)
 let s=await st();ok('새 세션 3세트',s.sets.filter(x=>x.ex==='curl').map(x=>x.sk||x.date),[Y,Y,Y,'2027-01-10','2027-01-10','2027-01-10']);ok('첫 세트 목표',s.sets[3].g,45);ok('다음 운동으로',ORD[s.idx],'neck');ok('완료 수 그대로',await tx('#dayPos'),cnt)
 await p.evaluate(()=>document.querySelector('#kPrev').click());await p.clock.runFor(800);ok('같은 날 또 = 같은 목표',await tx('#againK'),'한 번 더 8×45초');await click('#againK');await set(47);s=await st();ok('세 번째 세션 키',s.sets[6].sk,'2027-01-10.2');ok('오류',err,[]);await c.close()}
{const{c,err,click,st,tx}=await open('curl',curl.concat(ORD.filter(e=>e!=='curl'&&e!=='neck').flatMap(e=>mk(e,'2027-01-10',10,['row'].includes(e)?0:40,e==='frog'||e==='chintuck'?0:8)),mk('neck','2027-01-10',11,30,0).slice(0,2)),cy(...ORD.map(e=>[e,e==='curl'?Y:'2027-01-10'])))
 await click('#againK');ok('바퀴 진행 안 막음',(await tx('#dayPos')).slice(0,10),'완료 12 / 13');ok('오류',err,[]);await c.close()}
for(const[n,v]of[['접음',[382,660]],['펼침세로',[720,960]],['펼침가로',[960,700]],['PC',[1920,1080]]])for(const ex of['curl','row']){const four=ex==='row'?[...mk('row',Y,20,0,17),{...mk('row',Y,20,0,17)[2],id:'x4',ts:Date.parse(Y+'T20:09:00+09:00')}]:curl
 const{c,p,err}=await open(ex,four,{...cy([ex,Y]),n:ex==='row'?{row:4}:{}},v);const o=await p.evaluate(()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),a=q('#againK'),hit=(x,y)=>a.left<y.right&&y.left<a.right&&a.top<y.bottom&&y.top<a.bottom;return[a.width>60&&a.height>=44,hit(0,q('#pad')),hit(0,q('#ledger')),a.bottom<=innerHeight,document.querySelector('#againK').scrollWidth<=a.width+1]})
 ok(n+' '+ex+' 자리',o,[true,false,false,true,true]);await p.screenshot({path:O+'again_'+n+'_'+ex+'.png'});ok('오류',err,[]);await c.close()}
await b.close()})().catch(e=>{console.error(e);process.exit(1)})
