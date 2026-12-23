"""his right hand (the rig is a left hand, so it is drawn lit from the right and then mirrored): limp, then finger by finger it wakes"""
from pose import *
import handrig as HR_,time
src=open('/home/claude/px/vid/secondcoffee/handrig.py').read()
S_=hx('260c10 46191a 6a2c22 8c4634 ac6245 c68058 dc9e74 ecbc94 f8d8b8 fff0dc');RD_=hx('2e0a12 541a1e 7c2e2c a04a3e be6650 d6846a e8a286 f4bea2 fcd8c4 ffeede')
JP=hx('14061e 280e3a 3e1a58 562878 703a98 8a50b4 a26aca ba88dc d0a8ea e4caf6 f6ecfe');WH=hx('5a5a70 7a7a90 9a9aac b8b8c6 d0d0da e4e4ea f2f2f4 fcfcfa ffffff ffffff ffffff')
R_=Rv(u*.95+lat*.30,-n*.62+lat*.50);Cn=wr+u*.10+R_[0]*.05;EX=3.55
def one(aon,**kw):
    o=shot(R_,Cn,EX,300,520,aon,sub=2,**kw);h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=np.where((o['red']+bb*.7>.46)[...,None],RD_[ix],S_[ix]);k=o['nail']>0;im[k]=np.clip(im[k]*.75+np.array([255,226,220])*.27,0,255);im[o['ne']]=im[o['ne']]*.72;im[o['e']]=(26,8,18);return dict(im=np.clip(im,0,255).astype(np.uint8)[:,::-1].copy(),m=o['m'][:,::-1].copy())
def slv(kw,c0,off,pal,wv):
    m,r,I=build(sub=1,**kw);c=(m.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*off,m.faces[c<c0],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(wv*(np.sin(al*17+((v-wr)@lat)*5)+.6*np.sin(al*33+1)))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3)
    a_,b_=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a_,b_,process=False);IR,t,N,P=cast(q,R_,Cn,EX,300,520);M=t>=0;A=ao(IR,t,N,P,.5,14,1);L=np.array([.48,.60,.64]);L/=np.linalg.norm(L);v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A;bb=np.tile(B8,(66,38))[:520,:300];im=pal[np.clip(np.floor(v*11+bb*.75),0,10).astype(int)];z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)))>0);im[e]=(14,8,24);return dict(im=im.astype(np.uint8)[:,::-1].copy(),m=M[:,::-1].copy())
LIMP={2:(38,34,18),3:(44,38,20),4:(50,40,22),5:(56,40,22),1:(8,14,16)};OPEN_={2:(2,4,3),3:(3,5,3),4:(4,6,4),5:(5,7,4),1:(-6,0,2)};GRIP={2:(66,78,40),3:(70,80,42),4:(74,80,42),5:(78,78,42),1:(20,38,34)}
def P_(k):
    """k {finger:0 limp..1 open}"""
    return dict(curl={f:tuple(a*(1-k[f])+b*k[f] for a,b in zip(LIMP[f],OPEN_[f])) for f in LIMP},spr={f:SPR[f]*(.4+1.3*k[f]) for f in SPR},op=(0,0),flex=26-34*np.mean([k[f] for f in k]))
def G_(q):return dict(curl={f:tuple(a*(1-q)+b*q for a,b in zip(OPEN_[f],GRIP[f])) for f in LIMP},spr={f:SPR[f]*(1.7-1.5*q) for f in SPR},op=(-14*q,0),flex=-8+4*q)
if __name__=='__main__':
    t0=time.time();T='test' in sys.argv;a=5 if T else 14;o=[]
    F={f:0. for f in range(1,6)};o.append(one(a,**P_(F)))
    for f in(2,3,4,5,1):
        for k in((1.,) if T else (.5,1.)):F[f]=k;o.append(one(a,**P_(F)))
    g=[one(a,**G_(q)) for q in((.5,1.) if T else (.25,.5,.75,1.))]
    D=dict(wake=o,grip=g,slv=slv(P_(F),-.55,.085,JP,.022),cuf=slv(P_(F),-.44,.050,WH,.004));print(time.time()-t0)
    if not T:pickle.dump(D,open(OUT+'a/hand.pkl','wb'),4)
    def c(q):
        i=np.full((520,300,3),(110,170,160),np.uint8)
        for z in(q,D['cuf'],D['slv']):i[z['m']]=z['im'][z['m']]
        return i
    I=[c(q) for q in o+g];cv2.imwrite(OUT+'t/hand.png',np.concatenate(I[:8],1)[...,::-1])
