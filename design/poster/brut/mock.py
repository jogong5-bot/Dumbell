"""순수 17번(브루탈리즘) 운완 포스터 시안 셋. python -I mock.py → out/{a,b,c}.png + sheet.png  글자는 글꼴이 아니라 네모를 깎아 그림(L)"""
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H=Path(__file__).resolve().parent;P=H.parent;A=H.parents[3]/'style-library/dict/remake/7722951112411647233/assets';O=H/'out';O.mkdir(exist_ok=True)
W,HH=1080,1350;INK=(15,14,13);PAPER=np.array([226,219,208.]);rng=np.random.default_rng(3)
C,SL=26,12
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
    if ch=='E':return 128,[r(0,0,128,h)],[r(70,t*.86,128,t*.86+SL),r(70,h-t*.86-SL,128,h-t*.86)]
    if ch=='L':return 122,[r(0,0,86,h),r(0,h-t,122,h)],[]
    if ch=='O':return w,[bx(0,0,w,h)],[r(m-s,t*.8,m+s,h-t*.8)]
def word(t,x0,y0,x1,y1):   # 폭에 맞춰 글자 높이 안에서 가로로만 맞춤
    h=y1-y0;G=[L(c,h) for c in t];gap=9;tw=sum(g[0] for g in G);k=(x1-x0-gap*(len(t)-1))/tw
    im=Image.new('L',(W*3,HH*3));g=ImageDraw.Draw(im);x=x0
    for w,f,c in G:
        for q,v in[(f,255),(c,0)]:
            for poly in q:g.polygon([((x+a*k)*3,(y0+b)*3) for a,b in poly],fill=v)
        x+=w*k+gap
    m=np.asarray(im.resize((W,HH),Image.LANCZOS),'float32')/255;r=cv2.GaussianBlur(rng.normal(size=(HH,W)).astype('float32'),(0,0),1.5);r/=r.std()
    return np.clip((cv2.GaussianBlur(m,(0,0),1.5)-.5+.022*r)*4+.5,0,1)
def over(b,c,a):a=a[...,None];return b*(1-a)+np.asarray(c,'float32')*a
def mono(rgb,lo=.055,sp=.5,sh=.9):
    l=rgb@np.array([.3,.59,.11])/255;l=l.astype('float32');l=l+sh*(l-cv2.GaussianBlur(l,(0,0),1.8));g=np.clip((l-lo)/sp,0,1)**.92;return g
def grain(im):
    n=lambda s:(lambda z:z/z.std())(cv2.GaussianBlur(rng.normal(size=(HH,W)).astype('float32'),(0,0),s));a,b=n(2.3),n(1.1)
    return np.clip(9+im*(.90+.055*a+.035*b)[...,None]+(2*b)[...,None],0,255)
def place(i,s,x,y):   # RGBA → 화면 크기
    i=i.resize((int(i.width*s),int(i.height*s)),Image.LANCZOS);c=Image.new('RGBA',(W,HH));c.paste(i,(x,y));z=np.asarray(c).astype('float32');return z[...,:3],z[...,3]/255
FT=lambda n,s:ImageFont.truetype(str(P/'fonts'/n),s)
def txt(d,t,x,y,f,al='l',col=INK):d.text((x,y),t,font=f,fill=col,anchor=al+'s')
def fit(d,t,x0,x1,base,font):   # 폭 꽉(비율 그대로)
    f=FT(font,300);b=f.getbbox(t,anchor='ls');f=FT(font,int(300*(x1-x0)/(b[2]-b[0])));b=f.getbbox(t,anchor='ls');d.text((x0-b[0],base),t,font=f,fill=INK,anchor='ls');return b
def strip(which,col,w,h):
    if which=='fur':
        b=Image.open(A/'leopard_fur.jpg').convert('RGB').crop((330,268,702,470)).rotate(-6,Image.BICUBIC).crop((18,14,354,188)).resize((w,h),Image.LANCZOS)
        l=np.asarray(b.convert('L'),'float32');l=l/np.clip(cv2.GaussianBlur(cv2.dilate(l,np.ones((41,41))),(0,0),30),40,255);l=np.clip((l-.33)/.42,0,1)
    else:
        i=Image.open(P/'close.png').convert('RGB').crop((470,560,900,560+int(430*h/w)));l=mono(np.asarray(i.resize((w,h),Image.LANCZOS)).astype('float32'),.18,.42,2.2)
    return l[...,None]*np.array(col,'float32')+(1-l[...,None])*np.array(INK,'float32')
