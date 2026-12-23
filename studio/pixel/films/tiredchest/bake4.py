"""the hill runner, the four treatments, the night street"""
from room import *
from bake2 import soft
R=load_('rig')
def runner():
    o=[]
    cam=camera(0,2,268,(0,-.02,0))
    for i in range(10):
        q=i/10*2*math.pi;s=math.sin(q);c=math.cos(q);P=dict(rroot=(0,64,0),root=(0,.022*abs(c),0),waist=(15,0,0),neck=(-20+3*s,-6,0),hipL=(-26-38*s,0,-3),hipR=(-26+38*s,0,3),knL=(42+38*max(0,c)-10*s,0,0),knR=(42+38*max(0,-c)+10*s,0,0),anL=(8,0,0),anR=(8,0,0),shL=(-4+42*s,0,-8),shR=(-4-42*s,0,8),elL=(-78,-10,0),elR=(-78,10,0),twL=80,twR=-80)
        f=dict(jaw=.34,cry=.2,lid=-.05,red=.5);d=paintb(render(boy(P,.5+.5*math.sin(2*q),**f),cam,aon=14,edge=.016,line=(18,6,18)),**f);o.append(pk(d))
    dump('run',o)
def shell_mask(P,pts):pass
def maskface():
    """clear child mask on his sleepy face: rendered twice, blended"""
    P=dict(R['G'][0],neck=(2,10,8));G,m=P,R['G'][1];f=dict(jaw=.12,lid=.62,pale=.18,red=0.,gaze=(0,-.1));cam=camera(-6,5,1080,tuple(tow(P,np.array([[0,6.95,.6]]))[0]+np.array([0,-.035,0])));o={}
    d=render(room(),cam,aon=8,edge=.03);a=d['im'];a[~d['m']]=(60,80,140);o['bg']=soft(a)
    th=np.linspace(0,2*np.pi,44,endpoint=False);cx,cy=0.,6.70;L=[]
    for rx,ry,z in((.60,.62,1.02),(.58,.60,1.12),(.52,.53,1.45),(.42,.42,1.75),(.30,.29,1.96),(.15,.15,2.04),(.10,.10,2.05)):L.append(np.stack([cx+rx*np.sin(th)*(1-.20*np.cos(th)*(np.cos(th)>0)),cy+ry*np.cos(th)*1.05,np.full(44,z)-.35*np.abs(np.sin(th))**2*(z<1.2)],1))
    mk=loft(L);W_=lambda v:tow(P,v);tb=lambda pts,r,n=40:(lambda C:cat(*[cyl(C[i],C[i+1],r,10) for i in range(len(C)-1)]))(W_(np.stack([np.interp(np.linspace(0,len(pts)-1,n),range(len(pts)),np.array(pts)[:,k]) for k in range(3)],1)))
    col=lambda v:trimesh.Trimesh(W_(v.vertices),v.faces,process=False)
    port=cyl((0,6.62,1.95),(0,6.28,2.12),.17,20);clr=[cat(*[cyl((s*.36,6.70,1.62),(s*.47,6.70,1.72),.12,18) for s in(1,-1)])]
    st=cat(*[tb([(s*.55,6.72,1.1),(s*.80,6.85,.75),(s*.98,7.0,.1),(s*.98,7.05,-.5)],.0035) for s in(1,-1)]);tube_=tb([(0,6.30,2.10),(.05,5.95,2.2),(.35,5.4,2.0),(.9,4.9,1.7),(1.7,4.3,1.6)],.0085)
    for i,b in enumerate((.30,.40,.50)):
        base=mom(m)+boy(P,b,**f);d0=paintb(mface(render(base,cam,aon=16,edge=.008,line=(18,6,18))),**f);d0=mouthin(d0,.12)
        d1=render(base+[(col(mk),None,hx('0a4a44 188070 38b49a 74dcc0 b0f4e0 e6fff8 ffffff'),'gloss','mask'),(col(port),None,Q['chk'],'gloss','port'),(col(clr[0]),None,Q['white'],'gloss','valve'),(st,None,Q['grn'],'x','strap'),(tube_,None,hx('0a5a50 1c9a84 50d0b0 a4f4dc f0fffa'),'gloss','tube')],cam,aon=14,edge=.008,line=(8,40,44))
        nm=np.array(d1['names']+['']);p=nm[d1['pid']];im=d0['im'].copy();k=p=='mask';im[k]=(im[k]*.60+d1['im'][k]*.46).clip(0,255);e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0);im[e]=(176,255,232);hi=k&(np.clip(d1['N']@HH,0,1)**26>.5);im[hi]=(246,255,252);k=np.isin(p,['port','valve','strap','tube']);im[k]=d1['im'][k];g=pk(dict(im=im,m=d0['m']|d1['m']));o[i]=g
    tw=W_(np.array([(0,6.30,2.10),(.05,5.95,2.2),(.35,5.4,2.0),(.9,4.9,1.7),(1.7,4.3,1.6)]));o['tube']=proj(cam,tw)[:,:2];dump('mask',o)
