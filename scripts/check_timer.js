// 시간 재기 시험: 누른 기록 1초 빼기 + 신기록 3초 문턱. node scripts/check_timer.js
const path=require('path'),os=require('os'),fs=require('fs'),http=require('http')
const npx=path.join(os.homedir(),'AppData/Local/npm-cache/_npx'),dirs=[path.join(os.homedir(),'AppData/Roaming/npm/node_modules'),...(fs.existsSync(npx)?fs.readdirSync(npx).map(d=>path.join(npx,d,'node_modules')):[])]
let chromium;for(const d of dirs)for(const n of ['playwright-core','playwright'])if(!chromium)try{chromium=require(path.join(d,n)).chromium}catch(e){}
const R=path.join(__dirname,'..'),O=path.join(R,'review/ux2/tmp/poster/'),D=JSON.parse(fs.readFileSync(O+'d.json','utf8'))
const TY={'.html':'text/html; charset=utf-8','.jpg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2'}
const sv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':TY[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0)
// 가짜 시계로 세트를 돌려 저장된 [초,목표,r,한계,왼,오]를 봄. 그 뒤 신기록 문턱(+2초 아님, +3초 맞음)
const ok=(n,a,b)=>{const y=JSON.stringify(a)===JSON.stringify(b);console.log(y?'통과':'실패',n,JSON.stringify(a),y?'':'기대 '+JSON.stringify(b));if(!y)process.exitCode=1}
;(async()=>{const b=await chromium.launch({channel:'chrome'}),base='http://127.0.0.1:'+sv.address().port+'/'
const page=async(d,now,ended)=>{const c=await b.newContext({viewport:{width:382,height:660},locale:'ko-KR',timezoneId:'Asia/Seoul'}),p=await c.newPage(),err=[];p.on('pageerror',e=>err.push(String(e)));await c.route('**/*',r=>{const u=r.request().url();u.startsWith(base)||u.startsWith('blob:')?r.continue():r.abort()})
 if(!ended)await p.clock.install({time:now});else await p.clock.setSystemTime(now)
 await p.addInitScript(([s,l])=>{if(!localStorage.getItem('dumbbell-custom-v3'))localStorage.setItem('dumbbell-custom-v3',s);if(l)localStorage.setItem('dumbbell-ended',l)},[JSON.stringify(d),ended?String(ended):'']);if(!ended)await p.addInitScript(()=>{delete window.AudioContext;delete window.webkitAudioContext})   // 진짜 시간으로 가는 소리 시계를 빼야 늘 같은 값
 await p.goto(base);if(!ended)await p.clock.pauseAt(now+60000);return{c,p,err}}
const T0=Date.parse('2027-01-10T10:00:00+09:00')
// plan = 세트마다 [누르는 초 | null(안 누름)] 양손은 1개, 한 손은 왼쪽·오른쪽
const flow=async(n,ex,plan,want)=>{const{c,p,err}=await page({...D,idx:['frog','chintuck','sumo','rdl','lateral','rcurl','row','crunch','rfly','wrist'].indexOf(ex),sets:[],cyc:undefined,prevCyc:undefined},T0),go=ms=>p.clock.runFor(ms),tap=()=>p.evaluate(()=>document.querySelector('#runv').click())
 await go(1500);for(const st of plan){await go(2000);await p.evaluate(()=>document.querySelector('#kGo').click());for(const[k,t]of st.entries()){if(t===null){await go(3000+69900);ok('아직 재는 중',await p.evaluate(()=>!document.querySelector('#runv').hidden),true);await go(300);ok('30초 뒤 저장',await p.evaluate(()=>document.querySelector('#runv').hidden),true);continue}
   await go(3000+t*1000);if(n==='앞 세트'&&t===52){const w=await p.evaluate(()=>['#runN','#runS','#runH'].map(q=>document.querySelector(q).textContent).concat(document.querySelector('#runH').getBoundingClientRect().right<=innerWidth));ok('목표 넘긴 화면',w,['52','목표 채웠어요! 더 해도 돼요','끝나면 누르세요 · 18초 뒤 40초로 저장',true]);await p.screenshot({path:O+'over.png'})}
   if(await p.evaluate(()=>!document.querySelector('#runv').hidden))await tap();await go(100)}await go(1000)}
 ok(n,await p.evaluate(()=>JSON.parse(localStorage.getItem('dumbbell-custom-v3')).sets.map(s=>[s.s,s.g,s.r,s.m||0,s.sl||0,s.sr||0].concat(s.d?[s.w,s.d]:[]))),want);ok('오류',err,[]);await c.close()}
await Promise.all([
 flow('앞 세트','sumo',[[52],[42],[50.2]],[[51,40,10,0,0,0],[40,40,10,0,0,0],[49,40,12,1,0,0]]),
 flow('안 누름·일찍 누름','sumo',[[null],[37]],[[40,40,10,0,0,0],[36,40,9,0,0,0]]),
 flow('한 손','lateral',[[65,65.5],[41,41.5],[50,57]],[[64,40,10,0,64,64],[40,40,10,0,40,40],[49,40,12,1,49,56]]),
 flow('로우(등)','row',[[52,53],[41,41.5],[50,57]],[[51,40,10,0,51,51],[40,40,10,0,40,40],[49,40,12,1,49,56]]),
 flow('리스트 롤러 네 번','wrist',[[20,20,20,20],[20,20,20,18],[25,22,30,28]],[[20,20,10,0,0,0,5,[20,20,20,20]],[17,20,8,0,0,0,4,[20,20,20,17]],[21,20,10,1,0,0,4,[24,21,29,27]]]),
 // 지난번 [목표,버틴 초] → 이번 목표
 ...[[40,40,45],[40,49,45],[40,50,50],[40,54,50],[55,69,60],[30,44,40],[40,37,40]].map(async([g,s,want])=>{const t=T0-4*864e5,{c,p,err}=await page({...D,idx:2,cyc:undefined,prevCyc:undefined,sets:[s,40,45].map((x,i)=>({id:'g'+i,ex:'sumo',date:'2027-01-06',ts:t+i*150000,w:20,r:10,s:x,g:i?40:g,...(i===2?{m:1}:{})}))},T0)
 await p.clock.runFor(3000);await p.evaluate(()=>document.querySelector('#kGo').click());await p.clock.runFor(500);ok('목표 '+g+'에 '+s+'초 → 다음',(await p.locator('#runW').innerText()).match(/목표 (\d+)초/)?.[1],String(want));ok('오류',err,[]);await c.close()}),
 ...[[44,false],[45,false],[46,true],[47,true]].map(async([last,want])=>{const S=[];[[1,43],[3,42],[5,last]].forEach(([d,m])=>[40,40,m].forEach((s,i)=>S.push({id:'t'+d+i,ex:'sumo',date:'2027-01-0'+d,ts:Date.parse('2027-01-0'+d+'T10:00:00+09:00')+i*120000,w:20,r:10,s,g:40,...(i===2?{m:1}:{})})))
 const l=S[8].ts,{c,p,err}=await page({...D,sets:S},l+60000,l);await p.waitForTimeout(500);await p.click('#endBtn');await p.waitForSelector('#shareShot img');ok('최고 43초 뒤 '+last+'초 신기록?',/최고 기록/.test(await p.locator('#shareSay').innerText()),want);ok('오류',err,[]);await c.close()})])
await b.close();sv.close()})().catch(e=>{console.error(e);process.exit(1)})
