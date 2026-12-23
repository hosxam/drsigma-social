"""a bright ward by day: apricot wall, big tear-off calendar, thermometer screen, the woman (clothed, scarf on) propped up in bed, her doctor"""
from bedr import *
import time;t0=time.time()
V_=dict(apri=hx('3a1812 5c2a1c 80402a a25a3a c0764e d89066 e8a880 f3bf9c fad4b8 fee6d2 fff6ea'),dado=hx('08202a 0e3440 164a56 20626c 2e7a82 449498 62aeac 88c6be b0dcd2 d4eee6 f2fcf8'),
 indigo=hx('0a0a26 14143e 20205a 2e2e78 403f96 5654b0 706ec6 8f8dd8 b1b0e6 d3d2f2 f2f2fe'),lilac=hx('2c2440 443a5e 5e527c 7a6c98 9688b0 b0a4c6 c8bed8 dcd4e6 ece8f2 f8f6fa ffffff'),
 mari=hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2'),blank=hx('06242c 0a3a44 10525c 1a6c74 28888c 3ea2a0 60bab2 8ad0c4 b4e2d8 d8f2ea f6fefa'),
 floor=hx('2c2832 464050 605a6a 7c7584 978f9c b0a9b2 c6c0c6 d8d4d8 e8e4e6 f4f2f2 ffffff'),navy=hx('06101e 0c1c32 142c4a 1e3e64 2c5280 40689a 5a82b2 7c9ec6 a2bcd8 c8d8e8 eef4fa'))
XW_=.92;BP=-.17;BA=48
CZ0,CZ1,CY0,CY1=-.66,.06,.80,1.62           # calendar
UZ0,UZ1,UY0,UY1=-.24,.22,.47,.68         # thermometer screen
W0,W1,Wy0,Wy1=.50,1.22,.86,1.66
def ward():
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
    P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,V_['floor'],'floor','floor')]
    P.append((cat(wx(0,.06,.40,3.,-2.6,W0),wx(0,.06,.40,3.,W1,2.6),wx(0,.06,.40,Wy0,W0,W1),wx(0,.06,Wy1,3.,W0,W1)),None,V_['apri'],'wall','wall'))
    P.append((wx(0,.06,FL_,.40,-2.6,2.6),None,V_['dado'],'wall','dado'))
    P.append((cat(wx(-.03,.0,.38,.44,-2.6,2.6),wx(-.018,0,FL_,FL_+.10,-2.6,2.6),wx(-.03,.06,Wy0-.05,Wy0,W0-.05,W1+.05),wx(-.06,.0,Wy0-.08,Wy0-.05,W0-.09,W1+.09),wx(-.03,.06,Wy1,Wy1+.05,W0-.05,W1+.05),wx(-.03,.06,Wy0,Wy1,W0-.05,W0),wx(-.03,.06,Wy0,Wy1,W1,W1+.05),wx(0,.03,Wy0,Wy1,(W0+W1)/2-.014,(W0+W1)/2+.014)),None,PL_['linen'],'x','trim'))
    P.append((wx(.07,.08,Wy0-.03,Wy1+.03,W0-.03,W1+.03),None,PL_['linen'],'x','tsky'))
    P.append((cat(rbox(X-.035,X,CY0-.03,CY1+.05,CZ0-.03,CZ1+.03,.012,2)),None,PL_['coral'],'x','calb'));P.append((wx(-.042,-.036,CY0,CY1,CZ0,CZ1),None,PL_['linen'],'x','cal'))
    P.append((rbox(X-.075,X,UY0-.04,UY1+.05,UZ0-.04,UZ1+.04,.03,3),None,PL_['linen'],'gloss','unit'));P.append((wx(-.084,-.076,UY0,UY1,UZ0,UZ1),None,P2['dark'],'x','lcd'))
    # cabinet, jug, flowers under the window
    cx,cz=X-.24,.98;P.append((cat(rbox(cx-.2,cx+.2,FL_+.06,.02,cz-.22,cz+.22,.015,2),rbox(cx-.22,cx+.22,.02,.055,cz-.24,cz+.24,.012,2)),None,PL_['linen'],'x','cab'));P.append((cat(BX(cx-.215,cx-.2,-.27,-.255,cz-.19,cz+.19),BX(cx-.215,cx-.2,-.10,-.08,cz-.05,cz+.05),BX(cx-.215,cx-.2,-.40,-.38,cz-.05,cz+.05)),None,V_['navy'],'x','cabl'))
    P.append((lathe([(.001,0),(.05,0),(.062,.05),(.05,.13),(.034,.17),(.042,.19),(.036,.19),(.001,.15)],28,None,(cx-.02,.055,cz-.08)),None,V_['navy'],'gloss','vase'));r=np.random.default_rng(3);st,fl,fc=[],[],[]
    for i in range(9):
        a=r.uniform(0,6.28);q=np.array([cx-.02+.10*math.cos(a)*r.uniform(.3,1),.30+r.uniform(0,.14),cz-.08+.15*math.sin(a)*r.uniform(.3,1)]);st.append(cyl((cx-.02,.2,cz-.08),q,.004,6));fc.append(ball(q+[-.02,0,0],.013))
        for j in range(6):b=j*1.047;fl.append(ball(q+[0,.026*math.cos(b),.026*math.sin(b)],(.010,.017,.017)))
    P+=[(cat(*st),None,P2['leaf'],'x','stem'),(cat(*fl),None,PL_['coral'],'x','flow'),(cat(*fc),None,V_['mari'],'x','fcen')]
    P.append((lathe([(.028,0),(.036,.10),(.032,.10),(.026,.01),(.001,.01)],20,None,(cx-.08,.055,cz+.10)),None,V_['blank'],'gloss','cup'))
    return P
