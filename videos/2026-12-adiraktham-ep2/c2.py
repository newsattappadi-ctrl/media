# ആദിരക്തം ഭാഗം 2 — cinematic documentary v2
import sys, os, json, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/home/claude/adi1')
import title3d
W,H=1080,1920; FPS=25; BAR=150; XF=0.45
T='/home/claude/adi2/c2/'; os.makedirs(T,exist_ok=True)
L='/home/claude/media/assets/library/'; A='/home/claude/media/assets/audio/'
FD='/home/claude/fonts2/'
NAVY,BLUE,TINT=(6,54,74),(10,122,191),(124,200,255)
INK=(52,30,14)
def font(n,s,v=None):
    f=ImageFont.truetype(FD+n,int(s),layout_engine=ImageFont.Layout.RAQM)
    if v: f.set_variation_by_name(v)
    return f
SERIF=lambda s:font('NotoSerifMalayalam.ttf',s,'Black')
SERIFB=lambda s:font('NotoSerifMalayalam.ttf',s,'Bold')
ANEK=lambda s,v='SemiBold':font('AnekMalayalam.ttf',s,v)
BALOO=lambda s:font('BalooChettan2.ttf',s,'ExtraBold')
CINZEL=lambda s:font('Cinzel.ttf',s,'Bold')
def ease(x): x=max(0.,min(1.,x)); return x*x*(3-2*x)
def eout(x): x=max(0.,min(1.,x)); return 1-(1-x)**3
logo=Image.open('/home/claude/na/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
cred=json.load(open(L+'credits.json')); cred.update(json.load(open('/home/claude/adi2/newcred.json')))
PARCH=Image.open(L+'adi1_parchment.jpg').convert('RGB').resize((W,H))
AI='AI ചിത്രീകരണം'

GAP=0.3
VD=[14.72,8.32,27.80,20.96,19.88,16.08,12.40,17.52]
SS=[0.0]
for d_ in VD[:-1]: SS.append(round(SS[-1]+d_+GAP,3))
S0,S1,S2,S3,S4,S5,S6,S7=SS
TV=round(S7+VD[7]+0.12,2); END=TV+6
NX=S7+12.2   # next card starts on "ആദിരക്തം"
SHOTS=[
 (0,7.6,'vid','e2c_drop.mp4','film',dict(tag=AI)),
 (7.6,11.7,'img','e2_admixture.jpg','film',dict(tag='ദക്ഷിണേഷ്യൻ ജനതകളുടെ ജനിതക ഘടന')),
 (11.7,S1,'img','mall_thavalam_2.jpg','film',dict(tag='മല്ലീശ്വരൻ മലനിര, താവളം',place=('അട്ടപ്പാടി',0.25))),
 (S1,S2,'card','title',None,{}),
 (S2,S2+3.9,'card','year60',None,{}),
 (S2+3.9,S2+9.4,'card','map_route',None,{}),
 (S2+9.4,S2+13.1,'vid','e2c_shell.mp4','film',dict(tag=AI)),
 (S2+13.1,S2+16.5,'vid','e2c_shore.mp4','film',dict(tag=AI)),
 (S2+16.5,S2+22.8,'vid','e2c_arrive.mp4','film',dict(tag=AI,place=('ഇന്ത്യ',1.6))),
 (S2+22.8,S3,'card','aasi',None,{}),
 (S3,S3+5.0,'vid','e2c_farmers.mp4','film',dict(tag=AI,place=('ഇറാൻ',1.8))),
 (S3+5.0,S3+8.1,'vid','e2c_steppe.mp4','film',dict(tag=AI,place=('മധ്യേഷ്യ',0.3))),
 (S3+8.1,S3+12.9,'card','mix',None,{}),
 (S3+12.9,S4,'img','e2_crowd.jpg','bw',dict(tag='ശിവരാത്രി ഉത്സവത്തിലെ ജനക്കൂട്ടം')),
 (S4,S4+6.6,'card','dna',None,{}),
 (S4+6.6,S4+11.6,'card','map_south',None,{}),
 (S4+11.6,S4+13.6,'img','e2_paniyan2.jpg','bw',dict(tag='പണിയർ (1909)',place=('പണിയർ',0.1))),
 (S4+13.6,S4+15.7,'img','e2_irula_chingleput.jpg','bw',dict(tag='ഇരുള പുരുഷൻ (1909)',place=('ഇരുളർ',0.2))),
 (S4+15.7,S5,'img','mall_thavalam_4.jpg','film',dict(tag='മല്ലീശ്വരൻ മലനിര, താവളം',place=('അട്ടപ്പാടി',0.3))),
 (S5,S5+4.2,'card','map_andaman',None,{}),
 (S5+4.2,S5+9.4,'vid','e2c_andaman.mp4','film',dict(tag=AI,place=('ആൻഡമാൻ ദ്വീപുകൾ',0.3))),
 (S5+9.4,S5+12.4,'img','e2_andaman_map.jpg','warm',dict(tag='ആൻഡമാനിലെ ഭാഷകൾ — തെക്ക് ഓംഗെ')),
 (S5+12.4,S6,'img','e2_genome_tree.jpg','warm',dict(tag='ജനിതക വംശവൃക്ഷം: SAsia, Onge')),
 (S6,S6+7.9,'img','e2_old_tribal_lady.jpg','warm',dict(tag='ആദിവാസി മുത്തശ്ശി, കേരളം')),
 (S6+7.9,S7,'card','chapter',None,{}),
 (S7,S7+4.0,'card','map_out',None,{}),
 (S7+4.0,S7+9.4,'vid','e2c_cave.mp4','film',dict(tag=AI)),
 (S7+9.4,NX,'card','map_island',None,{}),
 (NX,TV,'card','next',None,{}),
 (TV,END,'card','end',None,{}),
]
QUICK=set()
def R(base,lst): return [(base+a,base+b,t) for a,b,t in lst]
SUBS=R(S0,[(0.22,1.7,'ഒരു തുള്ളി രക്തം.'),(2.08,3.8,'അതിനുള്ളിൽ ഒളിഞ്ഞിരിക്കുന്നത്,'),(4.0,7.6,'അറുപതിനായിരം വർഷം നീണ്ട ഒരു യാത്രയുടെ ഭൂപടം.'),
  (8.12,11.6,'ആ ഭൂപടം വായിച്ച ശാസ്ത്രജ്ഞർ ഒടുവിൽ ചെന്നുനിന്നത്,'),(11.94,14.6,'നമ്മുടെ മലകളിലെ ഒരു ജനതയിൽ.')])+\
 R(S2,[(0.3,3.7,'കാലം, അറുപതിനായിരം വർഷങ്ങൾക്കപ്പുറം.'),(4.79,8.6,'ആഫ്രിക്കയിൽനിന്ന് ഒരു ചെറുസംഘം മനുഷ്യർ പുറപ്പെടുന്നു.'),
  (9.6,13.1,'കടൽത്തീരങ്ങളിലൂടെ, മീനും ചിപ്പിയും തേടി,'),(13.35,15.9,'തലമുറകളോളം നീണ്ട നടത്തം.'),(16.66,19.8,'ഒടുവിൽ അവർ ഈ മണ്ണിൽ കാലുകുത്തി.'),
  (20.38,22.5,'ഇന്ത്യയിലെ ആദ്യ മനുഷ്യർ.'),(22.99,25.0,'ശാസ്ത്രം അവർക്കൊരു പേരിട്ടു.')])+\
 R(S3,[(0.26,3.0,'പിന്നീട് പലരും ഈ മണ്ണിലേക്ക് വന്നു.'),(3.51,5.3,'ഇറാനിലെ ആദിമ കർഷകർ.'),(5.72,8.0,'മധ്യേഷ്യൻ പുൽമേടുകളിലെ ഇടയർ.'),
  (13.25,18.1,'ഇന്ന് ഇന്ത്യയിലെ ഓരോ മനുഷ്യന്റെയും സിരകളിൽ, കൂടിയും കുറഞ്ഞും,'),(18.24,20.9,'ആ ആദിമ പൂർവികരുടെ രക്തമുണ്ട്.')])+\
 R(S4,[(0.31,5.0,'എന്നാൽ ആ രക്തം ഏറ്റവും തനിമയോടെ ഇന്നും ഒഴുകുന്നത്'),(6.82,11.4,'ജനിതക പഠനങ്ങൾ വിരൽചൂണ്ടുന്നത് ദക്ഷിണേന്ത്യയിലെ ചില ഗോത്രങ്ങളിലേക്ക്.'),
  (15.17,15.9,'അതെ.'),(15.96,19.8,'അട്ടപ്പാടിയുടെ മലകളിൽ ഇന്നും ജീവിക്കുന്ന അതേ ഇരുളർ.')])+\
 R(S5,[(0.26,3.9,'ആ ആദിമ പൂർവികർക്ക് ഒരു വിദൂര ബന്ധുവുണ്ട്.'),(4.33,6.1,'ബംഗാൾ ഉൾക്കടലിന്റെ നടുവിൽ,'),(6.46,9.3,'ആൻഡമാൻ ദ്വീപുകളിലെ ഓംഗെ ജനത.'),
  (9.87,12.4,'ആയിരത്തിലേറെ കിലോമീറ്റർ കടലിനപ്പുറം,'),(12.72,15.9,'ഒരേ വേരിൽനിന്ന് പിരിഞ്ഞ രണ്ട് ശാഖകൾ.')])+\
 R(S6,[(0.29,1.8,'ഒന്നോർത്തുനോക്കൂ.'),(2.01,5.8,'നാം കാട്ടുമനുഷ്യർ എന്ന് വിളിച്ച് മാറ്റിനിർത്തിയവരുടെ ഉള്ളിലാണ്,'),
  (9.06,12.3,'ഈ നാടിന്റെ ഏറ്റവും പഴയ ഓർമ.')])+\
 R(S7,[(0.28,3.6,'പക്ഷേ ആ രക്തം ഇന്ത്യയിൽ ഒതുങ്ങിയില്ല.'),(4.09,7.6,'കടലിനക്കരെ, ഒരു ദ്വീപിലെ കാടുകളിൽ,'),(7.96,9.35,'ഇന്നും ജീവിക്കുന്നുണ്ട്'),(9.55,12.0,'ഇരുളരുടെ ഒരു രക്തബന്ധു.')])
LEAKS=[S1-0.2,S2-0.2,S3-0.2,S5-0.2,S7-0.2]

GRADE={'film':"eq=saturation=0.8:contrast=1.1:gamma=0.95,colorbalance=rs=0.05:bs=-0.04:rm=0.03:bm=-0.02:rh=0.04:bh=-0.05",
       'fire':"eq=saturation=0.95:contrast=1.12,colorbalance=rs=0.06:rm=0.05:bm=-0.04",
       'warm':"eq=saturation=0.8:contrast=1.05,colorbalance=rm=0.05:bm=-0.04",
       'dark':"eq=saturation=0.6:brightness=-0.08:contrast=1.15,colorbalance=bs=0.04",
       'bw':"hue=s=0,eq=contrast=1.3:brightness=-0.02,colorchannelmixer=rr=1.06:gg=0.98:bb=0.86"}
def pipe_enc(out):
    return subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
def parch(dark=0.0,t=0):
    z=1.0+0.03*t/8; im=PARCH.resize((int(W*z),int(H*z))); x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H))
    if dark: im=Image.eval(im,lambda v:int(v*(1-dark)))
    return im.convert('RGBA')
