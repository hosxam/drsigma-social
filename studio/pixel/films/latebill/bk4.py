"""small things: red cells (round, dented), strep beads, antibodies, C3 beads, white cells, capsule, blood tube, salt shaker, toilet bowl, gauge cuff"""
import sys;sys.path.insert(0,'/home/claude/px/vid/latebill')
src=open('/home/claude/px/vid/mondaytablet/bk_prop.py').read().split("if __name__")[0]
import re
src=src.split("\no=")[0].split("\no={}")[0]
exec(src)
import math,time;t0=time.time();HE='/home/claude/px/vid/latebill/'
from geo import vn as _vn
P.update(rb=hx('30040a 5a0a12 8a141c b42428 d63c36 ec5e4c f88a70 fdb89c ffdcc8 ffffff ffffff'),dy=hx('200408 3e0a0e 621418 862420 a63a2c c2583e d87e5a e8a880 f4cfae fdeedc ffffff'),st=hx('1c0632 34105a 541c8a 7a2cb8 a044d8 be6cec d69af6 eac6fc f8e6ff ffffff ffffff'),ab=hx('0a2a44 124a70 1e70a0 349ac8 5cc0e4 90def4 c0f0fc e6fbff ffffff ffffff ffffff'),
 c3=hx('3a2402 6a4404 9c6a08 cc9414 ecbc2c fad858 fff094 fffad0 ffffff ffffff ffffff'),wb=hx('28405a 3e6080 5a84a4 7aa6c2 9ac2d8 b8d8e8 d2e8f2 e8f5fa f8fdff ffffff ffffff'),caps=hx('04283a 0a4460 12688e 1e90bc 3cb4dc 74d0ee a8e6f8 d6f6fe f4fdff ffffff ffffff'),
 bld=hx('1c0408 380810 5c0e1a 841826 a82834 c43e46 da5e60 ea8682 f6b0a8 fcd8d0 ffffff'),por=hx('3c4a64 5a6a86 7c8ca6 9caabf bac6d5 d2dbe6 e4eaf1 f2f6f9 fcfdfe ffffff ffffff'),wat=hx('6a5010 8a6c18 ac8a24 ccaa38 e4c658 f2dc86 faecb4 fef8dc ffffff ffffff ffffff'))
ico=trimesh.creation.icosphere(4)
def rbcm():
    v=ico.vertices.copy();r=np.hypot(v[:,0],v[:,1]);th=.18+.62*r**2-.44*r**6;h=np.sqrt(np.clip(1-r*r,0,1))**.7*th*1.15;return tm.Trimesh(np.stack([v[:,0],v[:,1],np.sign(v[:,2])*h],1),ico.faces,process=False)
def dysm(s):
    r=np.random.default_rng(s);m=rbcm();v=np.asarray(m.vertices)*np.array([.80,.72,1.1]);a=np.arctan2(v[:,1],v[:,0]);v=v*(1+.10*np.sin(2*a+s)+.09*np.sin(3*a+2*s))[:,None];q=[tm.Trimesh(v,m.faces,process=False)]
    for j in range(3):
        b=s*1.3+j*2.2+r.uniform(-.3,.3);k=r.uniform(.15,.22);q.append(T(ico,.72*math.cos(b),.64*math.sin(b),.10,(k,k,k)))
    return join(q)
def ybody():
    c=lambda a,b,r:trimesh.creation.capsule(radius=r,height=np.linalg.norm(np.array(b)-a),count=[12,12]).apply_transform(trimesh.geometry.align_vectors([0,0,1],(np.array(b)-a)/np.linalg.norm(np.array(b)-a))).apply_translation((np.array(a)+np.array(b))/2)
    return join([c(np.array([0.,-.95,0]),(0,-.05,0),.17),c(np.array([0.,.0,0]),(.62,.72,0),.16),c(np.array([0.,.0,0]),(-.62,.72,0),.16),c(np.array([.10,.32,.12]),(.40,.80,.12),.11),c(np.array([-.10,.32,.12]),(-.40,.80,.12),.11)])
def capsule():
    def half(s):
        R=.24*(1.05 if s>0 else 1);pr=[(.001,.62)]+[(R*np.sin(a),.62-R+R*np.cos(a)) for a in np.linspace(.15,np.pi/2,14)]+[(R,-.04 if s>0 else .0)];m=lathe([(r,y*s) for r,y in pr],60,'y');m.fix_normals();return T(m,R=np.array([[0,1,0],[-1,0,0],[0,0,1.]]))
    return [(half(1),'caps','cartilage'),(half(-1),'white','cartilage')]
rz=lambda a:(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def crop(d):ys,xs=np.nonzero(d['m']);s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));return dict(im=d['im'][s],m=d['m'][s],pid=d['pid'][s])
def many(mf,pal,st,sizes,rots,ext=2.4):return {s:[crop(shot([(T(mf(i) if callable(mf) else mf,R=R),pal,st)],w=s,h=s,ext=ext,aon=10,edge=.5)) for i,R in enumerate(rots)] for s in sizes}
o={};R_=[rz(37*i)@Rx([8,40,62,25,78,50,15,70,35,58][i]) for i in range(10)]
o['rbc']=many(rbcm(),'rb','wet',(18,26,38,58),R_);o['dys']=many(dysm,'dy','wet',(18,26,38,58),[rz(50*i)@Rx([10,25,35,15,30,20][i]) for i in range(6)])
o['st']=many(ico,'st','wet',(9,14,20,30,44),[np.eye(3)],2.15)
Y=ybody();o['ab']=many(Y,'ab','wet',(16,24,36),[rz(45*i) for i in range(8)],2.5)
c3=trimesh.creation.icosahedron();c3=tm.Trimesh(np.asarray(c3.vertices)[c3.faces].reshape(-1,3),np.arange(60).reshape(-1,3),process=False);o['c3']=many(c3,'c3','wet',(8,12,18,28),[rz(25*i)@Rx(30*i) for i in range(4)],2.2)
def wb(i):
    v=ico.vertices;n=_vn(v,2.6,i+3)*.16+_vn(v,7.,i+9)*.07;return tm.Trimesh(v*(1+n)[:,None],ico.faces,process=False)