def back(q):
    """head end of the mattress turned up by BA degrees about the pivot"""
    a=np.radians(BA);v=np.asarray(q,float).copy();y,z=v[:,1]-MT,v[:,2]-BP;w=ss_(-z,-.04,.10);aa=a*w;v[:,1]=MT+y*np.cos(aa)-z*np.sin(aa);v[:,2]=BP+y*np.sin(aa)+z*np.cos(aa);return v
def hbed():
    W=W_-.06;m=rbox(-W,W,MT-.13,MT,-1.02,1.04,.04,5);m=trimesh.Trimesh(back(m.vertices),m.faces,process=False);P=[(m,None,PL_['linen'],'x','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.21,MT-.15,-.98,1.06,.012,2),rbox(-W-.03,W+.03,MT-.24,MT+.20,1.07,1.12,.03,3),rbox(-W-.03,W+.03,MT-.24,MT+.62,-1.08,-1.03,.03,3)),None,V_['dado'],'gloss','frame'))
    P.append((cat(*[cyl((sx*.30,MT-.2,sz*.86),(sx*.30,FL_+.09,sz*.86),.022) for sx in(-1,1) for sz in(-1,1)],cyl((-.30,FL_+.2,-.86),(-.30,FL_+.2,.86),.014),cyl((.30,FL_+.2,-.86),(.30,FL_+.2,.86),.014)),None,PL_['linen'],'gloss','leg'));P.append((cat(*[ball((sx*.30,FL_+.055,sz*.86),(.026,.055,.055)) for sx in(-1,1) for sz in(-1,1)]),None,P2['dark'],'gloss','wheel'))
    def pill(u,v):x=lp(-.33,.33,u);z=lp(-1.0,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.085*max(0,e)**.6-.050*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,PL_['peri'],'x','pill'))
    P.append((cat(cyl((.55,FL_,-1.0),(.55,1.62,-1.0),.012),cyl((.55,1.62,-1.10),(.55,1.62,-.90),.010)),None,PL_['linen'],'gloss','pole'));P.append((rbox(.535,.565,1.28,1.56,-.98,-.82,.014,3),None,PL_['peri'],'gloss','ivb'));return P
def her(P,legs=False,ph=None,amp=0.):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,V_['indigo'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,V_['mari'],'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>(.50 if legs else -9)],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,V_['mari'],'cloth','top'))
    if legs:
        r=robe(P,ph,amp);R.append((r[0],r[1],V_['mari'],'cloth','robe'))
        for s in(-1,1):
            k=math.sin((ph or 0)*2*math.pi)*s;lift=max(0,math.cos((ph or 0)*2*math.pi)*s);R.append((rbox(s*.085-.04,s*.085+.04,-.90+.05*lift*amp,-.845+.05*lift*amp,-.09+.17*k*amp,.13+.17*k*amp,.025,3),None,PL_['linen'],'x','slip'))
        for i in(-1,-2):R[i]=(trimesh.Trimesh(np.asarray(R[i][0].vertices)*.97+np.array(P['root']),R[i][0].faces,process=False),)+R[i][1:]
    return R
PRP=dict(root=(0,.035,-.10),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(40,0,0),neck=(12,-40,4),shL=(-4,0,-13),shR=(-4,0,13),elL=(-26,0,0),elR=(-26,0,0))
def bel(P,x=.0,y=.13,o=0.):
    """a point on the front of her belly in the room"""
    P=dict(dict(sc=.97,sx=.88),**P);return poser(P)(np.array([[x,y,.155+o]],float),'b_tee')[0]
def handon(P,side,x=.03,o=.0,dn=.2):Q_=dict(dict(sc=.97,sx=.88),**P);s=1 if side=='L' else -1;return hold(Q_,bel(P,x,.13,o),side,dn=dn,down=(-s*1.,-.1,.35))
def doc(P):
    P=dict(dict(sc=.98,sx=.88),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,PL_['linen'],'cloth','dhij'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13))[:4]+('dhand',),armcut('m_slv',P,V_['navy'],'cloth',lambda c:c[:,1]>-9)[:4]+('dslv',),pose('b_tee',P,V_['navy'],'cloth','dtop'),pose('h_trou',P,V_['navy'],'cloth'),pose('h_boot',P,PL_['linen'],'x')]
