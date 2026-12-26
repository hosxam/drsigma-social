"""trauma bay: the 3D people and trolley of an earlier film, laid flat, new colours, new cameras, bag and mask"""
import sys;H_='/home/claude/px/vid/halfsentence/';sys.path.insert(0,H_)
s=open(H_+'ward.py').read().replace('BK=52','BK=16').replace("PF=HERE+'a/pose.pkl'","PF='/home/claude/px/vid/pushedair/a/pose.pkl'")
for a,b in(("ochre=hx('2a1206 482008 6a340e 8c4c18 ac6826 c88438 dc9e50 ecb870 f6d096 fce6c0 fff6e4')","ochre=hx('06201c 0a322a 10483c 186052 24786a 389282 58ac9a 80c4b2 aadacb d2ecE2 f2fbf6')"),("teal=hx('031418 06242a 0a363c 105054 18686a 24827e 389c92 5cb6a6 8accba badfd0 e6f6ee')","teal=hx('2a0e04 4a1a08 70300e 984a18 bc6828 d68840 e8a660 f4c288 fadab0 fdeed6 fffaf0')"),
 ("indig=hx('0a0a24 14143a 1e2054 2c3070 3e448c 545ca6 6e78bc 8c96d0 aeb6e2 d2d8f2 f4f6fe')","indig=hx('2a0508 480a10 6c121a 901e26 b03234 c84c48 da6c62 e89084 f2b4a8 fad6cc fff2ec')"),("mag=hx('24041c 40082e 600e42 821858 a4286e c23e84 d85e9a e884b2 f4aecc fbd6e4 fff2f8')","mag=hx('060a22 0c1438 142052 1e3070 2c448c 3e5ca6 5676be 7492d0 98b0e0 c2d2f0 ecf2fc')")):
    assert a in s;s=s.replace(a,b)
exec(compile(s,'ward','exec'))
OUT='/home/claude/px/vid/pushedair/a/';TT_='/home/claude/px/vid/pushedair/t/'
def save(n,o):pickle.dump(o,open(OUT+n+'.pkl','wb'));print('saved',OUT+n,flush=True)      # the borrowed save() writes into the other film's folder
K['grey']=hx('08060a 100c12 1a141a 261d24 342a30 46393e 5a4a4e 74625f 94807a b8a69e dcd0c8')      # young man: dark hair
K['scrub']=hx('021a14 06302a 0c4a42 14665c 208278 36a094 58bbb0 84d2c8 b2e5de dcf5f1 f8fffd')
P=[p for p in P if p[4] not in('sky','wfr','curt','crail','cab','cabl','lampf','shade','cup')]
A(BX(wx0-.02,wx1+.02,wy0-.02,wy1+.02,ZB-.06,ZB),'ochre','wall','wall')
def poseflat(sw=0.):
    D=dict(B0,neck=(2,0,-1));return D
def helmet_():
    m=O.trimesh.creation.icosphere(4) if 0 else trimesh.creation.icosphere(4);v=np.asarray(m.vertices)*np.array([.135,.150,.165]);c=np.array([-.86,FL+.135,.22]);R=rot(-20,40,75);
    vis=(np.asarray(m.vertices)[:,2]>.45)&(np.abs(np.asarray(m.vertices)[:,1])<.42);fv=vis[np.asarray(m.faces)].all(1);w=v*(1+.02*(~vis)[:,None]);T_=lambda f:trimesh.Trimesh(w@R.T+c,np.asarray(m.faces)[f],process=False)
    return [(T_(~fv),None,hx('3a2404 684006 9a640c c88a18 e8ae2c f8ca4c ffde78 ffeca8 fff6d0 fffcec ffffff'),'gloss','helm'),(T_(fv),None,K['black'],'gloss','visor')]
K['purp']=hx('0c0a24 1a1642 2c2664 403a88 5a54a8 7872c2 9892d6 b8b2e6 d4d0f2 eceafa fbfaff');K['jers']=hx('0a1226 16223e 25355a 384c78 506694 6c82ae 8c9fc6 aebcd9 ccd6e8 e6ebf4 fafbfe')
GLV=hx('0a2a30 104850 18686c 24898a 3aaaa4 5cc6bc 86dccf b0ece0 d6f7ee f0fdf9 ffffff')
P=[(p[0],p[1],K['purp'])+p[3:] if p[4]=='blk' else p for p in P]
MO=poser(LY)(np.array([[0,.7365,.098],[0,.7365,.40],[0,.86,.098]]),'h_hair');MU=(MO[1]-MO[0])/np.linalg.norm(MO[1]-MO[0]);HU=(MO[2]-MO[0])/np.linalg.norm(MO[2]-MO[0])      # mouth, straight out of the face, up the head
def swell(H,R=0.,L=0.):
    """his chest under the jersey: R trapped-air swelling on his right, L breath on his left"""
    g=H[3];q=np.array(g[1]);w=np.exp(-((q[:,1]-.42)/.13)**2)*np.clip(q[:,2]*12+.5,0,1)*(np.abs(q[:,0])<.2);s=ss_(q[:,0],-.035,.02);wr=np.exp(-((q[:,0]+.085)/.07)**2);wl=np.exp(-((q[:,0]-.085)/.07)**2)
    q[:,2]+=w*(.080*R*wr*(1-s*.8)+.022*L*wl);q[:,0]-=.020*R*w*(1-s);H[3]=(trimesh.Trimesh(poser(LY)(q,'pyj'),g[0].faces,process=False),)+g[1:2]+(K['jers'],)+g[3:];return H
