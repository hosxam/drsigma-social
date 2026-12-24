"""the corridor: scan room door on the way, theatre at the end. trolley with him on it, two people running it, drip bags swinging"""
from bk_ward import *

PLR=[((0,2.6,1.6),2.6,.25),((0,1.9,-1.),1.8,.2)]
ZL=6.4
def camx(yaw,pitch,ppm,cen):return camera(yaw,pitch,ppm,cen)
CAMC=camera(0,9,150,(0,.38,0))
DOORS=(( -.2,'scan'),(3.1,'or'))
def wall_():
    zb=-1.05;P=[(BX(-4,7,FL_-.05,FL_,zb,7),None,C_['floor'],'floor','floor'),(BX(-4,7,.30,3.2,zb-.08,zb),None,C_['wall'],'wall','wall'),(BX(-4,7,FL_,.30,zb-.08,zb),None,C_['trou'],'wall','dado'),(cat(BX(-4,7,.27,.33,zb,zb+.03),BX(-4,7,FL_,FL_+.1,zb,zb+.02),BX(-4,7,-.02,.06,zb,zb+.05)),None,C_['rail'],'x','trim')]
    fr,lf,gl,hd=[],[],[],[]
    for x,k in DOORS:
        w=.50 if k=='scan' else .72;fr.append(cat(BX(x-w-.06,x-w,FL_,1.42,zb,zb+.06),BX(x+w,x+w+.06,FL_,1.42,zb,zb+.06),BX(x-w-.06,x+w+.06,1.36,1.42,zb,zb+.06)))
        for s in(-1,1):
            a,b=sorted((x,x+s*w));lf.append(BX(a+.008,b-.008,FL_+.02,1.36,zb,zb+.022));cx=x+s*w*.5;gl.append(cyl((cx,.72,zb+.02),(cx,.72,zb+.03),.13,36) if k=='or' else BX(cx-.09,cx+.09,.45,1.05,zb+.02,zb+.03));hd.append(BX(x+s*.05-.02,x+s*.05+.02,.05,.38,zb+.02,zb+.05));hd.append(BX(a+.02,b-.02,FL_+.04,FL_+.34,zb+.02,zb+.026))
        hd.append(BX(x-.42,x+.42,1.50,1.76,zb,zb+.05))
    P+=[(cat(*fr),None,C_['rail'],'gloss','frame'),(cat(*lf),None,G_['cur'],'wood3','leaf'),(cat(*gl),None,C_['wall'],'gloss','glass'),(cat(*hd),None,C_['rail'],'gloss','hand')]
    # things along the wall: extinguisher-free: a bench, a plant, notice frames
    P.append((cat(rbox(1.05,2.05,-.30,-.24,zb+.05,zb+.42,.02,4),*[BX(x-.02,x+.02,FL_,-.28,z-.02,z+.02) for x in(1.15,1.95) for z in(zb+.10,zb+.36)]),None,G_['gown'],'gloss','bench'));P.append((cat(*[BX(x-.17,x+.17,.62,1.10,zb,zb+.025) for x in(1.30,1.82,-1.35)]),None,P2['cream'],'x','pic'));P.append((cat(*[BX(x-.45,x+.45,2.05,2.10,-.35,.0) for x in(-1.6,.0,1.6,3.2,4.8)]),None,P2['white'],'flatc','tube'));return P
def trolley():
    """x along the corridor, head at the right end"""
    P=[(rbox(-1.0,1.0,.02,.12,-.32,.32,.04,5),None,C_['sheet'],'cloth','pad'),(cat(rbox(-1.02,1.02,-.05,.02,-.33,.33,.012,2),*[cyl((x,-.05,z),(x*.86,FL_+.10,z),.02) for x in(-.75,.75) for z in(-.26,.26)],cyl((-.65,FL_+.18,.26),(.65,FL_+.18,.26),.016),cyl((-1.12,.16,-.26),(-1.12,.16,.26),.018),cyl((-1.12,.16,.26),(-1.0,.0,.26),.014),cyl((-1.12,.16,-.26),(-1.0,.0,-.26),.014),cyl((.86,.0,-.30),(.86,1.36,-.30),.014),cyl((.70,1.36,-.30),(1.02,1.36,-.30),.010)),None,C_['rail'],'gloss','tr')]
    P.append((cat(*[ball((x*.86,FL_+.06,z),(.06,.06,.03)) for x in(-.75,.75) for z in(-.26,.26)]),None,P2['dark'],'gloss','wh'))
    pl=grid(lambda u,v:(lp(.52,.98,u),.12+.09*max(0,(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4))**.6,lp(-.27,.27,v)),40,40);P.append((pl,None,C_['wall'],'cloth','pill'));return P
def laid():
    """him under a blanket, head and arms out, head to the right"""
    P=dict(root=(0,0,0),rroot=(-90,0,0),waist=(16,0,0),neck=(14,24,0),shL=(4,0,-10),shR=(4,0,10),elL=(-16,0,0),elR=(-16,0,0));M=np.array([[0,0,-1.],[0,1,0],[1,0,0]]);T=np.array([.04,.215,0]);o=[]
    for m,v,p,s,n in him_(P,'A'):
        if n in('skin','hair','shirt'):o.append((trimesh.Trimesh(np.asarray(m.vertices)@M.T+T,m.faces,process=False),v,p,s,n))
    def bl(u,v):
        x=lp(-1.0,.30,u);w=lp(-1,1,v);a=abs(w);h=np.interp(x,[-1,-.86,-.78,-.5,-.1,.1,.30],[.10,.24,.23,.17,.18,.21,.20])
        if a<.62:q=a/.62;return (x,.125+h*math.sqrt(max(0,1-q**2.6))+.006*math.sin(x*22+w*9),.30*q*math.copysign(1,w))
        q=(a-.62)/.38;return (x,.125-.30*q+.01*math.sin(x*30),(.345+.012*math.sin(x*26+q*2))*math.copysign(1,w))
    o.append((grid(bl,110,70),None,G_['hij'],'cloth','blan'));return o
