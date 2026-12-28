"""덤벨 음성 안내 만들기: python -X utf8 scripts/voice.py → voice/pack.bin(글 이름 → mp3) + index.html 의 VOICE_V.
목소리 = ElevenLabs '정미래'(또렷한 안내 방송 여자 목소리). 받은 원본은 design/voice/raw 에 두고 다시 부르지 않음(글자 수가 돈, 묶음 글이 바뀐 것만 새로).
문구를 고치면 L 만 고치고 다시 실행. --check 면 받아쓰기(faster-whisper)로 잘못 읽은 것 찾기."""
import sys,json,base64,pathlib,subprocess,urllib.request,urllib.error,hashlib,re
import numpy as np
H=pathlib.Path(__file__).resolve().parent.parent;RAW=H/'design/voice/raw';RAW.mkdir(parents=True,exist_ok=True)
VOICE='NgxJytgTmR7jx629dKzt';MODEL='eleven_v3';R=44100
D='영일이삼사오육칠팔구'
def num(n):
    s=''
    if n>=100: s+=('' if n<200 else D[n//100])+'백';n%=100
    if n>=10: s+=('' if n<20 else D[n//10])+'십';n%=10
    return s+(D[n] if n else '')
EX=dict(frog='프로그 펌프',chintuck='친턱',sumo='덤벨 스모 스쿼트',rdl='루마니안 데드리프트',lateral='레터럴 레이즈',rcurl='리버스 컬',row='벤트오버 로우',crunch='크런치',rfly='리버스 플라이',wrist='리스트 롤러',curl='바이셉 컬',neck='넥 컬',l2h='로우 투 하이 플라이')
jo=lambda s:s+('입니다.')
L={}   # 묶음 이름 → {글 이름: 읽을 글}
L['now']={'now_'+k:f'이번 운동은, {v}입니다.' for k,v in EX.items()}
L['next']={'next_'+k:f'다음 운동은, {v}입니다.' for k,v in EX.items()}
L['tip']=dict(tip_frog='발바닥을 맞붙이고, 엉덩이를 조이며 들어 올리세요.',tip_chintuck='시선은 정면에 두고, 턱을 뒤로 당겨 주세요.',tip_sumo='발을 넓게 벌리고, 가슴을 편 채로 앉으세요.',tip_rdl='등을 곧게 펴고, 엉덩이를 뒤로 밀어 주세요.',
 tip_lateral='어깨를 으쓱하지 말고, 팔꿈치로 들어 올리세요.',tip_rcurl='손등이 위로 오게 잡고, 팔꿈치는 몸에 붙이세요.',tip_row='등을 곧게 펴고, 팔꿈치를 뒤로 당겨 주세요.',tip_crunch='허리는 바닥에 붙이고, 등 위쪽만 말아 올리세요.',tip_rfly='상체를 숙이고, 팔을 옆으로 넓게 벌려 주세요.',
 tip_wrist='팔뚝은 고정하고, 손목만 움직여 주세요.',tip_curl='팔꿈치를 고정하고, 반동 없이 들어 올리세요.',tip_neck='무리하지 말고, 부드럽게 움직여 주세요.',tip_l2h='아래에서 위로, 가슴을 모으듯 들어 올리세요.')
L['kg']={f'kg{n}':f'무게는, {num(n)} 킬로그램.' for n in range(3,25)}
L['goal']={f'g{n}':f'목표는, {num(n)} 초입니다.' for n in range(10,125,5)}
for a in range(5,121,29): L[f'sec{a}']={f's{n}':f'기록은, {num(n)} 초입니다.' for n in range(a,min(121,a+29))}
L['el']={f'e{n}':f'{num(n)} 초 지났습니다.' for n in range(10,130,10)}
L['cnt']=dict(c3='셋!',c2='둘!',c1='하나!',go='시작!',d5='다섯!',d4='넷!',d3='셋!',d2='둘!',d1='하나!')
L['beat']=dict(b_앉고='앉고,',b_일어나고='일어나고.',b_내리고='내리고,',b_올라오고='올라오고.',b_당기고='당기고,')
L['side']={'st_왼쪽':'왼쪽부터, 시작!','st_앞':'앞쪽부터, 시작!','st_왼손 위':'왼손 위로, 시작!','sw_오른쪽':'손을 바꿔 주세요. 오른쪽입니다.','sw_뒤':'뒤쪽으로 바꿔 주세요.','sw_왼쪽':'왼쪽으로 바꿔 주세요.','sw_오른쪽_':'오른쪽으로 바꿔 주세요.',
 'sw_왼손 아래':'왼손 아래로 바꿔 주세요.','sw_오른손 위':'오른손 위로 바꿔 주세요.','sw_오른손 아래':'오른손 아래로 바꿔 주세요.'}
L['run']=dict(half='절반 지났습니다.',left10='십 초 남았습니다.',breath='호흡을 멈추지 마세요.',form='자세를 유지해 주세요.',more='조금만 더, 버텨 보세요.',good='좋습니다. 그대로 가세요.',last='끝까지 집중하세요.',
 hit='목표를 채웠습니다. 더 버텨도 좋습니다.',hitopen='목표를 채웠습니다. 이제 한계까지 가 보세요.',win='지난번 기록을 넘었습니다!',tap='끝났으면, 화면을 눌러 주세요.',cancel='취소했습니다.')
L['set']=dict(set1='첫 번째 세트 완료.',set2='두 번째 세트 완료.',set3='세 번째 세트 완료.',set4='네 번째 세트 완료.',exdone='이 운동을 마쳤습니다.',up='지난번보다 더 버텼습니다.',same='지난번과 같은 기록입니다.',down='지난번보다 조금 짧았습니다.',first='첫 기록입니다.',
 n2='다음은, 두 번째 세트입니다.',n3='다음은, 세 번째 세트입니다.',n4='다음은, 네 번째 세트입니다.',nlast='다음은, 마지막 세트입니다. 한계까지 버텨 보세요.',nlasts='다음은, 마지막 세트입니다.',heavier='지난번보다 무겁습니다. 자세에 집중해 주세요.',longer='지난번보다 목표가 길어졌습니다.')
L['rest']=dict(rest='휴식을 시작합니다.',rest2='잠시 숨을 고르고, 물을 한 모금 드세요.',r60='휴식이 일 분 남았습니다.',r10='휴식이 십 초 남았습니다. 자세를 잡아 주세요.',rend='휴식이 끝났습니다. 다음 세트를 시작해 주세요.',rendx='휴식이 끝났습니다. 다음 운동을 시작해 주세요.')
L['etc']=dict(hello='안녕하세요. 오늘 운동을 시작하겠습니다.',back='운동을 이어서 하겠습니다.',lap='한 바퀴를 모두 마쳤습니다. 수고하셨습니다.',again='한 번 더, 하겠습니다.',undo='되돌렸습니다.',on='음성 안내를 시작합니다.',
 f_best='오늘, 최고 기록을 세웠습니다. 축하합니다.',f_win='오늘은, 지난번의 나를 이겼습니다.',f_draw='오늘은, 지난번과 비겼습니다.',f_lost='오늘은, 지난번보다 조금 부족했습니다. 다음에 다시 도전해 주세요.',f_done='오늘 운동을 모두 마쳤습니다.',bye='수고하셨습니다. 안녕히 가십시오.')
SEP='\n\n'
def pcm(p):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True,check=True).stdout,'<f4')
def take(g,seed):
    txt=SEP.join(L[g].values());h=hashlib.sha1((VOICE+MODEL+str(seed)+txt).encode()).hexdigest()[:8];J=RAW/f'{g}_{h}.json'
    if not J.exists():
        K=(pathlib.Path.home()/'.claude/elevenlabs_key.txt').read_text().strip()
        q=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',data=json.dumps(dict(text=txt,model_id=MODEL,seed=seed,language_code='ko',voice_settings=dict(stability=.5,similarity_boost=.8))).encode(),headers={'xi-api-key':K,'Content-Type':'application/json'})
        try:J.write_bytes(urllib.request.urlopen(q,timeout=180).read())
        except urllib.error.HTTPError as e:sys.exit(f'{g} {e.code} {e.read()[:300]}')
        print('받음',g,len(txt),'자')
    r=json.loads(J.read_text(encoding='utf-8'));m=J.with_suffix('.mp3');m.exists() or m.write_bytes(base64.b64decode(r['audio_base64']));return r['alignment'],pcm(m)
SEED=json.loads((H/'design/voice/seed.json').read_text()) if (H/'design/voice/seed.json').exists() else {}
def cut(g):
    """글자 시각은 긴 묶음에서 밀리므로 안 씀: 조용한 틈들 가운데 '틈이 길고 글 길이와 소리 길이가 맞는' 자리를 골라 자름."""
    _,Y=take(g,SEED.get(g,7));ks=list(L[g]);N=len(ks);out={}
    e=np.sqrt(np.convolve(Y*Y,np.ones(882)/882,'same'));th=max(.004,float(np.percentile(e,95))*.06)
    d=np.flatnonzero(np.diff(np.r_[0,(e>th).astype(int),0])).reshape(-1,2);d=[x for x in d if x[1]-x[0]>.05*R]
    B=[list(d[0])]
    for a,b in d[1:]:
        if a-B[-1][1]<.12*R:B[-1][1]=b
        else:B.append([a,b])
    M=len(B);n=[len(re.sub(r'[^가-힣]','',L[g][k])) for k in ks];K=sum(b-a for a,b in B)/sum(n)
    F=np.full((N+1,M+1),1e9);P=np.zeros((N+1,M+1),int);F[0][0]=0
    for i in range(1,N+1):
        for m in range(i,M+1):
            gap=min(1.2,(B[m][0]-B[m-1][1])/R) if m<M else 0
            for q in range(max(i-1,m-6),m):
                if F[i-1][q]>=1e9:continue
                ex=n[i-1]*K;c=F[i-1][q]+3*((B[m-1][1]-B[q][0]-ex)/ex)**2-gap
                if c<F[i][m]:F[i][m]=c;P[i][m]=q
    m=M;S=[]
    for i in range(N,0,-1):q=P[i][m];S.append((B[q][0],B[m-1][1]));m=q
    for k,(a,b) in zip(ks,S[::-1]):
        y=Y[max(0,a-int(.03*R)):b+int(.08*R)].copy();f=int(.008*R);y[:f]*=np.linspace(0,1,f);y[-4*f:]*=np.linspace(1,0,4*f)
        q=np.sqrt(np.convolve(y*y,np.ones(2205)/2205,'same'));y*=.16/max(1e-4,np.sqrt(np.mean(q[q>q.max()*.2]**2)));out[k]=np.tanh(y*1.1)/1.1
    return out
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    only=[a for a in sys.argv[1:] if not a.startswith('-')];gs=only or list(L)
    if '--count' in sys.argv: sys.exit(str(sum(len(SEP.join(v.values())) for v in L.values())))
    with ThreadPoolExecutor(3) as T: res=dict(zip(gs,T.map(cut,gs)))
    ALL={k:y for g in res.values() for k,y in g.items()}
    W=H/'design/voice/clips';W.mkdir(exist_ok=True)
    def enc(kv):
        k,y=kv;f=W/f'{k}.mp3';subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-ar','32000','-b:a','48k',str(f)],input=y.astype('<f4').tobytes(),check=True);return k,f.read_bytes()
    with ThreadPoolExecutor(6) as T: P=dict(T.map(enc,ALL.items()))
    for g,o in res.items(): print(g,' '.join(f'{k}:{len(y)/R:.2f}' for k,y in o.items()))
    if '--check' in sys.argv:   # 24초씩 이어 붙여 한꺼번에 받아쓰고, 글마다 제 시각에 들린 말을 견줌
        from faster_whisper import WhisperModel
        M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=8)
        nz=lambda s:re.sub(r'[^가-힣0-9]','',re.sub(r'\d+',lambda m:num(int(m[0])) if int(m[0])<200 else m[0],s))
        its=[(k,L[g][k],y) for g,o in res.items() for k,y in o.items()];ch=[[]]
        for it in its:
            if sum(len(x[2])/R+.7 for x in ch[-1])+len(it[2])/R>24: ch.append([])
            ch[-1].append(it)
        for c in ch:
            y=np.concatenate([np.concatenate([q[2],np.zeros(int(.7*R))]) for q in c]);z=np.interp(np.arange(0,len(y),R/16000),np.arange(len(y)),y).astype('f4')
            ws=[w for s in M.transcribe(z,language='ko',beam_size=1,word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words];t=0
            for k,x,q in c:
                e=t+len(q)/R+.7;h=''.join(w.word for w in ws if t-.15<=(w.start+w.end)/2<e-.15);t=e
                if nz(h)!=nz(x): print('  ?',k,'|',x,'|',h,flush=True)
    if not only:
        o=0;ix={}   # [머리 길이 4바이트][{이름:[시작,길이]}][mp3 들]
        for k,b in P.items(): ix[k]=[o,len(b)];o+=len(b)
        hd=json.dumps(ix,ensure_ascii=False,separators=(',',':')).encode();s=len(hd).to_bytes(4,'little')+hd+b''.join(P.values());(H/'voice/pack.bin').write_bytes(s);v=hashlib.sha1(s).hexdigest()[:8]
        f=H/'index.html';h=f.read_bytes().decode('utf-8');h2=re.sub(r"VOICE_V = '\w*'",f"VOICE_V = '{v}'",h);f.write_bytes(h2.encode('utf-8'));print('pack',len(P),'개',len(s)//1024,'KB',v,'앱 고침' if h2!=h else '')
