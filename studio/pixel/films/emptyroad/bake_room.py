"""the nursery at sunrise: she straightens up beside the cot and cannot get her breath"""
import sys,time;sys.dont_write_bytecode=True;t0=time.time();sys.path[:0]=['/home/claude/px/vid/fullbox','/home/claude/px']
from bedr import *
OUT='/home/claude/px/vid/emptyroad/a/'
PE=dict(wall=hx('24101c 401c2a 60303a 82464a a4625c c2806e d89e84 e8ba9c f4d4b8 fcead4 fffaf0'),em=hx('041a18 082c28 0c423a 125a4e 1c7464 2e907c 4cac94 76c6ae a6dec8 d2f0e2 f6fffa'),
 dress=hx('3a2a40 584260 785e80 987e9c b49cb4 ccb8c8 e0d0da eee4ea f8f2f4 ffffff ffffff'),wood=hx('2e1408 4c2410 6e381a 905028 b06c3a cc8a52 e2a870 f0c494 f8debc fff2de ffffff'),
 cream=hx('4a3638 6e5450 927470 b2948a ccb2a4 e0ccbc eee0d0 f8f0e4 fffaf2 ffffff ffffff'),sky=hx('4a80b0 ffffff'),mint=hx('123a40 1c545a 2c7276 429092 62aeaa 8ac8be b2dED2 d4eee4 eefaf4 ffffff ffffff'),
 yel=hx('4a2a08 744610 a0661a c88828 e6aa3c f8c85e fede8c fff0bc fffae2 ffffff ffffff'))
Z0,Z1,CX0,CX1,RT=-.02,.50,-.72,.42,-.05          # cot
WZ=-1.0
ramp=lambda v,p,d=.9:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+BBt(*v.shape)*d),0,len(p)-1).astype(int)]
def room():
    X0,X1,Y0_,Y1_=.02,.95,.10,1.02
    P=[(cat(*[BX(-1.9,1.9,FL-.05,FL,z,z+.17) for z in np.arange(WZ,1.9,.18)]),None,PE['wood'],'wood2','floor'),(BX(-1.9,1.9,FL-.08,FL-.02,WZ,1.9),None,P2['dark'],'x','gap')]
    P.append((cat(BX(-1.9,X0,FL,1.9,WZ-.06,WZ),BX(X1,1.9,FL,1.9,WZ-.06,WZ),BX(X0,X1,FL,Y0_,WZ-.06,WZ),BX(X0,X1,Y1_,1.9,WZ-.06,WZ)),None,PE['wall'],'wall','wall'))
    P.append((cat(BX(X0-.05,X0,Y0_-.05,Y1_+.05,WZ-.05,WZ+.03),BX(X1,X1+.05,Y0_-.05,Y1_+.05,WZ-.05,WZ+.03),BX(X0-.05,X1+.05,Y1_,Y1_+.05,WZ-.05,WZ+.03),BX(X0-.09,X1+.09,Y0_-.06,Y0_,WZ-.05,WZ+.09),BX(.475,.495,Y0_,Y1_,WZ-.05,WZ-.01),BX(X0,X1,.60,.62,WZ-.05,WZ-.01),BX(-1.9,1.9,FL,FL+.12,WZ,WZ+.02),BX(-1.9,1.9,-.22,-.17,WZ,WZ+.025)),None,PE['cream'],'x','win'))
    P.append((BX(X0-.02,X1+.02,Y0_-.02,Y1_+.02,WZ-.08,WZ-.07),None,PE['cream'],'x','tsky'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u)+.012*np.sin(v*7+u*20),lp(-.80,1.16,v),WZ+.075+.028*np.sin(u*34)+.012*np.sin(u*14+v*3)),110,20);P.append((cat(cur(-.30,.02),cur(.94,1.30)),None,PE['mint'],'cloth','cur'));P.append((cyl((-.36,1.18,WZ+.08),(1.4,1.18,WZ+.08),.016),None,P2['brass'],'gloss','rail'))
    # framed star picture
    P.append((BX(-.90,-.58,.42,.80,WZ,WZ+.025),None,PE['wood'],'gloss','frm'));P.append((BX(-.87,-.61,.45,.77,WZ+.025,WZ+.03),None,PE['mint'],'x','pic'))
    st=[];
    for cx,cy,r in((-.79,.66,.035),(-.69,.57,.045)):st.append(ball((cx,cy,WZ+.03),(r,r,.006)))
    P.append((cat(*st),None,PE['yel'],'x','star'))
    P.append((grid(lambda u,v:(-.1+1.1*math.cos(6.2832*u)*v,FL+.012,.35+.75*math.sin(6.2832*u)*v),90,24),None,PE['em'],'rug','rug'))
    return P
