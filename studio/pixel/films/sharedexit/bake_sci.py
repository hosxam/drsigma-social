"""the enzyme: a small pair of scissors with sleepy eyes in its rings (ray traced), asleep / half / awake; gallstones recut in sizes; a green pea; a fat cube"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
Q='/home/claude/px/vid/sharedexit/';T_=trimesh.Trimesh
STL=hx('0c1626 1e3048 34506c 507492 7298b4 98bace bcd6e2 dceaf0 f2f9fb ffffff ffffff')
VIO=hx('1c0634 380e5c 581a88 7c2cb4 a044d8 c066ec d88cf6 eab4fc f6d8fe fff0ff ffffff')
WHI=hx('5a5a86 8484aa aaaac8 c8c8de e0e0ee f0f0f8 fafaff ffffff ffffff ffffff ffffff');BLK=hx('0a0410 0a0410 0e0616 120a1c 180e24 20142e 2a1c3a 40304e ffffff ffffff ffffff');IRI=hx('5a2a00 7a3e00 a05a04 c87a0c ec9c1c ffbe3c ffd868 ffec9c fff8d0 ffffff ffffff')
def torus(R,r,c,sx=1.,n=56,m=16):
    a=np.linspace(0,2*np.pi,n,endpoint=False);b=np.linspace(0,2*np.pi,m,endpoint=False);A,B_=np.meshgrid(a,b,indexing='ij');d=R+r*np.cos(B_);P=np.stack([d*np.cos(A)*sx,d*np.sin(A),r*np.sin(B_)],-1).reshape(-1,3);i=np.arange(n*m).reshape(n,m);p,q,s,t=i,np.roll(i,-1,0),np.roll(np.roll(i,-1,0),-1,1),np.roll(i,-1,1);return T_(P+np.array(c),np.concatenate([np.stack([p.ravel(),q.ravel(),s.ravel()],1),np.stack([p.ravel(),s.ravel(),t.ravel()],1)]),process=False)
def tube(P,r,n=14):
    P=np.asarray(P,float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);V=[];u=np.array([0,0,1.])
    for p,d,q in zip(P,t,np.broadcast_to(r,len(P))):w=np.cross(d,u);w/=np.linalg.norm(w);z=np.cross(d,w);a=np.linspace(0,2*np.pi,n,endpoint=False);V.append(p+q*(np.cos(a)[:,None]*w+np.sin(a)[:,None]*z))
    V=np.concatenate(V);F=[]
    for j in range(len(P)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    m=T_(V,np.array(F),process=False);m.fix_normals();return m
def ball(c,r,s=(1,1,1),sub=3):m=trimesh.creation.icosphere(subdivisions=sub);return T_(m.vertices*r*np.array(s)+np.array(c),m.faces,process=False)
cat=lambda *m:trimesh.util.concatenate(list(m))
FAT=1.
def blade(s,z):
    """long blade, sharp edge on the inside, bevelled"""
    n=40;y=np.linspace(-.10,1.06,n);u=(y+.10)/1.16;inn=np.full(n,-.012)*s;out=s*FAT*(.125*np.sqrt(np.clip(1-u**3.2,0,1))+.004);mid=inn*.45+out*.55;h=.045*np.clip((1-u)*6,0,1)
    A=np.stack([inn,y,np.full(n,z)],1);M=np.stack([mid,y,z+h],1);B=np.stack([out,y,np.full(n,z)],1);G=np.array([A,M,B]);i=np.arange(3*n).reshape(3,n);p,q,r,t=[k.ravel() for k in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];V=G.reshape(-1,3);F=np.concatenate([np.stack([p,q,r],1),np.stack([p,r,t],1)]);m=T_(V,F,process=False);b=T_(V*[1,1,1]-[0,0,.03],F[:,::-1],process=False);return cat(m,b)
def sci(op,eye,gx=0.,gy=0.,ang=0.):
    L={k:[] for k in('steel','grip','lid','white','iris','pup','line')}
    for s in(1,-1):
        z=.03*s;a=np.radians(op)*(-s);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);f=lambda m,R=R:T_(m.vertices@R.T,m.faces,process=False)
        # the blade on side s belongs to the ring on the other side
        c=np.array([-s*.315,-.70,0]);L['steel'].append(f(blade(s,z)))
        L['grip']+=[f(tube([(0,.05,z),(-s*.05,-.12,z),(-s*.13,-.30,z*.5),(-s*.20,-.44,0)],[.085,.085,.075,.075])),f(torus(.285,.075,c))]
        g=lambda m:T_(m.vertices+(R@c-c),m.faces,process=False)          # eyes stay level
        L['white'].append(g(ball(c+[0,0,-.04],.235)))
        if eye>0 and FAT>1:L['pup'].append(g(ball(c+[0,-.02 if eye==2 else 0,.20],.135,(1,1,.4))))
        elif eye>0:
            e=c+np.array([gx*.09,gy*.09,.0]);L['iris'].append(g(ball(e+[0,0,.17-.05*abs(gx)],.130,(1,1,.45))));L['pup'].append(g(ball(e+[0,0,.215-.05*abs(gx)],.076,(1,1,.4))));L['glint']=L.get('glint',[])+[g(ball(e+[-.045,.05,.25-.05*abs(gx)],.030,(1,1,.5)))]
        # upper lid : a cap cut by a plane that drops
        m=ball(c+[0,0,-.04],.262,sub=4);v=m.vertices-c;cut={0:-.165,1:.02,2:.115,3:.20}[eye]+(s*v[:,0]*(-.35) if eye in(2,) else 0);k=(v[:,1]>cut)[m.faces].all(1);q=T_(m.vertices,m.faces[k],process=False);L['lid'].append(g(q))
        if eye==0:
            x=np.linspace(-.20,.20,15);y=-.165+.0*x;L['line'].append(g(tube(np.stack([c[0]+x,c[1]-.115-.075*np.cos(x/.20*1.45),np.sqrt(np.maximum(.262**2-x**2-(.115+.075*np.cos(x/.2*1.45))**2,0))-.02],1),.026,8)))
    L['steel'].append(ball((0,0,.07),.055,(1,1,.6)))
    pal=dict(steel=STL,grip=VIO,lid=hx('2a0a48 481678 6a26a0 8c3ac4 aa56de c67cee dca2f8 eec8fd faE6ff ffffff ffffff'),white=WHI,iris=IRI,pup=BLK,line=BLK,glint=WHI);o=[]
    for k,m in L.items():
        if m and not (FAT>1 and k=='line' and 0):O._C['s_'+k]=[(k,cat(*m))];o.append(('s_'+k,'.',pal[k],'cartilage' if k in('steel','grip') else 'x'))
    return o
def bake(op,eye,h,gx=0,gy=0,ang=0,aon=10):
    global FAT;FAT=1.9 if h<80 else 1.
    w=h;d=sprite(sci(op,eye,gx,gy),w=w,h=h,ext=2.45,cen=(0,.03,0),yaw=0,pitch=0,roll=ang,aon=aon,aol=.3,edge=.0018 if h>90 else .0025);im,m=np.pad(d['im'],((1,1),(1,1),(0,0))),np.pad(d['m'],1);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(20,4,28);return im,m|e
if __name__=='__main__':
    o={};t='t' in sys.argv[1:]
    if t:show([dict(im=a,m=b) for a,b in(bake(3,0,170),bake(10,1,170),bake(22,3,170),bake(14,2,170,gx=1),bake(3,0,44),bake(20,3,44),bake(3,0,30),bake(24,3,30))],Q+'t/sci.png',k=2);sys.exit()
    # rotations are baked so the light stays put
    for nm,h,na in(('s',34,16),('m',58,16)):
        q={}
        for st,(op,ey) in dict(sleep=(3,0),half=(5,1),a0=(4,2),a1=(14,2),a2=(26,3)).items():q[st]=[bake(op,ey,h,ang=a*360/na,aon=6) for a in range(na)]
        o[nm]=q;print(nm,flush=True)
    o['b']={st:bake(op,ey,170,gx,gy) for st,(op,ey,gx,gy) in dict(sleep=(3,0,0,0),half=(6,1,0,0),a0=(4,3,0,0),a1=(12,3,0,0),a2=(20,3,0,0),a3=(28,3,0,0),l=(16,3,-1,0),r=(16,3,1,0),d0=(4,2,0,.6),d1=(16,2,0,.6),d2=(28,2,0,.6)).items()}
    O._C['pea']=[('p',ball((0,0,0),1.,sub=5))];PEA=hx('0c2a08 184a0e 2a6e16 44921e 66b42c 8cd044 b2e468 d4f498 f0fccc ffffff ffffff')
    o['pea']={r:(lambda d:(d['im'],d['m']))(sprite([('pea','.',PEA,'wet')],w=r,h=r,ext=2.08,cen=(0,0,0),yaw=0,pitch=0,aon=2,edge=.5)) for r in(40,72,110)}
    pickle.dump(o,open(Q+'a/sci.pkl','wb'))
