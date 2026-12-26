"""hands: his hand on the bed rail; a gloved hand and the two syringes on a tray"""
from w_ward import *
import re
src=open('/home/claude/px/mesh/hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
os.chdir('/home/claude/px/mesh')
def norm(m,I):
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
def mk(C,S,M,off,mir=1):
    m,J=norm(*hand(C,S));M=np.asarray(M,float)@np.diag([mir,1,1]);f=lambda p:np.asarray(p)@M.T+np.array(off)
    return trimesh.Trimesh(f(m.vertices),m.faces if mir>0 else m.faces[:,::-1],process=False),{k:[f(p) for p in q] for k,q in J.items()}

B=np.array([[1,0,0],[0,0,-1],[0,1,0.]])
def lx(pr,n=36):   # lathe about x
    V=[];F=[]
    for r,x in pr:V+=[(x,r*np.cos(a),r*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(pr)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
MV=lambda m,o:trimesh.Trimesh(np.asarray(m.vertices)+np.array(o),m.faces,process=False)
GREY=hx('10141a 1c222a 2c343e 3e4854 525e6c 687686 8290a0 9eacba bcc8d2 dae2e8 f6f8fa');GREEN=hx('02241a 063a2a 0c5a40 147a56 1e9a6c 34b884 58d0a0 86e4be b2f2d8 d8faec f6fffa')
CLR=hx('26323e 3c4c5c 566a7c 74889a 92a6b6 b0c2ce c8d6e0 dce8ee ecf4f8 fafdff ffffff')
def syr(tag,o,rz=0):
    R=rot(0,rz,0);f=lambda m:MV(trimesh.Trimesh(np.asarray(m.vertices)@R.T,m.faces,process=False),o)
    reg(tag+'fl',f(cat(lx([(0,-1.12),(.165,-1.12),(.165,.42),(0,.42)]))));reg(tag+'gl',f(cat(lx([(.10,-1.30),(.10,-1.13),(.172,-1.12),(.172,-1.06)]),lx([(.172,.42),(.172,1.10),(.10,1.10)]),lx([(.10,1.10),(.31,1.10),(.31,1.16),(.10,1.16)]))));reg(tag+'pl',f(cat(lx([(0,.42),(.160,.42),(.160,.54),(0,.54)]),lx([(.07,.54),(.07,1.62),(0,1.62)]),lx([(0,1.62),(.24,1.62),(.24,1.69),(0,1.69)]))));reg(tag+'cp',f(lx([(0,-2.0),(.055,-2.0),(.07,-1.30),(.10,-1.28),(.10,-1.14)])))
    reg(tag+'lb',f(lx([(.178,-.80),(.178,.10)])));reg(tag+'tk',f(cat(*[lx([(.176,x),(.176,x+.022)]) for x in np.arange(-1.0,1.05,.16)])))
def SY(tag,p):return [(tag+'fl','.',p,'cartilage'),(tag+'gl','.',CLR,'cartilage'),(tag+'pl','.',P_l['sheet'],'cartilage'),(tag+'cp','.',P_l['yel'],'cartilage'),(tag+'lb','.',P_l['sheet'][4:],'x'),(tag+'tk','.',P_l['black'],'x')]
def light2(d,g=(1,1,1.06),lamp=None):
    im=d['im'].astype(float)*np.array(g)
    if lamp is not None:X=d['P'];im=im*(.78+.42*np.exp(-((X-np.array(lamp[:3]))**2).sum(-1)/(2*lamp[3]**2)))[...,None]
    return np.clip(im,0,255).astype(np.uint8)
def sleeve(a,d,r0,r1,L):
    d=d/np.linalg.norm(d);p=np.cross(d,[0,0,1.]);p/=np.linalg.norm(p);q=np.cross(d,p);R=[]
    for i in range(70):
        k=i/69;s=k*L;th=np.linspace(0,2*np.pi,48,endpoint=False);r=(r0+(r1-r0)*min(1,s/2))*(1+.05*np.sin(s*7+1.6*np.sin(th*2+s))+.03*np.sin(th*5+s*3))
        if i==0:R.append(a+d*.10+(r*.85)[:,None]*(np.cos(th)[:,None]*p+np.sin(th)[:,None]*q))
        R.append(a+d*s+r[:,None]*(np.cos(th)[:,None]*p+np.sin(th)[:,None]*q))
    return loft(R)
def rail():
    m0=2.4;C0=dict(w=300,h=520,ext=5.0,cen=(.0,-.55,.45),yaw=-14,pitch=30,aon=16,aol=.35,edge=.004)
    G={2:(28,58,42),3:(30,60,44),4:(28,58,44),5:(20,50,38),1:(8,22,20)};S0={2:4,3:0,4:-3,5:-9,1:-12}
    O={2:(-4,10,8),3:(-4,12,8),4:(-2,14,10),5:(0,16,10),1:(-8,2,2)};So={2:9,3:2,4:-6,5:-14,1:10}
    R={2:(12,38,22),3:(14,40,24),4:(16,40,24),5:(14,40,24),1:(2,14,12)}
    mx=lambda a,b,k:{f:tuple(np.array(a[f])*(1-k)+np.array(b[f])*k) if isinstance(a[f],tuple) else a[f]*(1-k)+b[f]*k for f in a}
    h,J=mk(G,S0,rot(12,0,0)@B,(0,0,0));q=lambda j:np.mean([J[f][j] for f in(2,3,4,5)],0);c=q(1);ry=(q(0)+q(2))/2;ry=ry+(ry-c)*.22;Y0,Z0=ry[1]-.02,ry[2];print('rail',ry)
    # blanket + mattress behind and below the rail
    r=cyl((-6,Y0,Z0),(6,Y0,Z0),.145,40);posts=cat(*[cyl((x,Y0,Z0),(x,Y0-4,Z0),.085,24) for x in(-3.1,-1.75,1.55,2.9)]);reg('rl',cat(r,posts,*[MV(trimesh.creation.icosphere(subdivisions=2,radius=.165),(x,Y0,Z0)) for x in(-3.1,-1.75,1.55,2.9)]))
    def bk(u,v):
        x=lp_(-6,6,u);s=v*7.5;f=.16*np.sin(x*2.3+1.2*np.sin(s*.8)+s*.5)+.09*np.sin(x*4.7-s*.9)
        w=float(np.clip((s-3.9)/1.2,0,1));w=w*w*(3-2*w);return (x,Y0-1.5+(f*.8+.25*np.sin(s*.9))*(1-w)-max(0,s-4.5)*1.0-.18*w,Z0-5.4+min(s,4.5)+.35*np.clip(s-4.5,0,1)+f*.7*w)
    reg('bk',grid(bk,150,120));reg('sh',BX(-6,6,Y0-5.6,Y0-4.5,Z0-5,Z0-1.3))
    o=dict(clamp=[],trem=[],rest=[])
    def go(C,S,rx,off,rz=0):
        h,J=mk(C,S,rot(rx,0,rz)@B,off);reg('hh',h);w=np.array(J[2][0])*0+np.array(off);d_=(rot(rx,0,rz)@B)@np.array([0,-1,0]);reg('wb',cyl(w+d_*.44+[0,-.02,0],w+d_*.57+[0,-.02,0],.305,40));e_=w+d_*1.55;reg('sv',sleeve(e_,d_,.50,.60,5))
        d=sprite([('hh','.',LSK2,'skin'),('rl','.',P_l['steel'],'cartilage'),('bk','.',BLK,'bone'),('sh','.',P_l['sheet'],'bone'),('wb','.',P_l['sheet'],'x'),('sv','.',MINT,'bone')],**C0);nm=list(d['names'])
        g=np.array([.86,.84,1.0]);return light2(d,g,(-.2,Y0+.3,Z0+.2,1.9)),d['m'],{k:tuple(float(a) for a in d['pix'](np.array(J[2][0]) if k=='kn' else np.array(J[3][3]))) for k in('kn','tip')}
    for i in range(5):k=i/4;o['clamp'].append(go(mx(O,G,k),mx(So,S0,k),12+26*(1-k),(0,.62*(1-k)**1.3,-.25*(1-k))))
    r_=np.random.default_rng(3)
    for i in range(6):a=r_.normal(0,1,5);G2={f:tuple(np.array(G[f])+np.array([-5,-7,-5])*abs(a[f-1])) for f in G};o['trem'].append(go(G2,{f:S0[f]+2.2*a[f-1] for f in S0},12+3.2*(-1)**i,(.035*(-1)**(i//2),.02+.03*(i%2),0),2.4*(-1)**i))
    for i in range(3):o['rest'].append(go(mx(R,G,.25),mx(So,S0,.8),10+.5*i,(0,.015*i,.02)))
    dump('rail',o);show_([dict(im=a[0],m=np.ones((520,300),bool)) for a in(o['clamp'][0],o['clamp'][2],o['clamp'][4],o['trem'][1],o['trem'][2],o['rest'][0])],HERE+'tmp/h.png')
def tray():
    C1=dict(w=300,h=520,ext=6.6,cen=(.1,0,.35),yaw=0,pitch=58,aon=16,aol=.35,edge=.004)
    ZG,ZN=.55,-1.05
    def tr():
        reg('pan',cat(rbox(-2.35,2.45,-.30,-.20,-2.0,1.5,.05,3),*[rbox(a,b,-.30,.02,c,e,.05,3) for a,b,c,e in((-2.42,-2.30,-2.05,1.55),(2.40,2.52,-2.05,1.55),(-2.42,2.52,-2.07,-1.95),(-2.42,2.52,1.45,1.57))]))
        reg('clo',grid(lambda u,v:(lambda x,z:(x,-.34+.05*np.sin(x*2.1+z*1.3)+.03*np.sin(x*4+z*3.3),z))(lp_(-6.5,6.5,u),lp_(-7.5,7.5,v)),90,120))
        reg('gz',MV(cat(*[rbox(-1.3+.04*i,-.3+.03*i,-.18+.035*i,-.15+.035*i,-.55,.15,.015,2) for i in range(1)]),(9,0,0)))
    tr();syr('a',(0,0,ZG),-4);syr('n',(0.1,0,ZN),5);BG=[('pan','.',P_l['steel'],'cartilage'),('clo','.',P_l['scrub'] if 0 else hx('0a1430 10204a 182e66 223e82 2e509c 4068b4 5a84c8 7aa0da 9cbcea c2d8f6 e6f0fe'),'bone')];o={}
    for n,L in(('both',SY('a',GREY)+SY('n',GREEN)),('nogrey',SY('n',GREEN)),('nogreen',SY('a',GREY)),('none',[])):d=sprite(BG+L,**C1);o[n]=light2(d,(.80,.78,.92),(-.4,.6,-.2,2.4))
    G={2:(34,50,34),3:(36,52,36),4:(38,54,36),5:(40,54,36),1:(20,26,22)};S0={2:2,3:0,4:-2,5:-4,1:-16};O={2:(6,18,12),3:(8,20,12),4:(10,22,12),5:(12,24,14),1:(-2,8,8)};So={2:8,3:2,4:-5,5:-12,1:8}
    T=rot(0,180,0)
    def go(k,L,z,rx=20):
        C={f:tuple(np.array(O[f])*(1-k)+np.array(G[f])*k) for f in G};S={f:So[f]*(1-k)+S0[f]*k for f in G};M=T@rot(rx,0,0)@B
        g,J=mk(G,S0,M,(0,0,0));q=lambda j:np.mean([J[f][j] for f in(2,3,4,5)],0);c=(q(0)+q(2))/2;c=c+(c-q(1))*.45;off=np.array([.25,0,z])-c
        h,J=mk(C,S,M,off+np.array([0,.45*(1-k),.18*(1-k)]));reg('gh',h);w=off+np.array([0,.45*(1-k),.18*(1-k)]);d_=M@np.array([0,-1,0]);reg('cu',cyl(w+d_*.75,w+d_*.95,.40,40));reg('sl',sleeve(w+d_*.92,d_,.46,.72,9))
        d=sprite([('gh','.',P_l['glove'],'skin'),('cu','.',P_l['glove'],'x'),('sl','.',P_l['scrub'],'bone')]+L,**C1);return light2(d,(.94,.94,1.0)),d['m']
    for n,L,z in(('grey',SY('a',GREY),ZG),('green',SY('n',GREEN),ZN)):o[n]=dict(open=[go(k,[],z) for k in(0,.5)],hold=go(1,L,z),z=z)
    dump('tray',o);f=lambda b,q:dict(im=np.where(q[1][...,None],q[0],o[b]),m=np.ones((520,300),bool))
    show_([dict(im=o['both'],m=np.ones((520,300),bool)),f('both',o['grey']['open'][0]),f('nogrey',o['grey']['hold']),f('both',o['green']['open'][0]),f('nogreen',o['green']['hold'])],HERE+'tmp/tr.png')
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
