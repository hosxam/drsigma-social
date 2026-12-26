"""the neck with its two exits: lymph pipes + bean nodes, veins; and the gland cut in half for the operation"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twoexits')
from bgeo import *
LYM=hx('0a2414 143c22 225a34 38804a 58a464 82c486 aadca6 ccecc4 e4f8dc f6fef0 ffffff');BEA=hx('0e1e0a 1e3614 345422 527634 74984a 98b868 bad48c d4e8b0 e8f4d0 f6fce8 ffffff')
AO=5 if 'test' in sys.argv else 16
thyroid();zb=Z1-.024;ZF=zb+.0085
# chain beside and in front of the jugular vein, both sides, + two in front of the windpipe
N0=[(.0405,.074,1.,-20),(.0480,.049,1.05,15),(.0395,.026,.95,-25),(.0470,.002,1.15,12),(.0385,-.021,1.05,-18),(.0455,-.046,1.0,20),(.0390,-.071,.95,-8)]
def bean(c,s,an):
    a=np.radians(an);R=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]])
    def f(Q):
        q=(Q-np.array(c))@R.T;q=q/s;q=q.copy();q[...,0]+=-90.*(q[...,1]**2)*0+.0;b=ell(q,(0,0,0),(.0036,.0060,.0033));n=np.linalg.norm((q-np.array([-.0046,0,.0006]))*np.array([1,.9,1]),axis=-1)-.0023;k=.0012;h=np.clip(.5-.5*(b+n)/k,0,1);return (b*(1-h)-n*h+k*h*(1-h))*s
    c=np.array(c);return mesh(f,c-.0085,c+.0085,.0005)
def pipe(p,r=.00095,n=70):
    P=spl(p,n);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=(L/.0052)%1;return tube(P,r*(.72+.50*np.sin(np.pi*u)**.8),10),P
B,Pp,PATH,NP=[],[],{},{}
for s in(1,-1):
    C=[(TX+s*x,Y0+y,ZF+.001) for x,y,_,_ in N0]
    for c,(x,y,k,an) in zip(C,N0):B.append(bean(c,k,an if s>0 else 180-an))
    NP[s]=C
    for i in range(len(C)-1):
        a,b=np.array(C[i]),np.array(C[i+1]);m=(a+b)/2+[s*(-.002 if i%2 else .002),0,.0005];q,_=pipe([a,m,b]);Pp.append(q)
    # gland -> nodes
    g=lambda x,y,z:(TX+s*x,Y0+y,z)
    for j,(st,mid,e) in enumerate(((g(.0265,-.012,Z3-.001),g(.0330,-.017,ZF+.004),C[4]),(g(.0265,.004,Z1-.006),g(.0330,.006,ZF+.004),C[3]),(g(.0240,.022,Z1-.012),g(.0310,.028,ZF+.003),C[2]))):
        q,P=pipe([st,mid,e]);Pp.append(q);PATH[(s,j)]=P
    q,P=pipe([C[-1],(C[-1][0]+s*.001,Y0-.100,ZF)]);Pp.append(q)
for i,(x,y) in enumerate(((.003,-.045),(-.0045,-.064))):c=(TX+x,Y0+y,zfr(Y0+max(y,-.05))+.0035);B.append(bean(c,.8,80 if i else 20));NP[i+5]=[c];q,_=pipe([(TX,Y0-.020,Z2+.004) if i==0 else NP[5][0],(TX+x*.5+.002,Y0+y+.010,c[2]),c]);Pp.append(q)
reg('nds',trimesh.util.concatenate(B));reg('lym',trimesh.util.concatenate(Pp))
n1=mesh(lambda Q:nod(Q,1.),(NC[0]-.015,NC[1]-.016,Z3-.012),(NC[0]+.015,NC[1]+.016,Z3+.022),.0007);reg('nod',n1)
EX=[('lym','.',LYM,'wet'),('nds','.',BEA,'lobe')]
cam=CAM(sc=2200.,aon=AO);o={}
def go(n,L,c=cam):d=sprite(L,**c);o[n]=KEEP(d);print(n,round(time.time()-t0,1),flush=True);return d
d=go('full',LAY([('nod','.',NOD,'lobe')]+EX));px=lambda q:[tuple(float(a) for a in d['pix'](np.array(z,float))) for z in np.atleast_2d(np.array(q,float))]
go('plain',LAY(EX))
o['pt']=dict(nod=px((NC[0],NC[1],Z3))[0],isth=px((TX,Y0-.016,Z2))[0],lobeL=px((TX-.019,Y0-.008,Z1))[0],N={s:px(NP[s]) for s in NP},P={k:px(v) for k,v in PATH.items()},jugR=px([(TX+.0465,Y0+y,zb) for y in np.linspace(.09,-.095,30)]),vein=px([(TX+.0235,Y0-.002,Z1),(TX+.031,Y0+.0,Z1-.01),(TX+.0445,Y0-.012,zb)]))
# operation: one half stays, the other half with its lump comes out
XC=TX-.0035;hl=(TX-.040,Y0-.042,.0),(TX+.040,Y0+.040,.075)
keep=mesh(lambda Q:np.maximum(gland(Q),Q[...,0]-XC),*hl,.0009);lob=mesh(lambda Q:np.maximum(gland(Q),XC+.0006-Q[...,0]),*hl,.0009)
al=O._C['thy'];vt,vv=O._C['tar'][0][1],O._C['tve'][0][1]
def side(m,sg):c=m.triangles_center[:,0];q=trimesh.Trimesh(m.vertices,m.faces[(c-XC)*sg>0],process=False);q.remove_unreferenced_vertices();return q
reg('keep',keep);reg('lob',lob);reg('ta1',side(vt,-1));reg('tv1',side(vv,-1));reg('ta2',side(vt,1));reg('tv2',side(vv,1))
bas=[l for l in LAY() if l[0] not in('thy','tve','tar')]
go('rest',bas+[('keep','.',THY,'lobe'),('ta1','.','artery','x'),('tv1','.','vein','x')]+EX)
go('lobe',[('lob','.',THY,'lobe'),('nod','.',NOD,'lobe'),('ta2','.','artery','x')])
dump('neck'+('t' if AO==5 else ''),o)