def txt(im,xy,s,f,fill,a=1.0,anchor='mm',shadow=0):
    if a<=0: return
    L_=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(L_)
    if shadow:
        d.text((xy[0]+3,xy[1]+4),s,font=f,fill=(0,0,0,int(160*a)),anchor=anchor); L_=L_.filter(ImageFilter.GaussianBlur(shadow)); d=ImageDraw.Draw(L_)
    d.text(xy,s,font=f,fill=fill[:3]+(int(255*a),),anchor=anchor); im.alpha_composite(L_)

GEO=json.load(open('/home/claude/geo/land50.geojson'))['features']
RED=(165,32,26)
MAPS={
 'map_route':dict(bb=(22,96,-14,42),title='ആദിമ മനുഷ്യരുടെ യാത്ര',sub='~60,000 വർഷം മുമ്പ്',
     route=[(37.5,3),(40,9),(43.3,12.6),(48,14.2),(53,16.5),(57.5,20),(59.2,22.8),(62,25.2),(66.5,24.8),(69.5,22.4),(72.6,19.6),(74.3,15.2),(75.6,12.6),(76.6,11.1)],
     rt=(0.35,3.6),labels=[(31,11,'ആഫ്രിക്ക',0.2),(45,24,'അറേബ്യ',1.4),(80,22,'ഇന്ത്യ',2.6)],pins=[(76.6,11.1,'അട്ടപ്പാടി',3.9)]),
 'map_south':dict(bb=(67,91,5,26),title='ദക്ഷിണേന്ത്യ',sub='ആദിരക്തം ഏറ്റവും തനിമയോടെ',
     labels=[(77.2,20,'ഇന്ത്യ',0.3)],rings=[(76.2,11.6,0.5),(78.5,12.6,0.9),(76.9,10.0,1.2),(79.2,13.8,1.5)],pins=[(76.6,11.1,'അട്ടപ്പാടി',1.9)]),
 'map_andaman':dict(bb=(70,97,3,24),title='ബംഗാൾ ഉൾക്കടൽ',sub='',
     labels=[(77.5,19,'ഇന്ത്യ',0.2),(87.5,15.5,'ബംഗാൾ ഉൾക്കടൽ',0.6)],pins=[(76.6,11.1,'അട്ടപ്പാടി',0.3),(92.6,10.8,'ഓംഗെ · ആൻഡമാൻ',2.3)],
     arc=((76.6,11.1),(92.6,10.8),0.8,1.6,'ആയിരത്തിലേറെ കി.മീ.')),
 'map_out':dict(bb=(68,94,2,24),title='കടലിനക്കരെ',sub='',labels=[(77.5,19,'ഇന്ത്യ',0.2)],pins=[(76.6,11.1,'അട്ടപ്പാടി',0.2)],
     rays=[(80.8,7.6),(86,6),(90.5,9.5)]),
 'map_island':dict(bb=(72,86,3.5,15),title='ഒരു ദ്വീപ്…',sub='',pins=[(76.6,11.1,'അട്ടപ്പാടി',0.0)],q=(80.7,7.8,0.4),
     arc=((76.6,11.1),(80.6,8.2),0.2,1.0,'')),
}
_MB={}
def map_base(k):
    if k in _MB: return _MB[k]
    m=MAPS[k]; lo0,lo1,la0,la1=m['bb']; X0,X1,Y0,Y1=50,W-50,BAR+330,1370
    s=min((X1-X0)/(lo1-lo0),(Y1-Y0)/(la1-la0)); mw=(lo1-lo0)*s; mh=(la1-la0)*s
    ox=X0+((X1-X0)-mw)/2; oy=Y0+((Y1-Y0)-mh)/2
    P=lambda lo,la:(ox+(lo-lo0)*s,oy+(la1-la)*s)
    SC=2; im=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(im)
    for f in GEO:
        g=f['geometry']; polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        for poly in polys:
            ring=poly[0]
            xs=[p[0] for p in ring]; ys=[p[1] for p in ring]
            if max(xs)<lo0-5 or min(xs)>lo1+5 or max(ys)<la0-5 or min(ys)>la1+5: continue
            pts=[(P(*p)[0]*SC,P(*p)[1]*SC) for p in ring]
            if len(pts)>2: d.polygon(pts,fill=(232,214,178,255),outline=(70,45,22,255),width=3)
    im=im.resize((W,H),Image.LANCZOS)
    # frame
    fr_=Image.new('RGBA',(W,H),(0,0,0,0)); fd=ImageDraw.Draw(fr_)
    fd.rectangle([ox-6,oy-6,ox+mw+6,oy+mh+6],outline=(225,205,170,200),width=3)
    mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rectangle([ox,oy,ox+mw,oy+mh],fill=255)
    land=Image.new('RGBA',(W,H),(0,0,0,0)); land.paste(im,(0,0),mask)
    _MB[k]=(land,fr_,P,(ox,oy,mw,mh)); return _MB[k]