def runner(ph,x,col,hij=None,z=0.):
    """clogs, loose scrubs, both hands on the trolley"""
    a=2*math.pi*ph;s,c=math.sin(a),math.cos(a);P=dict(root=(x,FL_+.905+.025*abs(c),z),rroot=(0,90,0),waist=(16,0,0),neck=(-6,-30,0),hipL=(-36*s-6,0,-2),hipR=(36*s-6,0,2),knL=(14+56*max(0,-c),0,0),knR=(14+56*max(0,c),0,0),anL=(-6+16*max(0,-s),0,0),anR=(-6+16*max(0,s),0,0),shL=(-46,0,-6),shR=(-46,0,6),elL=(-34,0,0),elR=(-34,0,0),sc=.97)
    if hij is None:return [pose('h_skinc',P,C_['skB'],'skin','rskin'),pose('h_hair',P,P2['hair'],'hair','rhair'),pose('b_tee',P,col,'cloth','rs'),pose('h_trou',P,col,'cloth','rt'),pose('h_boot',P,P2['white'],'x','rb')]
    P=dict(P,sx=.9);r=robe({},ph,.9);v=r[1];o=[pose('f_skin',P,C_['skA'],'skin','fskin'),pose('f_hijab',P,hij,'cloth','fh'),armcut('h_skinc',P,C_['skA'],'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,col,'cloth',lambda c:c[:,1]>-9),(trimesh.Trimesh(poser(dict(P,hipL=(0,0,0),hipR=(0,0,0),knL=(0,0,0),knR=(0,0,0),anL=(0,0,0),anR=(0,0,0)))(v,'b_tee'),r[0].faces,process=False),v,col,'cloth','robe'),bibm(P,hij,'fh')];return o
def lit(d,k=1.):
    a=pal_(d,.10+.62*d['v']+.20*np.minimum(d['PL'][0]*1.4,1));L=np.minimum(d['PL'][0]*1.5+.6*d['PL'][1],1.3);a=a*(np.array([.46,.52,.76])+q8(L)*np.array([.62,.62,.56]));a[d['e']]=(8,8,20);return np.clip(a*k,0,255).astype(np.uint8)
if __name__=='__main__':
    q='q' in sys.argv;ao=4 if q else 12;o={}
    d=render(wall_(),dict(CAMC,c=np.array([1.75,.38,0])),w=1050,h=520,aon=ao,aol=.3,edge=.02,pls=[((x,2.0,.6),1.5,.25) for x in(1.6,)]+[((x,2.05,-.2),1.1,.3) for x in(-1.6,0,1.6,3.2,4.8)]);d['PL']=[sum(d['PL'][1:]),d['PL'][0]];im=lit(d);p=np.array(d['names']+[''])[d['pid']];im[p=='tube']=(236,248,255);pj=lambda x,y,z:tuple(float(v) for v in proj(dict(CAMC,c=np.array([1.75,.38,0])),np.array([[x,y,z]]),1050,520)[0,:2]);o['bg']=im;o['pt']={k:pj(x,1.63,-1.0) for x,k in DOORS};o['dr']={k:(pj(x-(.5 if k=='scan' else .72),1.36,-1.),pj(x+(.5 if k=='scan' else .72),FL_,-1.)) for x,k in DOORS};o['glass']=p=='glass';print('bg',round(time.time()-t0,1),o['pt'],flush=True)
    F=[]
    for i in range(2 if q else 8):
        ph=i/8;ps=trolley()+laid()+runner(ph,-1.52,G_['gown'],z=.02)+runner(ph+.5,.42,COAT,G_['hij'],z=-.60);d=render(ps,CAMC,w=560,h=520,aon=ao,aol=.3,edge=.02,pls=PLR);paint(d,o=.12,mouth=1.6,brow=-1.,who='skin',bd=True);m,c=d['ovm'].copy(),d['ovc'].copy()
        for w_,bd in(('rskin',False),('fskin',False)):paint(d,o=1.,mouth=0.,brow=.1,who=w_,bd=bd);k=d['ovm'];m|=k;c[k]=d['ovc'][k]
        d['ovm'],d['ovc']=m,c;F.append(dict(im=lit(d,1.06),m=d['m']));print(i,round(time.time()-t0,1),flush=True)
    o['run']=F;o['hook']=tuple(float(v) for v in proj(CAMC,np.array([[.86,1.36,-.30]]),560,520)[0,:2])
    pickle.dump(o,open(AA+('run_q' if q else 'run')+'.pkl','wb'));a=o['bg'][:,:].copy()
    f=F[0];x0=200;k=f['m'];a[:,x0:x0+560][k]=f['im'][k];cv2.imwrite(TT+'run.png',cv2.resize(a[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