def cot():
    r=lambda *a:BX(*a);P=[]
    pst=[cyl((x,FL,z),(x,RT+.07,z),.024) for x in(CX0,CX1) for z in(Z0,Z1)]+[ball((x,RT+.09,z),.036) for x in(CX0,CX1) for z in(Z0,Z1)]
    rl=[rbox(CX0,CX1,RT-.03,RT+.015,z-.018,z+.018,.012,2) for z in(Z0,Z1)]+[rbox(x-.018,x+.018,RT-.03,RT+.015,Z0,Z1,.012,2) for x in(CX0,CX1)]+[r(CX0,CX1,-.62,-.56,z-.016,z+.016) for z in(Z0,Z1)]+[r(x-.016,x+.016,-.62,-.56,Z0,Z1) for x in(CX0,CX1)]
    sl=[cyl((x,-.58,z),(x,RT-.02,z),.0105,10) for z in(Z0,Z1) for x in np.linspace(CX0+.075,CX1-.075,13)]+[cyl((x,-.58,z),(x,RT-.02,z),.0105,10) for x in(CX0,CX1) for z in np.linspace(Z0+.08,Z1-.08,5)]
    P.append((cat(*pst,*rl,*sl),None,PE['cream'],'gloss','cot'));P.append((rbox(CX0+.02,CX1-.02,-.54,-.42,Z0+.02,Z1-.02,.03,3),None,PE['mint'],'cloth','matt'))
    P.append((rbox(CX0+.06,CX0+.30,-.43,-.37,Z0+.10,Z1-.10,.025,3),None,PE['cream'],'cloth','pil'))
    P.append((cat(ball((-.18,-.325,.24),(.215,.090,.115)),ball((.02,-.35,.24),(.10,.06,.085))),None,PE['cream'],'cloth','blk'));P.append((ball((-.44,-.310,.24),(.082,.078,.078)),None,P_['skin'],'skin','bface'));P.append((ball((-.475,-.300,.235),(.078,.088,.088)),None,PE['em'],'cloth','cap'))
    return P
import inspect,geo as _G
_src=inspect.getsource(_G.robe).replace('.178,.172,.145,.075]','.184,.196,.186,.085]');assert '.196,.186' in _src;exec(_src)
def her(P):
    P=dict(dict(sc=.95,sx=.86),**P);r=robe(P);m,v=r[0],r[1]
    w=np.asarray(P.get('waist',(0,0,0)),float)
    if np.abs(w).max()>0:                         # let the dress follow the bending waist
        g=P.get('sc',1.);y=v[:,1];k=ss_(y,.03,.26)[:,None];J_=np.array(J['waist']);b=v*(1-k)+((v-J_)@rot(*w).T+J_)*k;m=trimesh.Trimesh(g*(b@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False)
    return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,PE['em'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,PE['dress'],'cloth',lambda c:c[:,1]>-9),(m,v,PE['dress'],'cloth','robe')]
CAM=camera(-14,10,238,(-.10,.10,0));PL=[((1.25,1.0,-.70),1.25,.30),((-1.1,1.4,1.9),2.2,.35)]
def chestpt(P):
    P=dict(dict(sc=.95,sx=.86),**P);return poser(P)(np.array([[-.015,.47,.165]],float),'h_vest')[0]
def P_at(q,br=0.,face=8.):
    w=lp(46,4,q)-3*br;return dict(sc=.95,sx=.86,root=(lp(-.10,-.02,q),FL+.87*.95+.010*br,-.30),rroot=(0,lp(-14,face,q),0),waist=(w,0,0),neck=(lp(10,-4,q)-5*br,0,0),shL=(lp(-30,-4,q),0,-13),shR=(lp(-30,-4,q),0,13),elL=(lp(-30,-24,q),0,0),elR=(lp(-30,-24,q),0,0))