def dpose(b):
    DP=dict(root=(.50,FL_+.90,-.02),rroot=(0,-90,0),waist=(38+3*b,0,0),neck=(-6,16,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);t=bel(PRP,.02,.10,.055-.040*b);DP=hold(DP,t,'R',down=(-1,-.25,-.35),dn=.08);return hold(DP,np.array([.24,MT+.16,.26]),'L',down=(-1,-.3,.2),dn=.08)
def dip(q,b):
    """the hand presses the soft belly in"""
    c=bel(PRP,.02,.10,0);v=np.asarray(q.vertices).copy();w=np.exp(-((v[:,0]-c[0])**2+(v[:,2]-c[2])**2)/(2*.085**2));v[:,1]-=.045*b*w;return trimesh.Trimesh(v,q.faces,process=False)
CMID=camera(76,9,214,(.4,.64,-.30));CWID=camera(76,11,136,(.4,.42,.08));CDOC=camera(66,14,230,(.3,.42,-.20))
PLW=[((-2.2,2.6,.6),2.6,.35),((.2,1.7,1.9),1.7,.10),((-.4,1.5,-1.5),1.4,.2)]     # soft room light, sun from the window side, evening glow
def lay3(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.25,(.62,.62,.70),(.36,.37,.44)),('s',d['PL'][1]*1.5,(1.05,.82,.52),(0,0,0)),('r',d['PL'][2]*1.4,(1.1,.34,.34),(.05,.0,.02))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,3,10])/1.;o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];q=lambda y0,y1,z0,z1,x:proj(cam,np.array([(x,y1,z0),(x,y1,z1),(x,y0,z1),(x,y0,z0)]))[:,:2];o['cal']=q(CY0,CY1,CZ0,CZ1,XW_-.042);o['lcd']=q(UY0,UY1,UZ0,UZ1,XW_-.084);o['win']=q(Wy0,Wy1,W0,W1,XW_+.07);o['mcal']=p=='cal';o['mlcd']=p=='lcd'
    o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','robe','slip']);o['z']=d['z'].astype(np.float32);return o