def lp_(pr,n=50):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.sin(th),np.full(n,y),r*np.cos(th)],1) for r,y in pr])
def turn(m,ax,t=(0,0,0)):return trimesh.Trimesh(np.asarray(m.vertices)@rot(*ax).T+np.array(t),m.faces,process=False)
def props():
    from PIL import ImageFont,Image,ImageDraw
    o={};cam=camera(-18,14,113,(-.05,0,0));F=lambda n:ImageFont.truetype('/home/claude/px/vt.ttf',n)
    # spacer: long clear chamber lying on its side, child mask at the left, puffer standing in the right end
    ch=turn(lp_([(.0,-.72),(.26,-.72),(.40,-.60),(.42,-.50),(.42,.50),(.38,.60),(.0,.60)]),(0,0,-90));ms=turn(lp_([(.47,-1.02),(.50,-1.0),(.42,-.88),(.24,-.76),(.24,-.70)]),(0,0,-90));rg=cat(*[turn(lp_([(.42,y),(.445,y),(.445,y+.05),(.42,y+.05)]),(0,0,-90)) for y in(-.50,.44)])
    bl=hx('0a1e4a 143a86 2460c0 4c90e4 8cc0fa d4ecff ffffff')
    for i,pr in enumerate((0.,.5,1.)):
        bd=cat(rbox(.56,.80,-.12,.16,-.15,.15,.05,4),cyl((.86,-.16,0),(.86,.46,0),.165,30));cn=cat(cyl((.86,.30,0),(.86,.86-.12*pr,0),.115,26));cp=cyl((.86,.86-.12*pr,0),(.86,.90-.12*pr,0),.120,26)
        S_1=[(ms,None,Q['coral'],'gloss','smask'),(rg,None,Q['cob'],'gloss','ring'),(bd,None,bl,'gloss','puff'),(cn,None,Q['steel'],'gloss','can'),(cp,None,Q['white'],'gloss','cap')];d=render(S_1+[(ch,None,hx('10303c 1c5060 3c8090 78b4be b4dce0 e4fafa ffffff'),'gloss','cham')],cam,aon=16,aol=.6,edge=.05,line=(10,14,30));nm=np.array(d['names']+['']);p=nm[d['pid']];q=pk(d);x,y=q['o'];h,w=q['m'].shape;q['ch']=(p=='cham')[y:y+h,x:x+w];o['sp%d'%i]=q
    # small bottle and dosing cup for the steroid
    gl=lp_([(.0,-1.),(.50,-1.),(.56,-.94),(.56,.40),(.48,.58),(.25,.70),(.25,.82)]);lb=lp_([(.568,-.74),(.574,-.74),(.574,.28),(.568,.28)]);cp=lp_([(.30,.78),(.32,.80),(.32,1.10),(.29,1.13),(.0,1.13)])
    d=render([(gl,None,hx('2a0e04 562008 8a3a10 b85a1c dc8236 f4b064 ffdca4 fff4dc'),'gloss','gl'),(lb,None,Q['cream'],'x','lab'),(cp,None,Q['white'],'gloss','cap')],camera(0,10,128,(0,.06,0)),aon=18,aol=.7,edge=.05,line=(20,8,10));nm=np.array(d['names']+['']);ys,xs=np.nonzero(nm[d['pid']]=='lab');I=Image.fromarray(d['im']);D=ImageDraw.Draw(I);D.fontmode='1';cx=(xs.min()+xs.max())//2+1;cy=(ys.min()+ys.max())//2;D.text((cx,cy),'STEROID',font=F(32),fill=(150,20,60),anchor='mm');D.rectangle((cx-46,cy+20,cx+46,cy+23),fill=(150,20,60));D.rectangle((cx-46,cy-26,cx+46,cy-23),fill=(150,20,60));d['im']=np.array(I);o['ster']=pk(d)
    # ward telephone: base and handset
    c=[(rbox(-.62,.62,-.86,.86,-.12,.10,.10,5),None,hx('14181e 262c36 3e4652 5e6876 86909e b0b8c4 d8dee6 f8fafc'),'gloss','base'),(rbox(-.50,.50,.20,.74,.08,.125,.02,4),None,hx('041a18 0a302a 104a3e'),'x','scr'),(cat(*[rbox(-.44+.31*i,-.18+.31*i,-.10-.21*j,.05-.21*j,.08,.16,.03,3) for i in range(3) for j in range(4)]),None,Q['white'],'x','keys'),(cat(rbox(-1.06,-.70,.36,.90,-.10,.26,.10,5),rbox(-1.06,-.70,-.86,-.32,-.10,.26,.10,5),rbox(-1.02,-.80,-.60,.62,.02,.24,.07,5)),None,Q['cob'],'gloss','hand'),(cat(*[cyl((-.88+.05*math.cos(i*.9),-.86-.028*i,.05+.05*math.sin(i*.9)),(-.88+.05*math.cos((i+1)*.9),-.86-.028*(i+1),.05+.05*math.sin((i+1)*.9)),.016,8) for i in range(26)]),None,Q['cob'],'x','cord')]
    d=render(c,camera(10,-6,120,(-.22,-.10,0)),aon=16,aol=.4,edge=.04,line=(12,8,20));nm=np.array(d['names']+['']);q=pk(d);x,y=q['o'];h,w=q['m'].shape;q['scr']=(nm[d['pid']]=='scr')[y:y+h,x:x+w];o['ph']=q
    dump('props',o)