o['wb']=many(wb,'wb','wet',(90,),[np.eye(3)]*4,2.7);print('cells',time.time()-t0,flush=True)
o['cap']=[crop(shot([(T(m,R=rz(a)),p,s) for m,p,s in capsule()],w=170,h=150,ext=1.55)) for a in(-24,10,50,95,140)]
def tubeb():
    b=[(lathe([(.001,-1.0),(.09,-.98),(.155,-.92),(.172,-.84),(.172,.30),(.001,.30)],50,'y'),'bld','cartilage'),(T(lathe([(.202,.62),(.204,.32)],50,'y')),'clear','cartilage'),(lathe([(.001,.92),(.17,.92),(.225,.88),(.235,.60),(.215,.56),(.001,.56)],50,'y'),'red','cartilage')];return b
d=shot(tubeb(),w=130,h=430,ext=2.2,cen=(0,-.04,0),pitch=6);o['tube']=dict(im=d['im'],m=d['m'],pid=d['pid'])
pr=[(.001,-.80),(.40,-.80),(.46,-.74),(.42,-.2),(.34,.36),(.33,.42)];cap=[(.36,.40),(.37,.46),(.35,.62),(.26,.76),(.12,.83),(.001,.84)]
g=lathe(pr,60,'y');salt_=lathe([(.001,-.76),(.38,-.76),(.43,-.70),(.40,-.2),(.385,-.02),(.001,.02)],60,'y');hol=join([T(sph,.17*math.cos(a),.79-.0,.17*math.sin(a),(.030,.02,.030)) for a in np.linspace(0,6.28,7)[:-1]]+[T(sph,0,.84,0,(.03,.02,.03))])
d=shot([(g,'clear','cartilage'),(lathe(cap,60,'y'),'steel','cartilage'),(hol,'dark','x')],w=190,h=270,ext=1.95,cen=(0,0,0),pitch=22);im=d['im'];Yy,Xx=np.mgrid[0:270,0:190].astype(float);k=(d['pid']==0)&(Yy>150+3*np.sin(Xx/9));r=np.random.default_rng(1);n=r.random(k.shape);im[k]=(im[k]*.35+np.array([236,240,248])*.65).astype(np.uint8);im[k&(n<.12)]=(196,206,224);im[k&(n>.93)]=(255,255,255)
o['shaker']=dict(im=im,m=d['m'],pid=d['pid'])
# toilet bowl seen from above and in front, nobody there
def ring(prof,n=90):
    V=[];F=[];M=len(prof)
    for i in range(n):
        a=2*np.pi*i/n;ex=math.sin(a);ez=math.cos(a)*(1.28 if math.cos(a)>0 else 1.05)
        for r_,y in prof:V.append((r_*ex,y,r_*ez))
    for i in range(n):
        for j in range(M-1):a,b=i*M+j,((i+1)%n)*M+j;F+=[(a,b,a+1),(b,b+1,a+1)]
    m=tm.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
bowl=ring([(.62,-1.2),(.70,-.7),(.92,-.25),(1.0,.0),(.98,.05),(.78,.05),(.74,.0),(.70,-.20),(.58,-.50),(.36,-.72),(.001,-.78)]);seat=ring([(1.03,.06),(1.04,.12),(1.0,.17),(.90,.19),(.78,.17),(.72,.12),(.72,.07)]);wat=ring([(.60,-.40),(.001,-.40)])
lid=T(box(1.9,2.0,.10,r=.09),0,1.02,-1.22,R=None);tank=T(box(2.1,1.5,.5,r=.09),0,1.1,-1.62)
d=shot([(bowl,'por','cartilage'),(seat,'white','cartilage'),(wat,'wat','cartilage'),(tank,'por','cartilage'),(lid,'white','cartilage')],w=300,h=520,ext=5.0,cen=(0,.15,0),yaw=0,pitch=48,edge=.02,aol=.8);o['wc']=dict(im=d['im'],m=d['m'],pid=d['pid'])
pickle.dump(o,open(HE+'a/prop.pkl','wb'));print('done',time.time()-t0)
C=np.full((620,1500,3),(40,60,90),np.uint8)
def st(q,x,y):h,w=q['m'].shape;C[y:y+h,x:x+w][q['m']]=q['im'][q['m']]
for r_,(k,s) in enumerate((('rbc',58),('dys',58),('ab',36),('c3',28),('st',44),('rbc',26),('dys',26))):
    for i,q in enumerate(o[k][s]):st(q,5+i*60,5+r_*62)
for i,q in enumerate(o['cap']):st(q,5+i*120,445)
st(o['tube'],620,5);st(o['shaker'],760,5);st(o['wb'][90][0],760,300);st(o['wb'][90][1],860,300);st(o['wc'],1100,20)
cv2.imwrite(HE+'t/p.png',C[...,::-1])
