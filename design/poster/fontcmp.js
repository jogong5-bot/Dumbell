// 큰 글자 글꼴 비교: 앱 코드를 그대로 쓰고 글자·글꼴만 갈아 끼워 27일 포스터를 그림 → review/ux2/tmp/poster/cmp_N.png. node design/poster/fontcmp.js
const path=require('path'),os=require('os'),fs=require('fs'),http=require('http')
const npx=path.join(os.homedir(),'AppData/Local/npm-cache/_npx'),dirs=[path.join(os.homedir(),'AppData/Roaming/npm/node_modules'),...(fs.existsSync(npx)?fs.readdirSync(npx).map(d=>path.join(npx,d,'node_modules')):[])]
let chromium;for(const d of dirs)for(const n of ['playwright-core','playwright'])if(!chromium)try{chromium=require(path.join(d,n)).chromium}catch(e){}
const R=path.join(__dirname,'../..'),O=path.join(R,'review/ux2/tmp/poster/'),D=JSON.parse(fs.readFileSync(O+'d.json','utf8'))
const V=[['일운완','Paperlogy-9Black.ttf'],['일운완','kr_slim.otf'],['일운완','kr_grace.ttf'],['SUN','en_PassionOne.ttf'],['SUNDAY','en_Anton.ttf'],['SUN','en_Archivo.ttf','font-stretch:125%']]
const html=fs.readFileSync(R+'/index.html','utf8'),rep=(s,a,b)=>{if(s.split(a).length!==2)throw Error('못 찾음 '+a);return s.replace(a,()=>b)}
;(async()=>{const TY={'.html':'text/html; charset=utf-8','.jpg':'image/jpeg','.webp':'image/webp'}
const sv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),m=u.match(/^\/v(\d)\/$/);if(m){const v=V[m[1]];let h=rep(html,"const big = DOW[d0.getDay()] + '운완'; c.font = '400px PosterBig, sans-serif'",`const big = '${v[0]}'; c.font = '900 400px TestF'; c.fontStretch='${v[2]?'expanded':'normal'}'`)
 h=rep(h,"new FontFace('PosterBig'",`new FontFace('TestF','url(/design/poster/fonts/${v[1]})',{weight:'100 900',stretch:'62% 125%'}).load().then(x=>{document.fonts.add(x)}), new FontFace('PosterBig'`);h=h.replace('<head>','<head><base href="/">');r.writeHead(200,{'content-type':TY['.html']});return r.end(h)}
 fs.readFile(path.join(R,u),(e,b)=>{r.writeHead(e?404:200,{'content-type':TY[path.extname(u)]||'application/octet-stream'});r.end(b)})}).listen(0)
const b=await chromium.launch({channel:'chrome'}),base='http://127.0.0.1:'+sv.address().port,sets=D.sets.filter(s=>s.date<='2026-12-27'),last=sets[sets.length-1].ts
await Promise.all(V.map(async(v,i)=>{const c=await b.newContext({viewport:{width:382,height:660},timezoneId:'Asia/Seoul'}),p=await c.newPage();p.on('pageerror',e=>console.log(i,String(e)))
 await c.route('**/*',r=>/^blob:/.test(r.request().url())||r.request().url().startsWith(base)?r.continue():r.abort());await p.clock.setSystemTime(last+60000)
 await p.addInitScript(([s,l])=>{localStorage.setItem('dumbbell-custom-v3',s);localStorage.setItem('dumbbell-ended',String(l));localStorage.setItem('dumbbell-card-kind','fire')},[JSON.stringify({...D,sets}),last])
 await p.goto(base+'/v'+i+'/');await p.waitForTimeout(900);await p.click('#endBtn');await p.waitForSelector('#shareShot img[alt="불꽃 포스터"]')
 fs.writeFileSync(O+'cmp_'+i+'.png',Buffer.from(await p.locator('#shareShot img').evaluate(async i=>{const a=new Uint8Array(await(await fetch(i.src)).arrayBuffer());let s='';a.forEach(x=>s+=String.fromCharCode(x));return btoa(s)}),'base64'))}))
await b.close();sv.close()})().catch(e=>{console.error(e);process.exit(1)})