MKP=hx('1a4a50 2c7078 4a969c 72b8ba 9cd4d2 c2e8e4 ddf5f0 f0fcfa ffffff ffffff ffffff');BGP=hx('280a02 481604 702806 943a08 b84e0c d86616 ee7e26 fa9840 ffb666 ffd8a0 fff2dc')
def frm(e):e=np.array(e,float);return e/np.linalg.norm(e)
def bagm(q=0.,ax=None,only=None):
    """mask on his face, valve, orange self-inflating bag squeezed by q. ax = direction of the bag"""
    ax=frm(HU*.42+np.array([.80,.34,0])) if ax is None else frm(ax);c=MO[0]+MU*.004;side=frm(np.cross(HU,MU));V=[];n=36
    for t,r in((0,.052),(.012,.055),(.022,.049),(.045,.030),(.062,.017),(.075,.016)):
        for a in np.linspace(0,2*np.pi,n,endpoint=False):V.append(c-HU*.004+MU*t+side*np.cos(a)*r*.86+HU*np.sin(a)*r*1.18)
    F=[(i*n+j,i*n+(j+1)%n,i*n+n+j) for i in range(5) for j in range(n)]+[(i*n+(j+1)%n,i*n+n+(j+1)%n,i*n+n+j) for i in range(5) for j in range(n)];mk=trimesh.Trimesh(np.array(V),np.array(F),process=False);mk.fix_normals()
    v0=c+MU*.092;val=cat(cyl(c+MU*.06,v0+MU*.014,.0165,20),cyl(v0,v0+ax*.05,.0175,20));b0=v0+ax*.05;L=.215;u=np.linspace(0,1,26);e1=frm(np.cross(ax,MU));e2=np.cross(e1,ax);R_=[]
    for t in u:
        r=.056*(1-abs(2*t-1)**3.2)**.55+.012;w=np.exp(-((t-.5)/.20)**2)*q;a=np.linspace(0,2*np.pi,40,endpoint=False);rg=1+.02*np.sin(t*40);R_.append(b0+ax*L*t+np.outer(np.cos(a)*r*rg*(1+.12*w),e1)+np.outer(np.sin(a)*r*rg*(1-.62*w),e2))
    bg=loft(R_);bg.fix_normals();tl=cat(cyl(b0+ax*(L-.004),b0+ax*(L+.03),.021,20))
    o=[(mk,None,MKP,'gloss','mask'),(val,None,K['steel'],'gloss','valve'),(bg,None,BGP,'gloss','bagb'),(tl,None,K['steel'],'gloss','tail')];return o,b0+ax*L*.5,ax
def medic(D,gl=True):
    d=doc(D)[0];return [(p[0],p[1],GLV)+p[3:] if gl and p[4]=='h_skinc' else p for p in d]
def post(d,cam,_p=post):
    nm=d['names'];d['names']=['jer' if n=='pyj' else n for n in nm];a=_p(d,cam).astype(float);d['names']=nm
    k=pick(d,'pyj');A_=d['A'];y=A_[...,1];x=A_[...,0]
    if k.any():                                           # riding jersey: plain with one yellow chest band and red piping
        v=np.clip(d['v']*.86-.04,0,.999);pl=K['jers'];b=BBt(*v.shape);base=pl[np.clip(np.floor(v*11+b*.8),0,10).astype(int)].astype(float);bd=(y>.455)&(y<.515);yl=hx('3a2404 684006 9a640c c88a18 e8ae2c f8ca4c ffde78 ffeca8 fff6d0 fffcec ffffff');c=np.where(bd[...,None],yl[np.clip(np.floor(v*11+b*.8),0,10).astype(int)],base);e=(np.abs(y-.455)<.004)|(np.abs(y-.515)<.004);c[e]=(150,34,40)
        g=(a@np.array([.3,.59,.11]));g0=(d['im'].astype(float)@np.array([.3,.59,.11]));l=np.clip(g/np.maximum(g0,8),.35,1.5)[...,None];c=c*(.35+.65*l)*np.array([1.05,.98,.95]);c[d['e']]=(16,8,20);a[k]=c[k]
    return np.clip(a,0,255).astype(np.uint8)
D0=dict(root=(.02,-.01,-1.36),rroot=(0,0,0),waist=(24,0,0),neck=(18,0,0),sc=.95,sx=.86)
CMB=dict(hook=camera(14,54,440,(.05,.28,-.60)),chest=camera(10,66,560,(-.0,.20,-.42)),wide=camera(16,27,196,(-.12,.12,-.45)),tap=camera(34,40,520,(-.04,.18,-.44)))
def drainkit():
    """tube from the side of his chest to a sealed bottle on the floor"""
    b=np.array([-.62,FL,-.22]);S=np.array([-.17,MT+.17,-.36]);t=tube(bz(S,S+[-.26,.10,.02],b+[.10,.75,.0],b+[.02,.42,0],22),.011,8)
    return [(t,None,MKP,'gloss','dtube'),(cat(cyl(b+[0,.01,0],b+[0,.34,0],.105,28)),None,hx('0c2038 143456 1e4c78 2c6898 4286b4 62a4cc 88c0de b0d8ec d4ebf6 eef8fc ffffff'),'gloss','bott'),(cat(cyl(b+[0,.34,0],b+[0,.40,0],.055,24),cyl(b+[.02,.38,0],b+[.02,.44,0],.016)),None,K['linen'],'gloss','cap')]