def bez(p,q,h,u):
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2-h
    return ((1-u)**2*p[0]+2*(1-u)*u*mx+u*u*q[0],(1-u)**2*p[1]+2*(1-u)*u*my+u*u*q[1])
def pin(d,x,y,lab,a,main,t):
    if a<=0: return
    r=14 if main else 11; col=NAVY if main else (110,20,16)
    if main:
        pr=r+46*((t*1.1)%1); d.ellipse([x-pr,y-pr,x+pr,y+pr],outline=BLUE+(int(230*a*(1-(t*1.1)%1)),),width=5)
    d.ellipse([x-r,y-r,x+r,y+r],fill=col+(int(255*a),),outline=(255,255,255,int(255*a)),width=4)
def draw_map(k,t):
    m=MAPS[k]; land,frm,P,(ox,oy,mw,mh)=map_base(k)
    im=parch(0.62,t); sea=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sea).rectangle([ox,oy,ox+mw,oy+mh],fill=(28,22,16,150)); im.alpha_composite(sea)
    im.alpha_composite(land); im.alpha_composite(frm)
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    if 'route' in m:
        pts=[P(*p) for p in m['route']]; t0,dd=m['rt']; u=eout((t-t0)/dd)
        segl=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(segl); want=tot*u; acc=0; drawn=[pts[0]]
        for i,sl in enumerate(segl):
            if acc+sl<=want: drawn.append(pts[i+1]); acc+=sl
            else:
                f_=(want-acc)/sl if sl else 0; drawn.append((pts[i][0]+(pts[i+1][0]-pts[i][0])*f_,pts[i][1]+(pts[i+1][1]-pts[i][1])*f_)); break
        if u>0 and len(drawn)>1:
            d.line(drawn,fill=RED+(90,),width=18,joint='curve'); d.line(drawn,fill=RED+(255,),width=7,joint='curve')
            hx,hy=drawn[-1]; d.ellipse([hx-12,hy-12,hx+12,hy+12],fill=(255,210,160,255))
    if 'arc' in m:
        p0,p1,t0,dd,lab=m['arc']; a_=P(*p0); b_=P(*p1); h=abs(b_[0]-a_[0])*0.28; u=eout((t-t0)/dd)
        if u>0:
            n=40; seg=[bez(a_,b_,h,u*j/n) for j in range(n+1)]
            for j in range(0,n,2): d.line([seg[j],seg[j+1]],fill=RED+(255,),width=6)
            if lab and u>=1:
                mx,my=bez(a_,b_,h,0.5); al=ease((t-t0-dd)/0.4)
                f=ANEK(38,'Bold'); tw=d.textlength(lab,font=f)
                d.rounded_rectangle([mx-tw/2-18,my-78,mx+tw/2+18,my-24],radius=10,fill=NAVY+(int(220*al),)); d.text((mx,my-51),lab,font=f,fill=(255,255,255,int(255*al)),anchor='mm')
    if 'rays' in m:
        a_=P(76.6,11.1)
        for j,r_ in enumerate(m['rays']):
            b_=P(*r_); u=eout((t-0.4-0.35*j)/1.4)
            if u<=0: continue
            n=30; seg=[bez(a_,b_,40,u*i/n) for i in range(n+1)]
            for i in range(0,n,2): d.line([seg[i],seg[i+1]],fill=RED+(230,),width=5)
    if 'rings' in m:
        for (lo,la,t0) in m['rings']:
            x,y=P(lo,la); a=ease((t-t0)/0.4)
            if a>0:
                r=10+30*((t-t0)*0.9%1); d.ellipse([x-r,y-r,x+r,y+r],outline=RED+(int(220*a*(1-(t-t0)*0.9%1)),),width=4); d.ellipse([x-7,y-7,x+7,y+7],fill=RED+(int(255*a),))
    lab_draw=[]
    for (lo,la,s_,t0) in m.get('labels',[]):
        x,y=P(lo,la); lab_draw.append((x,y,s_,ease((t-t0)/0.5),SERIFB(46),(60,35,15)))
    for (lo,la,s_,t0) in m.get('pins',[]):
        x,y=P(lo,la); a=ease((t-t0)/0.4); main=s_=='അട്ടപ്പാടി'; pin(d,x,y,s_,a,main,t)
        if a>0:
            f=BALOO(40); tw=d.textlength(s_,font=f); lx=min(max(x,tw/2+70),W-tw/2-70); ly=y+52
            d.rounded_rectangle([lx-tw/2-16,ly-28,lx+tw/2+16,ly+28],radius=10,fill=(NAVY if main else (110,20,16))+(int(225*a),)); d.text((lx,ly+2),s_,font=f,fill=(255,255,255,int(255*a)),anchor='mm')
    if 'q' in m:
        lo,la,t0=m['q']; x,y=P(lo,la); a=ease((t-t0)/0.5); sc=1.4-0.4*eout((t-t0)/0.6)
        if a>0:
            d.ellipse([x-60,y-60,x+60,y+60],outline=RED+(int(200*a),),width=5)
            d.text((x,y),'?',font=CINZEL(int(110*sc)),fill=(255,240,215,int(255*a)),anchor='mm')
    im.alpha_composite(ov)
    for (x,y,s_,a,f,c) in lab_draw: txt(im,(x,y),s_,f,c,a=a)
    txt(im,(W/2,BAR+150),m['title'],SERIF(76),(255,240,215),a=ease(t/0.5),shadow=6)
    if m['sub']: txt(im,(W/2,BAR+245),m['sub'],ANEK(44,'Bold'),TINT,a=ease((t-0.2)/0.5),shadow=4)
    lw=int(260*eout((t-0.3)/0.6)); ImageDraw.Draw(im).rectangle([W/2-lw,BAR+290,W/2+lw,BAR+295],fill=BLUE)
    return im
