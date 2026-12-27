"""표범 결과 포스터(스타일 사전 17번)에 앱이 쓰는 그림 셋을 만듦. python -I design/poster/beast.py → poster/{beast,fur,words}.webp
beast = 흑백으로 눌러 자리까지 맞춘 표범(투명), fur = 무늬 칸(흑백, 앱이 결과 색을 곱함), words = 깎은 글자(글꼴 아님) 열한 낱말을 240px 씩 쌓은 것(오른쪽 맞춤)
표범·무늬 원본 design/poster/src/*.webp = 12/28 AI로 새로 그린 그림(틱톡·남의 사진 안 씀, poster/CREDITS.md)"""
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
H=Path(__file__).resolve().parent;A=H/'src';O=H.parents[1]/'poster'
W,HH=1080,1350;C,SL=26,12;rng=np.random.default_rng(3)
WORDS=['SUN','MON','TUE','WED','THU','FRI','SAT','WIN','DRAW','LOST','DONE','BEST'];BOX={'WIN':490,'DRAW':500,'LOST':462,'DONE':490,'BEST':470}
def bx(x0,y0,x1,y1,c='abcd',k=C):   # 모서리 깎은 네모: a 왼위 b 오위 c 오아 d 왼아
    p=[];p+=[(x0,y0+k),(x0+k,y0)] if 'a' in c else [(x0,y0)];p+=[(x1-k,y0),(x1,y0+k)] if 'b' in c else [(x1,y0)]
    p+=[(x1,y1-k),(x1-k,y1)] if 'c' in c else [(x1,y1)];p+=[(x0+k,y1),(x0,y1-k)] if 'd' in c else [(x0,y1)];return p
def L(ch,h):   # (폭, 채울 것, 파낼 것)
    t=min(92,h*.34);w=172;m=w/2;s=SL/2;r=lambda a,b,c,d:[(a,b),(c,b),(c,d),(a,d)]
    if ch=='S':q=(h-3*t*.86)/2;b=t*.86;return w,[bx(0,0,w,h)],[r(w*.5-s,b,w*.5+s,b+q*.62),r(w*.5+s-1,b+q*.0+q*.62-SL,w,b+q*.62),r(w*.5-s,h-b-q*.62,w*.5+s,h-b),r(0,h-b-q*.62,w*.5-s+1,h-b-q*.62+SL)]
    if ch=='A':return w,[bx(0,0,w,h,'ab',40)],[r(m-s,t*.8,m+s,h*.56),r(m-s,h*.74,m+s,h)]
    if ch=='T':return 164,[r(0,0,164,t),r(164/2-46,0,164/2+46,h)],[]
    if ch=='W':return 226,[[(0,0),(66,0),(72,h*.42),(78,h*.42),(84,0),(142,0),(148,h*.42),(154,h*.42),(160,0),(226,0),(206,h),(124,h),(116,h*.70),(110,h*.70),(102,h),(20,h)]],[]
    if ch=='I':return 88,[r(0,0,88,h)],[]
    if ch=='N':return w,[r(0,0,w,h)],[[(w*.44,h*.42),(w*.44+4,h*.42),(w*.44+SL+8,h),(w*.44-SL+4,h)],[(w*.56-SL,0),(w*.56+SL,0),(w*.56+2,h*.58),(w*.56-2,h*.58)]]
    if ch=='U':return w,[bx(0,0,w,h,'cd')],[r(m-s,0,m+s,h-t)]
    if ch=='D':return w,[bx(0,0,w,h,'bc',38)],[r(m-s+4,t*.8,m+s+4,h-t*.8)]
    if ch=='R':return w,[bx(0,0,w,h,'b')],[r(m-s,t*.75,m+s,h*.42),r(m-s,h*.62,m+s,h),[(w,h*.49),(w-20,h*.53),(w,h*.57)]]
    if ch=='B':return w,[bx(0,0,w,h,'bc')],[r(m-s,t*.75,m+s,h*.40),r(m-s,h*.60,m+s,h-t*.75),[(w,h*.44),(w-22,h*.5),(w,h*.56)]]
    if ch=='E':return 128,[r(0,0,128,h)],[r(70,t*.86,128,t*.86+SL),r(70,h-t*.86-SL,128,h-t*.86)]
    if ch=='L':return 122,[r(0,0,86,h),r(0,h-t,122,h)],[]
    if ch=='O':return w,[bx(0,0,w,h)],[r(m-s,t*.8,m+s,h-t*.8)]
    if ch=='M':return 226,[r(0,0,226,h)],[[(74-6,h*.42),(74+2,h*.42),(74+8,h),(74-4,h)],[(152-2,h*.42),(152+6,h*.42),(152+4,h),(152-8,h)],[(113-20,0),(113+20,0),(113+3,h*.5),(113-3,h*.5)]]
    if ch=='H':return w,[r(0,0,w,h)],[r(m-s,0,m+s,h*.36),r(m-s,h*.64,m+s,h)]
    if ch=='F':return 128,[r(0,0,128,t),r(0,0,86,h),r(0,h*.42,118,h*.42+t*.9)],[]