def shot(P,mouth,o=1.,brow=-1.,aon=12):
    d=render(room()+cot()+her(P),CAM,aon=aon,aol=.3,edge=.02,pls=PL);paint(d,o=o,mouth=mouth,brow=brow,who='fskin',bd=False);nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];x,y,z=A[...,0]+.006,A[...,1],A[...,2];px=1/d['ppm']
    for s in(-1,1):
        e_=(x-s*.0365)*s;q=y-.764;k=(p=='fskin')&(z>0)&(np.abs(e_)<.024)&(q>.0105)&(q<.034);d['ovm'][k]=False;k=(p=='fskin')&(z>0)&(np.abs(e_)<.0185)&(np.abs(q-.0200+.34*e_)<max(.0030,px*.62));d['ovm'][k]=True;d['ovc'][k]=(30,14,16)
    # sleeping baby face
    q=p=='bface';X=d['X'];e=d['e']
    im=pal_(d,.10+.80*d['v'])*np.array((.66,.56,.66))
    for L,c in((d['PL'][0]*1.6,(.78,.50,.26)),(d['PL'][1]*1.2,(.36,.36,.38))):im+=pal_(d,.18+.62*d['v']+.24*np.minimum(L,1))*q8(np.minimum(L,1.25))*np.array(c)
    im[e]=im[e]*.12+np.array([26,8,20]);im=np.clip(im,0,255).astype(np.uint8);sky=(p=='tsky')|~d['m']
    v=.20+.62*np.clip((np.mgrid[0:520,0:300][0]-60)/190,0,1);s=ramp(np.clip(v,0,.99),hx('5a7cc0 86a0d4 b8b8dc e8c4c8 ffcfa0 ffe2a4 fff4c8'),.9);im[sky]=s[sky]
    lung=poser(dict(dict(sc=.95,sx=.86),**P))(np.array([[-.075,.42,.05],[.075,.42,.05],[0,.60,.05],[0,.30,.05]],float),'h_vest')
    return dict(im=im,sky=sky,cot=(p=='cot')|(p=='matt')|(p=='blk')|(p=='pil')|(p=='cap')|(p=='bface'),lung=proj(CAM,lung)[:,:2],hand=np.isin(p,['h_skinc','m_slv']))
if __name__=='__main__':
    rail=lambda P,s:np.array([.24 if s>0 else -.34,RT+.02,Z0-.0])
    if 't' in sys.argv:
        o=[]
        P=P_at(0.);P=hold(P,rail(P,1),'L',down=(-.2,-.3,1.));P=hold(P,rail(P,-1),'R',down=(.2,-.3,1.));o.append(shot(P,.2,.4,-.3,6));print(time.time()-t0,flush=True)
        P=P_at(1.);P=hold(P,rail(P,1),'L',down=(-.2,-.3,1.));P=hold(P,chestpt(P),'R',dn=.5,down=(1,.35,0));o.append(shot(P,1.,aon=6));print(time.time()-t0,flush=True)
        cv2.imwrite(OUT+'../t/room.png',np.concatenate([a['im'] for a in o],1)[...,::-1])
    else:
        A0=P_at(0.);A0=hold(A0,rail(A0,1),'L',down=(-.2,-.3,1.));A0=hold(A0,rail(A0,-1),'R',down=(.2,-.3,1.));A1=P_at(1.);A1=hold(A1,rail(A1,1),'L',down=(-.2,-.3,1.));A1=hold(A1,chestpt(A1),'R',dn=.5,down=(1,.35,0));o=dict(rise=[],br=[])
        for q in(0,.2,.45,.7,.9):P=mix(A0,A1,q);P['sc'],P['sx']=.95,.86;o['rise'].append(shot(P,.15+.5*q,lp(.4,1,q),lp(-.2,.35,q)));print(q,time.time()-t0,flush=True)
        for b in(0,.5,1.):
            P=P_at(1.,b);
            for k in('shR','elR','twR','shL','elL','twL'):P[k]=A1[k]
            P=hold(P,rail(P,1),'L',down=(-.2,-.3,1.)) if b else P;P=hold(P,chestpt(P),'R',dn=.5,down=(1,.35,0)) if b else P;o['br'].append(shot(P,.25+.45*b,1.,.35))
        pickle.dump(o,open(OUT+'room.pkl','wb'));print('ok',time.time()-t0)