def helix(im,t,cx,cy,h,a):
    d=ImageDraw.Draw(im); n=26
    for j in range(n):
        y=cy-h/2+h*j/(n-1); ph=t*1.6+j*0.45; x1=cx+140*math.sin(ph); x2=cx-140*math.sin(ph); z=math.cos(ph)
        al=int(255*a*(0.45+0.55*(z+1)/2))
        d.line([(x1,y),(x2,y)],fill=(200,170,130,int(al*0.45)),width=4)
        for (x,zz,c) in ((x1,z,RED),(x2,-z,BLUE)):
            r=9+5*(zz+1)/2; d.ellipse([x-r,y-r,x+r,y+r],fill=c+(int(255*a*(0.5+0.5*(zz+1)/2)),))
def card(kind,dur,out):
    fr=int(round(dur*FPS)); enc=pipe_enc(out); rnd=random.Random(5)
    dust=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(5,25),rnd.uniform(1,2.5)) for _ in range(70)]
    for i in range(fr):
        t=i/FPS
        if kind.startswith('map_'): im=draw_map(kind,t)
        elif kind=='year60':
            im=parch(0.55,t); p=eout(t/1.6); v=int(round(60000*p/500)*500) if p<1 else 60000
            jit=(0 if p>=1 else rnd.uniform(-3,3))
            txt(im,(W/2,H*0.40+jit),f'{v:,}',CINZEL(220),(255,236,200),shadow=8)
            txt(im,(W/2,H*0.40+165),'വർഷങ്ങൾക്കപ്പുറം',SERIFB(70),(240,220,190),a=ease((t-0.3)/0.5),shadow=6)
            lw=int(320*eout((t-0.5)/0.6)); d=ImageDraw.Draw(im); d.rectangle([W/2-lw,H*0.40+232,W/2+lw,H*0.40+237],fill=BLUE)
        elif kind=='aasi':
            im=parch(0.0,t); d=ImageDraw.Draw(im)
            txt(im,(W/2,420),'ശാസ്ത്രം നൽകിയ പേര്',SERIFB(52),INK,a=ease(t/0.5))
            txt(im,(W/2,640),'പുരാതന',SERIF(110),INK,a=ease((t-1.9)/0.5))
            txt(im,(W/2,790),'ദക്ഷിണേന്ത്യൻ',SERIF(110),INK,a=ease((t-2.15)/0.5))
            txt(im,(W/2,940),'പൂർവികർ',SERIF(110),(120,20,20),a=ease((t-2.4)/0.5))
            ts=(t-3.0)/0.5
            if ts>0:
                s=1.5-0.5*eout(ts); st=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(st); a=int(255*ease(ts))
                sd.rounded_rectangle([W/2-300*s,1150-60*s,W/2+300*s,1150+60*s],radius=12,outline=NAVY+(a,),width=7)
                sd.text((W/2,1133),'AASI',font=CINZEL(int(62*s)),fill=NAVY+(a,),anchor='mm')
                sd.text((W/2,1190),'Ancient Ancestral South Indians',font=ANEK(int(26*s),'Bold'),fill=NAVY+(a,),anchor='mm')
                st=st.rotate(-4,center=(W/2,1150),resample=Image.BICUBIC); im.alpha_composite(st)
            txt(im,(W/2,1300),'~50,000–65,000 വർഷം മുമ്പ് ഇന്ത്യയിൽ',ANEK(36,'Bold'),(70,45,20),a=ease((t-3.4)/0.5))
        elif kind=='mix':
            im=Image.new('RGBA',(W,H),(10,8,6,255)); im=Image.blend(im,parch(0.85,t),0.35)
            bl=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(bl)
            m_=eout((t-0.4)/2.6)
            cols=[((150,30,24),(W/2,760),'ആദിരക്തം'),((205,150,60),(W/2-260,560),'ഇറാനിയൻ കർഷകർ'),((120,140,160),(W/2+260,560),'സ്റ്റെപ്പി ഇടയർ')]
            for j,(c,(x,y),lab) in enumerate(cols):
                tx,ty=W/2,700; x_=x+(tx-x)*m_*(0.15 if j==0 else 0.7); y_=y+(ty-y)*m_*(0.15 if j==0 else 0.7); r=(230 if j==0 else 160)
                bd.ellipse([x_-r,y_-r,x_+r,y_+r],fill=c+(200,))
            bl=bl.filter(ImageFilter.GaussianBlur(32)); im.alpha_composite(bl)
            for j,(c,(x,y),lab) in enumerate(cols[1:]):
                txt(im,(x,y-215),lab,ANEK(48,'Bold'),(240,225,200),a=ease((t-0.2)/0.4)*(1-ease((t-2.2)/0.4)),shadow=4)
            txt(im,(W/2,1060),'രക്തങ്ങൾ കലർന്നു.',SERIF(84),(255,245,230),a=ease((t-0.1)/0.5)*(1-ease((t-1.7)/0.3)),shadow=6)
            txt(im,(W/2,1060),'പക്ഷേ, ആദിരക്തം',SERIF(84),(255,245,230),a=ease((t-2.1)/0.5),shadow=6)
            txt(im,(W/2,1190),'മാഞ്ഞില്ല.',SERIF(110),(235,80,60),a=ease((t-3.0)/0.4),shadow=8)
        elif kind=='dna':
            im=Image.new('RGBA',(W,H),(8,7,6,255)); im=Image.blend(im,parch(0.88,t),0.3)
            helix(im,t,W/2,760,900,ease(t/0.6)*(1-0.55*ease((t-4.9)/0.5)))
            txt(im,(W/2,780),'എവിടെ?',SERIF(150),(255,245,230),a=ease((t-5.1)/0.4),shadow=10)
        elif kind=='chapter':
            im=parch(0.05,t); d=ImageDraw.Draw(im)
            ow=int(330*eout(t/0.7)); d.rectangle([W/2-ow,520,W/2+ow,524],fill=INK); d.rectangle([W/2-ow,1180,W/2+ow,1184],fill=INK)
            txt(im,(W/2,610),'അധ്യായം ഒന്ന്',ANEK(46,'Bold'),(110,70,35),a=ease((t-0.1)/0.5))
            txt(im,(W/2,780),'ഇന്ത്യയുടെ',SERIF(104),INK,a=ease((t-0.2)/0.5))
            txt(im,(W/2,940),'ആദ്യ അധ്യായം',SERIF(112),(120,20,20),a=ease((t-0.45)/0.5))
            txt(im,(W/2,1090),'ഏറ്റവും പഴയ ഓർമ',SERIFB(56),(70,45,20),a=ease((t-1.3)/0.5))
        elif kind=='end':
            im=parch(0.45,t)
            l=logo.copy(); l.thumbnail((250,250)); im.alpha_composite(l,(int(W/2-l.width/2),460))
            txt(im,(W/2,800),'NEWS ATTAPPADI',CINZEL(84),(255,240,215),shadow=6)
            txt(im,(W/2,890),'Follow @newsattappadi',ANEK(54,'Bold'),TINT,shadow=4)
            txt(im,(W/2,980),'ആദിരക്തം — ശിലായുഗം മുതൽ ഇന്നുവരെ',SERIFB(40),(240,225,200))
            cs=sorted({cred.get(s[3],{}).get('credit','') for s in SHOTS if s[2]=='img'}-{''})
            d=ImageDraw.Draw(im); y=1080; f=ANEK(25,'Medium')
            def wrap(t_,f_,mw):
                o,c=[],''
                for w in t_.split(' '):
                    x=(c+' '+w).strip()
                    if d.textlength(x,font=f_)<=mw or not c: c=x
                    else: o.append(c); c=w
                if c:o.append(c)
                return o
            for ln_ in wrap('ചിത്രങ്ങൾ: '+' | '.join(cs),f,W-160)+wrap('പ്രാചീന ജീവിത ദൃശ്യങ്ങൾ: AI ചിത്രീകരണം (Magnific) · ഭൂപടം: Natural Earth',f,W-160)+wrap('അവലംബം: Narasimhan et al. 2019 (Science); Mellars et al. 2013 (PNAS); Macaulay et al. 2005 (Science)',f,W-160):
                d.text((W/2,y),ln_,font=f,fill=(225,210,185),anchor='mm'); y+=36
        dl=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(dl)
        for (x,y,v,r) in dust:
            yy=(y-v*t)%H; dd.ellipse([x-r,yy-r,x+r,yy+r],fill=(255,235,200,90))
        im.alpha_composite(dl)
        enc.stdin.write(im.convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()

def build_bg():
    # ---------------- bg segments ----------------
    segs=[]
    for i,(a,b,kind,src,g,o) in enumerate(SHOTS):
        xf=0 if i==len(SHOTS)-1 else (0.15 if (i in QUICK or i+1 in QUICK) else XF)
        dur=b-a+xf; out=T+f'b{i:02d}.mp4'; fr=int(round(dur*FPS))
        if os.environ.get('REDO') and str(i) not in os.environ['REDO'].split(',') and os.path.exists(out):
            segs.append((out,a,xf)); continue
        if kind=='card':
            if src=='title':
                title3d.render_title(out,dur,A+'e2c_shore.mp4',L+'a1_dolmen.jpg','ഭാഗം 2  ·  ജീനുകളിലെ രഹസ്യം','ശിലായുഗം മുതൽ ഇന്നുവരെ','/home/claude/na/logo.png')
            elif src=='next':
                title3d.render_title(out,dur,A+'e2c_cave.mp4',L+'a1_dolmen.jpg','കടലിനക്കരെ ഒരു രക്തബന്ധം','അടുത്ത ഭാഗം · ഉടൻ','/home/claude/na/logo.png',mode='next')
            else: card(src,dur,out)
        elif kind=='vid':
            ss=o.get('ss',0); cd=5.04-ss; sp=min(1.0,cd/dur)
            vf=f"setpts=PTS/{sp:.4f},fps={FPS},crop=iw*0.96:ih*0.96,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{GRADE[g]}"
            subprocess.run(['ffmpeg','-y','-v','error','-ss',str(ss),'-i',A+src,'-vf',vf,'-frames:v',str(fr),'-an','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',out],check=True)
        else:
            z=f"1.0+0.12*on/{fr}" if i%2==0 else f"1.12-0.12*on/{fr}"
            xm="iw/2-(iw/zoom/2)+(iw*0.02)*on/%d"%fr if i%3==0 else "iw/2-(iw/zoom/2)"
            vf=f"scale={int(W*1.3)}:{int(H*1.3)}:force_original_aspect_ratio=increase,crop={int(W*1.3)}:{int(H*1.3)},zoompan=z='{z}':x='{xm}':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{H}:fps={FPS},{GRADE[g]}"
            subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-i',L+src,'-vf',vf,'-frames:v',str(fr),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',out],check=True)
        segs.append((out,a,xf))
        print('seg',i,src,round(dur,2),flush=True)
    # xfade chain
    inp=[]; fc=''; prev='0:v'
    for k,(p,a,xf) in enumerate(segs): inp+=['-i',p]
    for k in range(1,len(segs)):
        off=segs[k][1]; xf=segs[k-1][2]
        tr='fade' if xf<0.3 else 'dissolve'
        fc+=f"[{prev}][{k}:v]xfade=transition={tr}:duration={xf}:offset={off:.3f}[x{k}];"; prev=f'x{k}'
    fc=fc.rstrip(';')
    subprocess.run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',fc,'-map',f'[{prev}]','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',T+'bg.mp4'],check=True)
    print('bg ok',flush=True)

if __name__=='__main__': build_bg()