def word(t,w,h=236,CW=552,CH=240):
    G=[globals()['L'](c,h) for c in t];gap=9;k=(w-gap*(len(t)-1))/sum(g[0] for g in G);im=Image.new('L',(CW*3,CH*3));g=ImageDraw.Draw(im);x=CW-4-w
    for wd,f,c in G:
        for q,v in[(f,255),(c,0)]:
            for poly in q:g.polygon([((x+a*k)*3,(2+b)*3) for a,b in poly],fill=v)
        x+=wd*k+gap
    m=np.asarray(im.resize((CW,CH),Image.LANCZOS),'float32')/255;r=cv2.GaussianBlur(rng.normal(size=(CH,CW)).astype('float32'),(0,0),1.5);r/=r.std()
    return np.clip((cv2.GaussianBlur(m,(0,0),1.5)-.5+.022*r)*4+.5,0,1)
def alpha(a,rgb=0):
    z=np.zeros(a.shape+(4,),'uint8');z[...,:3]=rgb;z[...,3]=(a*255).round();return Image.fromarray(z)
alpha(np.concatenate([word(t,BOX.get(t,474)) for t in WORDS]),(15,14,13)).save(O/'words.webp',quality=80,method=6)
def animal(src,out,fsrc,fout):
    im=Image.open(A/src).convert('RGB').resize((W,HH),Image.LANCZOS);l=np.asarray(im.convert('L'),'float32')
    m=np.zeros((HH+2,W+2),'uint8')      # 밋밋한 밝은 배경을 구석에서부터 번져 지움. 이빨은 밝아도 안쪽이라 남음
    for q in((W-5,5),(5+260,HH-3)):
        if l[q[1],q[0]]>215:cv2.floodFill(np.asarray(im).copy(),m,q,0,(9,)*3,(9,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
    bg=cv2.morphologyEx(m[1:-1,1:-1],cv2.MORPH_CLOSE,np.ones((3,3),'uint8'));near=cv2.dilate(bg,np.ones((7,7),'uint8'));a=np.where(near>0,np.clip((224-l)/70,0,1),1.);a[bg>0]=0;a=cv2.GaussianBlur(a.astype('float32'),(0,0),.6)
    l=l/255;l=l+.7*(l-cv2.GaussianBlur(l,(0,0),1.8));g=np.clip((l-.07)/.62,0,1)**.82
    Image.fromarray(np.dstack([g[...,None]*np.array([244,241,238.])+(1-g[...,None])*8,a*255]).round().astype('uint8')).save(O/out,quality=84,method=6)
    b=Image.open(A/fsrc).convert('L').crop((60,40,968,441)).resize((444,196),Image.LANCZOS)
    l=np.clip((np.asarray(b,'float32')/255-.2)/.5,.06,1)
    Image.fromarray((l*255).round().astype('uint8')).convert('RGB').save(O/fout,quality=82,method=6)
animal('panther.webp','beast.webp','fur.webp','fur.webp');animal('wolf.webp','wolf.webp','wolf_fur.webp','wolf_fur.webp')   # 진 날은 늑대
for n in('lion','bear'):animal(n+'.webp',n+'.webp',n+'_fur.webp',n+'_fur.webp')   # 신기록은 사자, 비긴 날은 곰
print([(p.name,p.stat().st_size) for p in sorted(O.iterdir())])
