"""a night ward seen from the head of the bed: one big window at her feet, and a storm outside it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/afterstorm')
from ward import *
VS=dict(mask=hx('123c40 1c5a5a 2c7a76 449a92 66b8ae 8cd0c6 aee2da ccf0ea e4faf6 f6fffe ffffff'),slate=hx('0c1420 121e30 1a2a42 243a56 304c6c 406084 56789c 7494b4 98b2cc c0d2e2 e8f0f6'),gown=hx('0c1a30 16294a 223c66 325484 466ea2 6089bc 80a4d0 a4c0e0 c6d8ee e4eef8 ffffff'),
 scarf=hx('2c0a12 4c121a 721e24 9a302c c04838 dc6648 f0885e faaa7c fecca2 ffe6c8 fff8ec'),blank=hx('2e1c06 4c300a 6e4a10 94681a ba8828 d8a63c ecc258 f8d980 fdeaae fff6d8 ffffff'),
 steel=hx('10161e 1e2834 303e4e 465668 5e7084 788ca0 96a8b8 b4c2ce d0dae2 e8eef2 ffffff'),scrub=hx('06221e 0a3630 104e46 186a5e 26887a 40a496 62bcae 8ad2c6 b2e4da d6f4ee f4fefc'),
 floor=hx('10141c 182028 222e3a 30404e 425664 586e7c 728896 90a4b0 b0c0ca d2dce2 f0f4f6'),frame=hx('28303c 3c4856 546272 6e7e90 8a9aac a8b6c4 c2ced8 dae2e8 eef2f4 fafcfc ffffff'))
ZW=1.86;WX,WY0_,WY1_=.98,.12,1.80
def stormward():
    f=lambda a,b,y0,y1,z0=0,z1=.06:BX(a,b,y0,y1,ZW+z0,ZW+z1)
    P=[(BX(-2.4,2.4,FL_-.05,FL_,-2.2,ZW+.1),None,VS['floor'],'floor','floor')]
    P.append((cat(f(-2.4,-WX,FL_,2.6),f(WX,2.4,FL_,2.6),f(-WX,WX,FL_,WY0_),f(-WX,WX,WY1_,2.6)),None,VS['slate'],'wall','wall'))
    P.append((cat(f(-WX-.06,-WX,WY0_-.06,WY1_+.06,-.03,.05),f(WX,WX+.06,WY0_-.06,WY1_+.06,-.03,.05),f(-WX-.06,WX+.06,WY1_,WY1_+.06,-.03,.05),f(-WX-.12,WX+.12,WY0_-.07,WY0_,-.12,.05),f(-.022,.022,WY0_,WY1_,-.01,.04),f(-WX,WX,1.10,1.14,-.01,.04),f(-2.4,2.4,FL_,FL_+.11,-.02,0)),None,VS['frame'],'x','win'))
    P.append((f(-WX-.02,WX+.02,WY0_-.02,WY1_+.02,.07,.08),None,VS['slate'],'x','tsky'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u)+.012*np.sin(v*7+u*20),lp(-.62,2.0,v),ZW-.09-.032*np.sin(u*30)-.012*np.sin(u*13+v*3)),120,20)
    P.append((cat(cur(-1.62,-1.02),cur(1.02,1.62)),None,PL_['sea'],'cloth','cur'))
    return P
def sbed():
    W=W_-.04;P=[(rbox(-W,W,MT-.15,MT,-1.04,1.04,.045,4),None,PL_['linen'],'x','matt')]
    hb=[cyl((-W-.02,MT+.40,-1.13),(W+.02,MT+.40,-1.13),.020),cyl((-W-.02,MT-.10,-1.13),(W+.02,MT-.10,-1.13),.018)]+[cyl((s*(W+.02),FL_+.12,-1.13),(s*(W+.02),MT+.40,-1.13),.022) for s in(-1,1)]
    P.append((cat(*hb),None,VS['steel'],'gloss','rail0'))
    P.append((rbox(-W-.03,W+.03,MT-.24,MT+.22,1.08,1.13,.03,3),None,VS['steel'],'gloss','foot'));P.append((cat(rbox(-W-.02,W+.02,MT-.22,MT-.15,-1.06,1.08,.012,2)),None,VS['steel'],'gloss','frame'))
    for s in(-1,1):P.append((cat(cyl((s*(W+.05),MT+.17,-.45),(s*(W+.05),MT+.17,.55),.016),cyl((s*(W+.05),MT+.04,-.45),(s*(W+.05),MT+.04,.55),.012),*[cyl((s*(W+.05),MT-.18,z),(s*(W+.05),MT+.17,z),.011) for z in np.linspace(-.45,.55,6)]),None,VS['steel'],'gloss','rl'+str(s)))
    P.append((cat(*[ball((sx*.36,FL_+.055,sz*.92),(.03,.055,.055)) for sx in(-1,1) for sz in(-1,1)],*[cyl((sx*.36,MT-.2,sz*.92),(sx*.36,FL_+.09,sz*.92),.022) for sx in(-1,1) for sz in(-1,1)]),None,P2['dark'],'gloss','wheel'))
    def pill(u,v):x=lp(-.36,.36,u);z=lp(-1.04,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.006+.13*max(0,e)**.6-.040*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    P.append((grid(pill,70,50),None,PL_['linen'],'x','pill'));return P
def bump(v,k=1.):
    """37 weeks, under the gown"""
    v=v.copy();g=np.exp(-(np.abs(v[:,0])/.125)**2.6-(np.abs(v[:,1]-.155)/.135)**2.4)*ss_(v[:,2],-.03,.06);v[:,2]+=.225*k*g;v[:,1]-=.015*k*g;return v
def drape_(ms,z0,z1=1.07,wid=.62,seed=0.,k=0.,sag=.10,puff=0.):
    """a blanket laid over whatever lies on the bed: height map of the bodies, stretched tight between the high points"""
    nz_,nx=236,150;HM=np.zeros((nz_,nx))
    for m in ms:
        q=trimesh.Trimesh(m.vertices,m.faces,process=False);v=np.asarray(q.vertices);v=np.concatenate([v,np.asarray(q.triangles_center)]);xi=((v[:,0]+.75)*100).round().astype(int);zi=((v[:,2]+1.18)*100).round().astype(int);g=(xi>=0)&(xi<nx)&(zi>=0)&(zi<nz_)&(np.abs(v[:,0])<.47);np.maximum.at(HM,(zi[g],xi[g]),v[g,1]-MT)
    for _ in range(3):HM=np.maximum(HM,cv2.GaussianBlur(cv2.dilate(HM.astype(np.float32),np.ones((5,5))),(0,0),4.0)*.97)
    HM=cv2.GaussianBlur(HM.astype(np.float32),(0,0),2.2)
    def f(u,v):
        x=lp(-wid,wid,u);z=lp(z0,z1,v);h=float(cv2.getRectSubPix(HM.astype(np.float32),(1,1),(float((x+.75)*100),float((z+1.18)*100)))[0,0]);out=max(0,abs(x)-.47)
        fo=.009*np.sin(x*26+z*7+seed+k*1.4)+.006*np.sin(z*31-x*9+seed*2+k*2.)+.005*np.sin(x*60+z*22);y=MT+.016+h+fo*(.4+min(1,h*5)*.7)+puff
        if out>0:y=MT+.016-out*2.6+.02*np.sin(z*26+k);x=np.sign(x)*(.47+.05*min(1,out*9)+.018*np.sin(z*24+1))
        return (x,y,z)
    g=grid(f,130,130);hem=grid(lambda u,v:(lambda q:(q[0],q[1]+.012,q[2]))(f(u,-.004+.075*v)),130,8);return [(g,None,VS['blank'],'cloth','blank'),(hem,None,PL_['linen'],'cloth','hem')]
def legs_(P):
    P=dict(dict(sc=.97,sx=.88),**P);f=poser(P);return [trimesh.Trimesh(f(np.asarray(RAW[n].vertices,float),n),RAW[n].faces,process=False) for n in('h_trou','h_boot')]
def patient(P,hij='scarf',big=1.,mask=False):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,VS[hij],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,VS['gown'],'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);v=bump(v,big);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,VS['gown'],'cloth','top'));R.append(bibm(P,VS[hij],'phij'))
    if mask:
        f=poser(P);b=ball((-.006,.716,.098),(.036,.047,.050));t=[(-.006,.705,.15),(-.006,.66,.19),(-.03,.60,.20),(-.10,.55,.17),(-.20,.50,.10)];q=lambda m:trimesh.Trimesh(f(np.asarray(m.vertices),'f_skin'),m.faces,process=False)
        R.append((q(b),None,VS['mask'],'gloss','mask'));R.append((q(cat(cyl((-.006,.700,.135),(-.006,.690,.165),.014),cyl((.035,.72,.09),(.075,.735,.0),.003),cyl((-.047,.72,.09),(-.087,.735,.0),.003))),None,VS['scrub'],'gloss','port'));R.append((q(cat(*[cyl(t[i],t[i+1],.007,10) for i in range(len(t)-1)])),None,VS['scrub'],'gloss','tube'))
    return R
def staff(P,pal='scrub',hij='linen',tag='d'):
    P=dict(dict(sc=.97,sx=.88),**P);hp=PL_['linen'] if hij=='linen' else VS[hij]
    R=[pose('f_skin',P,SKM,'skin',tag+'skin'),pose('f_hijab',P,hp,'cloth',tag+'hij'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13))[:4]+(tag+'hand',),armcut('m_slv',P,VS[pal],'cloth',lambda c:c[:,1]>-9)[:4]+(tag+'slv',),pose('b_tee',P,VS[pal],'cloth',tag+'top'),pose('h_trou',P,VS[pal],'cloth',tag+'tr'),pose('h_boot',P,PL_['linen'],'x',tag+'sh')];return R+[bibm(P,hp,tag+'hij2')]
LIE=dict(root=(0,.050,-.13),rroot=(-88,0,0),waist=(6,0,0),neck=(20,0,0),shL=(4,0,-7),shR=(4,0,7),elL=(-10,0,0),elR=(-10,0,0),anL=(42,0,0),anR=(42,0,0))
PLB=[((-.6,2.2,-1.6),2.6,.35),((.15,1.15,ZW+.02),2.0,.12),((1.3,.75,.2),1.25,.15)]      # soft fill behind us, the window, a bedside lamp
def lay4(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('n',d['PL'][0]*1.2,(.34,.46,.72),(.20,.26,.42)),('w',d['PL'][1]*1.9,(1.0,1.08,1.35),(.05,.06,.10)),('l',d['PL'][2]*1.7,(1.25,.80,.40),(.02,.01,.0))):
        a=pal_(d,.20+.64*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([4,5,12]);o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];o['bed']=~np.isin(p,['floor','wall','win','tsky','cur',''])&~np.char.startswith(p.astype(str),'d');o['z']=d['z'].astype(np.float32);return o
def snap_(ps,cam,faces=(),aon=10):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLB);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    return lay4(d,cam)
def shown(L,f):
    o=[]
    for a in L:
        for w in((1,.0,.5),(.7,1.,.2)):v=np.clip(a['n']*w[0]+a['w']*w[1]+a['l']*w[2],0,255).astype(np.uint8);v[a['sky']]=(60,60,110);o.append(v)
    cv2.imwrite(HERE+f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
CHD=camera(196,29,160,(-.17,.40,.42))
def nur(k):return dict(root=(-.30,FL_+.90+.012*(1-k),1.38),rroot=(0,190,0),waist=(4+7*k,0,0),neck=(6+10*k,0,0),shL=(-28+24*k,0,-12*(1-k)-9*k),shR=(-28+24*k,0,12*(1-k)+9*k),elL=(-104+88*k,0,-38+38*k),elR=(-104+88*k,0,38-38*k),twL=80.,twR=-80.)
def bed_with(P,big=1.,z0=-.46,k=0.,mask=False,**kw):
    R=patient(P,big=big,mask=mask);return R+drape_([q[0] for q in R if q[4] in('top','h_skinc','m_slv')]+legs_(P),z0,k=k,**kw)
def cot(c=(-.98,.55),k=0.):
    """clear cot on a stand, the baby wrapped and asleep"""
    x,z=c;y=-.10;w,l=.21,.36;b=cat(rbox(x-w,x+w,y,y+.02,z-l,z+l,.01,2),*[rbox(x+s*w-.012,x+s*w+.012,y,y+.22,z-l,z+l,.01,2) for s in(-1,1)],*[rbox(x-w,x+w,y,y+.22,z+s*l-.012,z+s*l+.012,.01,2) for s in(-1,1)])
    st=cat(*[cyl((x+a*.16,FL_,z+b_*.28),(x+a*.16,y,z+b_*.28),.016) for a in(-1,1) for b_ in(-1,1)],rbox(x-.18,x+.18,FL_+.2,FL_+.23,z-.3,z+.3,.01,2));m=rbox(x-.18,x+.18,y+.02,y+.07,z-.33,z+.33,.02,3)
    bb=cat(ball((x,y+.15,z+.03),(.095,.085,.20)));hd=ball((x,y+.155,z-.20),(.062,.064,.068));cap=ball((x,y+.158,z-.222),(.068,.070,.064))
    return [(b,None,VS['mask'],'gloss','cot'),(st,None,VS['steel'],'gloss','cots'),(m,None,PL_['linen'],'x','cotm'),(bb,None,VS['mask'],'cloth','wrap'),(hd,None,SKM,'x','bhead'),(cap,None,VS['blank'],'cloth','bcap')]
SIDE=dict(root=(-.02,.075,-.13),rroot=(-90,0,-72),waist=(16,0,0),neck=(4,0,-10),hipL=(-38,0,0),hipR=(-52,0,0),knL=(60,0,0),knR=(70,0,0),shL=(-62,0,-10),shR=(-26,0,14),elL=(-70,0,0),elR=(-54,0,0))
_mem={}
def side_p():
    if 's' not in _mem:_mem['s']=hold(dict(dict(sc=.97,sx=.88),**SIDE),np.array([.24,MT+.17,-.34]),'R',down=(.55,-.35,.75),dn=.12)
    return _mem['s']
CSD=camera(-78,17,232,(.0,.24,-.42))
def sidewall():
    X=-1.55;f=lambda x0,x1,y0,y1,z0,z1:BX(X+x0,X+x1,y0,y1,z0,z1);P=[(BX(-2.4,2.4,FL_-.05,FL_,-2.6,ZW+.1),None,VS['floor'],'floor','floor'),(f(-.06,0,.10,2.6,-2.6,2.),None,VS['slate'],'wall','wall'),(f(-.06,0,FL_,.10,-2.6,2.),None,PL_['sea'],'wall','wall2'),(f(-.02,.03,.08,.13,-2.6,2.),None,VS['frame'],'x','win')]
    P.append((rbox(X,X+.06,.66,.84,-1.45,.35,.02,3),None,VS['frame'],'gloss','trunk'));P.append((cat(*[cyl((X+.05,.75,z),(X+.085,.75,z),.045,20) for z in(-1.2,-.95,-.70)]),None,VS['mask'],'gloss','o2'));P.append((cat(*[cyl((X+.05,.75,z),(X+.085,.75,z),.045,20) for z in(-.35,-.10)]),None,VS['blank'],'gloss','o2b'));return P
def nur2(k):
    N=dict(root=(-.60,FL_+.90,-.68),rroot=(0,86,0),waist=(38+2*k,0,0),neck=(4,0,0),shL=(-50,0,-4),shR=(-50,0,4),elL=(-34,0,0),elR=(-34,0,0),sc=.97,sx=.88);f=poser(side_p());h=f(np.array([(-.075,.79,-.02)]),'f_skin')[0]+[-.03,.05,-.02];s_=f(np.array([(-.19,.50,-.02)]),'b_tee')[0]+[-.02,.045,.03]
    N=hold(N,h,'L',down=(1,-.35,-.1),dn=.10);return hold(N,s_,'R',down=(1,-.35,-.1),dn=.10)
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A
    if 'head' in A:
        o=[];base=stormward()+sbed()
        for k,n in(((0,0.),(0,1.)) if q else ((0,0.),(0,.5),(0,1.),(1.,0.),(-1.,0.))):o.append(snap_(base+bed_with(dict(LIE,neck=(20,4*k,4*k),shL=(4+4*k,0,-7),shR=(4-4*k,0,7)),k=k)+staff(nur(n)),CHD,aon=5 if q else 11,faces=(('dskin',dict(o=(.95 if n<.4 else .08),mouth=.0 if n<.4 or n==1. else .45,brow=.5-.4*n)),)));print(time.time()-t0,flush=True)
        if not q:dump('head',o)
        shown(o[:3],'t/head.png')
    if 'after' in A:
        o=[snap_(stormward()+sbed()+bed_with(dict(LIE,neck=(20,-26,0)),big=.12)+cot(),CHD,aon=5 if q else 11)]
        if not q:dump('after',o)
        shown(o[:1],'t/after.png')
    if 'side' in A:
        o=[]
        for k in((0,) if q else (0,.5,1.)):o.append(snap_(sidewall()+sbed()+bed_with(dict(side_p(),neck=(4-2*k,0,-10)),z0=-.30,puff=.004*k,mask='nomask' not in A)+staff(nur2(k)),CSD,aon=5 if q else 11,faces=(('fskin',dict(o=.0)),('dskin',dict(o=.8,brow=.3)))));print(time.time()-t0,flush=True)
        if not q:dump('side',o)
        shown(o[:1],'t/side.png')