def poster(name,col,t1,t2,hero,ko,line,rec,cells,date,st,flip=False,R2=640,R3=842,SEAM=444,title=((600,14,1066,252),(520,262,1066,520))):
    sky=np.ones((HH,W,3),'float32')*np.array(col,'float32');im=over(over(sky,INK,word(t1,*title[0])),INK,word(t2,*title[1]))
    rgb,al=hero;g=mono(rgb,*((.055,.5) if name!='b' else (.10,.62)));halo=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));im=over(im,col,halo)
    im=im*(1-al[...,None])+(g[...,None]*np.array([244,241,238.])+(1-g[...,None])*8)*al[...,None]
    im[R2:R3,:SEAM]=strip(st,col,SEAM,R3-R2);im[R3:,:SEAM]=PAPER;im[1246:,:700]=PAPER
    im=grain(im);pi=Image.fromarray(im.astype('uint8'));d=ImageDraw.Draw(pi)
    b=fit(d,ko,20,SEAM-20,R3+172,'BlackHanSans.ttf')
    txt(d,line,20,R3+252,FT('pret-700.otf',60));txt(d,rec,20,R3+326,FT('pret-700.otf',60))
    d.line([(0,1246),(700,1246)],fill=INK,width=3);d.line([(SEAM,1246),(SEAM,HH)],fill=INK,width=3);d.line([(0,R3+338),(SEAM,R3+338)],fill=INK,width=0)
    f=FT('barlow-700.ttf',60);k=FT('pret-700.otf',34);x=20
    for i,(n,u) in enumerate(cells):
        x=20 if i==0 else SEAM+20;d.text((x,1322),n,font=f,fill=INK,anchor='ls');d.text((x+f.getlength(n)+6,1322),u,font=k,fill=INK,anchor='ls')
    txt(d,date,1060,1322,FT('barlow-700.ttf',44),'r')
    pi.save(O/f'{name}.png');return pi
LIME,RED,YEL=(196,236,12),(238,62,30),(255,196,20)
p0=Image.open(A/'panther.png').convert('RGBA');z=np.asarray(p0).astype('float32').copy()
sh=np.zeros(z.shape[:2],'float32');cv2.fillPoly(sh,[np.array([(1232,905),(1300,885),(1352,880),(1350,925),(1338,968),(1236,985)],'int32')],1.);z[...,:3]*=(1-.9*cv2.GaussianBlur(sh,(0,0),4))[...,None]   # 그린 티 나는 앞니를 그늘로
p0=Image.fromarray(z.astype('uint8'))
pan=place(p0,1.0,-528,-66)
BLUE=(60,126,255);T3=((590,16,1064,250),(560,260,1064,496))
X=[poster('a',LIME,'SAT','WIN',pan,'토운완','3일 연속','2승 5무',[('40','세트'),('2,910','kg')],'2026.12.26','fur',R2=670,R3=866,title=T3),
 poster('a2',YEL,'SUN','DRAW',pan,'일운완','지난번 나와','비김',[('22','세트'),('610','초')],'2026.12.27','fur',R2=670,R3=866,title=((590,16,1064,250),(520,260,1064,496))),
 poster('a3',BLUE,'WED','LOST',pan,'수운완','지난번 나한테','짐',[('6','세트'),('936','kg')],'2027.01.06','fur',R2=670,R3=866,title=((590,16,1064,250),(530,260,1064,496)))]
db=place(Image.open(P/'close.png').convert('RGBA'),1.12,-60,-90)
X.append(poster('b',LIME,'SAT','WIN',db,'토운완','3일 연속','2승 5무',[('40','세트'),('2,910','kg')],'2026.12.26','iron',R2=670,R3=866,title=((330,20,1060,232),(330,242,1060,470))))
s=Image.new('RGB',(1360,1790),(250,250,250));d=ImageDraw.Draw(s)
for i,(p,t) in enumerate(zip(X,['1 표범 · 이긴 날','1 표범 · 비긴 날','1 표범 · 진 날 (가짜 기록)','2 덤벨 · 이긴 날'])):
    x,y=27+i%2*667,16+i//2*890;d.text((x,y),t,font=FT('pret-700.otf',36),fill=(20,20,20));s.paste(p.resize((640,800),Image.LANCZOS),(x,y+56))
s.save(O/'sheet.png')