def shot(ps,cam,e=1.,mouth=0.,brow=0.,aon=12,gaze=0.,gy=0.,doc_=False,pt=None):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLW)
    if doc_:
        paint(d,o=1.,mouth=0.,brow=.1,who='dskin',bd=False);m,c=d['ovm'].copy(),d['ovc'].copy();paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);k=d['ovm'];m|=k;c[k]=d['ovc'][k];d['ovm'],d['ovc']=m,c
    elif 'fskin' in d['names']:paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy)
    o=lay3(d,cam);o['pt']=None if pt is None else proj(cam,np.array([pt]))[0,:2];return o
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def flatv(o,w=(1,.8,0)):return np.clip(o['f']*float(w[0])+o['s']*float(w[1])+o['r']*float(w[2]),0,255).astype(np.uint8)
def showo(L,f,w=(1,.8,0)):cv2.imwrite(HERE+f,cv2.resize(np.concatenate([flatv(o,w) for o in L],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
if __name__=='__main__':
    A=sys.argv[1:];base=ward()+hbed()
    WR=dict(PRP,waist=(52,0,0),neck=(24,-36,8))
    W1_=lambda:handon(handon(WR,'L',.05),'R',-.05)
    if 'doc' in A:
        o=[]
        for b in(([0,.5,1.]) if 'q' not in A else [1.]):D_=dpose(b);h_=[(dip(m[0],b),)+m[1:] if m[4] in('top',) else m for m in her(PRP)];o.append(shot(base+h_+[(dip(m[0],b),)+m[1:] for m in quilt1(PRP,-.10)]+doc(D_),CDOC,aon=11,brow=.5));print(b,time.time()-t0,flush=True)
        dump('doc',o);showo([o[0],o[-1]],'t/doc.png')
    if 'mid' in A:
        o=dict(calm=[],worry=[])
        for b in(0,.5,1.):P=dict(PRP,waist=(40+1.2*b,0,0),neck=(12-1.5*b,-40,4));o['calm'].append(shot(base+her(P)+quilt1(P,-.16,0,b),CMID,brow=.5))
        w=W1_();ab={k:w[k] for k in('shL','elL','twL','shR','elR','twR')}
        for a,m in((0,.35),(4,.7),(8,1.)):P=dict(w,waist=(52+a,0,0),neck=(24+a,-36+a,8));P=handon(handon(P,'L',.05),'R',-.05) if a else P;o['worry'].append(shot(base+her(P)+quilt1(P,-.13),CMID,e=.75 if a<8 else .45,mouth=m,brow=-.9,pt=bel(P)))
        dump('mid',o);showo([o['calm'][0],o['worry'][0],o['worry'][2]],'t/mid.png')
    if 'wide' in A:
        o=dict(empty=shot(base+quilt1(dict(root=(0,-6,0),rroot=(-90,0,0)),.10),CWID),walk=[],calm=[shot(base+her(P)+quilt1(P,-.16,0,b),CWID) for b,P in((0,PRP),(1.,PRP))])
        for i in range(8):
            q=i/8;s_=math.sin(2*math.pi*q);P=dict(root=(-.80,FL_+.862+.008*abs(math.cos(2*math.pi*q)),.0),shL=(20*s_,0,-9),shR=(-20*s_,0,9),elL=(-24,0,0),elR=(-24,0,0),neck=(2,-34,0));d=shot([(BX(-6,-5.9,-9,-8.9,0,.1),None,PL_['linen'],'x','n')]+her(P,True,q,1.),CWID,brow=.7);o['walk'].append({k:d[k] for k in('f','s','r','her')})
        dump('wide',o);w=o['empty'];k=o['walk'][1]['her'];z=dict(w,**{n:np.where(k[...,None],o['walk'][1][n],w[n]) for n in 'fsr'});k=o['walk'][3]['her'];y=dict(w,**{n:np.where(k[...,None],o['walk'][3][n],w[n]) for n in 'fsr'});showo([z,y],'t/wide.png')