HX=-1.15
def street():
    o={};cam=camera(-16,9,104,(.10,.35,-.2));G_=-.95;Z=-1.0
    P=[(BX(-6,6,G_-.1,G_,-3,-.55),None,Q['slate'],'wall','pave'),(BX(-6,6,G_-.16,G_-.05,-.55,4),None,Q['nav'],'wall','road'),(cat(*[BX(x,x+.34,G_-.05,G_-.045,.95,1.02) for x in np.arange(-4,4,.75)]),None,Q['white'],'x','dash')]
    wl=[(-2.3,-1.0,G_,1.85),(-1.0,-.30,G_,-.18),(-1.0,-.30,.72,1.85),(-.30,.10,G_,1.85),(.10,.62,.82,1.85),(.62,1.0,G_,1.85)];P.append((cat(*[BX(a,b,c,d,Z-.1,Z) for a,b,c,d in wl]),None,Q['sand'],'wall','house'));P.append((cat(BX(-2.4,1.1,1.85,1.97,Z-.2,Z+.14),BX(.02,.70,.86,.93,Z,Z+.32),BX(-1.06,-.24,-.24,-.18,Z,Z+.10)),None,Q['brick'],'x','roof'))
    P.append((cat(BX(-1.0,-.96,-.18,.72,Z-.06,Z),BX(-.34,-.30,-.18,.72,Z-.06,Z),BX(-.67,-.63,-.18,.72,Z-.05,Z-.01),BX(-1,-.3,.68,.72,Z-.06,Z)),None,Q['white'],'x','wf'));P.append((BX(.10,.62,G_,.82,Z-.12,Z-.06),None,Q['cob'],'wood','door'))
    # palm
    px,pz=1.45,-.80;tr=cat(*[cyl((px+.02*math.sin(i),G_+.16*i,pz),(px+.02*math.sin(i+1),G_+.16*(i+1),pz),.075-.002*i,12) for i in range(14)]);lv=[]
    for a in np.linspace(0,6.28,11,endpoint=False):
        def fn(u,v,a=a):s=(v-.5)*.20*math.sin(math.pi*min(1,u*.96+.04))**.6;R_=u*.95;y=G_+2.26+.42*u-.95*u*u;return (px+R_*math.cos(a)-s*math.sin(a),y-abs(v-.5)*.16,pz+R_*math.sin(a)+s*math.cos(a))
        lv.append(grid(fn,14,5))
    P+=[(tr,None,Q['wood'],'wood','trunk'),(cat(*lv),None,Q['leaf'],'x','palm')]
    d=render(P,cam,aon=18,aol=.4,edge=.05,line=(8,6,20));o['bg']=dict(im=d['im'],m=d['m'])
    o['win']=proj(cam,np.array([(-.96,-.18,Z-.08),(-.34,.68,Z-.08)]))[:,:2]
    y=G_-.05;x=.0;z=.05
    A=[(cat(rbox(-1.15,.55,y+.22,y+1.32,z-.42,z+.42,.08,5),rbox(.40,1.18,y+.22,y+.74,z-.40,z+.40,.08,5)),None,Q['white'],'gloss','amb'),(trimesh.convex.convex_hull(np.array([(a,b,c) for c in(z-.38,z+.38) for a,b in((.45,y+.70),(1.02,y+.70),(.72,y+1.20),(.45,y+1.22))])),None,Q['cob'],'gloss','cab'),(cat(BX(-1.13,1.17,y+.52,y+.64,z+.415,z+.428)),None,Q['red'],'x','stripe'),(BX(-1.13,.13,y+.80,y+1.16,z+.42,z+.426),None,Q['white'],'flatc','sign'),
       (cat(*[cyl((a,y+.19,z+.30),(a,y+.19,z+.45),.19,30) for a in(-.70,.78)]),None,hx('08080c 101016 1a1a22 262630 363642 4a4a58'),'x','tyre'),(cat(*[cyl((a,y+.19,z+.45),(a,y+.19,z+.46),.10,20) for a in(-.70,.78)]),None,Q['steel'],'gloss','hub'),(BX(.10,.32,y+1.33,y+1.43,z-.30,z+.30),None,Q['cob'],'gloss','lb'),(BX(-.14,.08,y+1.33,y+1.43,z-.30,z+.30),None,Q['red'],'gloss','lr'),(BX(1.13,1.19,y+.46,y+.58,z+.16,z+.34),None,Q['sun'],'flatc','lamp')]
    d=render(A,cam,aon=18,aol=.4,edge=.05,line=(10,6,20));
    from PIL import ImageFont,Image,ImageDraw
    nm=np.array(d['names']+['']);ys,xs=np.nonzero(nm[d['pid']]=='sign');I=Image.fromarray(d['im']);D=ImageDraw.Draw(I);D.fontmode='1';D.text(((xs.min()+xs.max())//2+1,(ys.min()+ys.max())//2),'AMBULANCE',font=ImageFont.truetype('/home/claude/px/vt.ttf',32),fill=(190,24,40),anchor='mm');d['im']=np.array(I)
    q=pk(d);X,Y=q['o'];h,w=q['m'].shape
    for k in('lb','lr'):q[k]=(nm[d['pid']]==k)[Y:Y+h,X:X+w]
    o['amb']=q;dump('street',o)
if __name__=='__main__':
    for k in(sys.argv[1:] or('runner','maskface','props','street')):globals()[k]()
    def cp(bg,q,dx=0):im=bg.copy();x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']];return im
    g=np.full((520,300,3),(70,90,130),np.uint8);r=load_('run');m=load_('mask');p=load_('props');s=load_('street');o=[cp(g,r[i]) for i in(0,2,4,7)]+[cp(m['bg'],m[1]),cp(g,p['sp0']),cp(g,p['ster']),cp(g,p['ph']),cp(s['bg']['im'],s['amb'])]
    cv2.imwrite(AA+'../ref/b4.png',np.concatenate(o,1)[...,::-1])
