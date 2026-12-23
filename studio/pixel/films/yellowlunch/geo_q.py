"""liver lifted by its front edge, so the underside, the gallbladder and the bile pipe down to the bowel are in view. HRA meshes; gallbladder and ducts modelled on the mesh landmarks"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
OUT='/home/claude/px/vid/yellowlunch/a/'
def tube(C,r,n=26,cap=True):
    C=np.array(C,float);t=np.linspace(0,1,len(C));T=np.linspace(0,1,90)
    from scipy.interpolate import CubicSpline
    P=CubicSpline(t,C)(T);R=np.interp(T,np.linspace(0,1,len(r)),r)
    if cap:R[0]*=.35;R[-1]*=.35;R[1]*=.8;R[-2]*=.8
    D=np.gradient(P,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True);a=np.cross(D,[0,0,1.]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(D,a);th=np.linspace(0,2*np.pi,n,endpoint=False)
    V=P[:,None]+R[:,None,None]*(np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None]);V=V.reshape(-1,3);F=[]
    for j in range(len(P)-1):
        for i in range(n):q,w=j*n+i,j*n+(i+1)%n;F+=[(q,w,q+n),(w,w+n,q+n)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m,P
HIL=np.array([-.034,.366,.018])
LIFT=np.radians(62)
def lift(v,n=''):
    y,z=v[:,1]-HIL[1],v[:,2]-HIL[2];o=v.copy();o[:,1]=HIL[1]+.010+y*np.cos(LIFT)+z*np.sin(LIFT);o[:,2]=HIL[2]-y*np.sin(LIFT)+z*np.cos(LIFT);return o
GBL=hx('08200e 123a16 22591e 3c7a28 5e9a34 86b848 b0d068 d4e694 f0f6c4 fcfee8 ffffff')
DUC=hx('142a0c 2a4c12 4a701c 72942a 9cb63e c4d060 e2e48c f4f2bc fdfbe0 ffffff ffffff')
SCAR=hx('2e2628 50464a 766a6e 988c8e b6acac d0c8c4 e4deda f2eeea fcfaf8 ffffff ffffff')
GREEN=hx('121808 1e2c12 2c401c 3a5024 526a30 70863e 92a456 b4c078 d2d8a2 ececd0 ffffff')
VE=P_['vein'];AR=P_['artery']
c0=np.array([-.034,.372,.022]);J=np.array([-.036,.352,.040]);AMP=np.array([-.0425,.308,.028])
O._C['cbd']=[('d',tube([c0+[0,.004,.004],(-.034,.362,.038),J,(-.034,.338,.045),(-.035,.322,.043),AMP],[.0036,.0036,.0038,.0038,.0036,.0030])[0])]
O._C['rhd']=[('d',tube([(-.066,.388,.018),(-.050,.380,.026),(-.036,.372,.030)],[.0020,.0026,.0034])[0]),('d2',tube([(.002,.392,.022),(-.016,.384,.030),(-.034,.372,.030)],[.0020,.0026,.0034])[0]),('d3',tube([(-.060,.402,.022),(-.054,.390,.024),(-.048,.380,.026)],[.0014,.0018,.0022])[0])]
O._C['cys']=[('d',tube([J,(-.044,.350,.048),(-.050,.354,.050),(-.055,.362,.050),(-.059,.370,.048)],[.0026,.0022,.0026,.0022,.0030])[0])]
O._C['gb']=[('g',tube([(-.057,.366,.049),(-.063,.378,.046),(-.070,.396,.044),(-.078,.416,.044),(-.084,.432,.046)],[.0030,.0068,.0108,.0132,.0110,.0045])[0])]
O._C['pv']=[('v',tube([(-.006,.316,.012),(-.016,.334,.022),(-.024,.352,.026),(-.028,.372,.022),(-.030,.384,.016)],[.0062,.0062,.0062,.0064,.0060])[0]),('v2',tube([(-.028,.374,.022),(-.046,.384,.018),(-.062,.392,.010)],[.0056,.0050,.0040])[0]),('v3',tube([(-.028,.374,.022),(-.010,.386,.022),(.008,.396,.016)],[.0052,.0044,.0034])[0])]
O._C['ha']=[('a',tube([(.006,.330,.034),(-.012,.342,.038),(-.024,.354,.036),(-.027,.368,.032),(-.040,.380,.026),(-.056,.386,.020)],[.0026,.0026,.0024,.0022,.0018,.0014])[0]),('a2',tube([(-.026,.362,.034),(-.016,.376,.032),(-.002,.386,.026)],[.0018,.0016,.0012])[0])]
# bowel loop brought up to the liver (Kasai) : its end sits on the gate of the liver
O._C['loop']=[('l',tube([(.050,.236,.060),(.026,.262,.070),(-.004,.288,.076),(-.026,.316,.074),(-.036,.342,.064),(-.036,.366,.046),(-.032,.380,.030)],[.0120,.0122,.0120,.0122,.0118,.0120,.0110])[0])]
LV=hx('260a0e 4a1218 6c1e20 8a302a a44434 b85640 ca6e50 dc8c6c eab092 f8dac4 ffffff')
LIV=lambda p:('liver','capsule|round|falci|caudate|porta|venosum',p,'lobe',lift)
KW=dict(w=300,h=520,ext=.300,cen=(-.036,.367,.03),yaw=0,pitch=0,aon=20)
def run(k,**q):
    K=dict(KW,**q);f=lambda L:(lambda d:dict(im=d['im'],m=d['m'],view=d['view']))(sprite(L,**K));o={}
    base=[('sbowel','duoden','gut','tube'),('pancreas','.','pancreas','lobe')]
    ves=[('pv','.','vein','smooth'),('ha','.','artery','smooth')]
    duct=[('cbd','.',DUC,'wet'),('rhd','.',DUC,'wet'),('cys','.',DUC,'wet'),('gb','.',GBL,'wet')]
    dsc=[('cbd','.',SCAR,'wet',shr),('rhd','.',SCAR,'wet',shr2),('cys','.',SCAR,'wet',shr3),('gb','.',SCAR,'wet',shrg)]
    o['ok']=f([LIV(LV)]+base+ves+duct)
    if k=='t':return o
    o['scar']=f([LIV(LV)]+base+ves+dsc);o['green']=f([LIV(GREEN)]+base+ves+dsc)
    o['kasai']=f([LIV(GREEN)]+base+ves);o['kasaiok']=f([LIV(LV)]+base+ves);o['loop']=f([('loop','.','gut','tube')])
    o['duct']=f(duct)
    pix=sprite([('gb','.',GBL,'x')],**dict(K,aon=1))['pix'];px=lambda L:[tuple(float(x) for x in pix(np.array(p))) for p in L]
    o['p']=dict(main=px([(-.034,.376,.026),(-.034,.362,.038),J,(-.034,.338,.045),(-.035,.322,.043),AMP]),R=px([(-.066,.388,.018),(-.050,.380,.026),(-.036,.372,.030)]),L=px([(.002,.392,.022),(-.016,.384,.030),(-.034,.372,.030)]),gb=px([J,(-.050,.354,.050),(-.059,.370,.048),(-.070,.396,.044),(-.080,.420,.044)]),duo=px([AMP,(-.041,.298,.03),(-.028,.288,.03),(-.008,.288,.03),(.016,.292,.03)]),loop=px([(-.032,.380,.030),(-.036,.366,.046),(-.036,.342,.064),(-.026,.316,.074),(-.004,.288,.076),(.026,.262,.070),(.050,.236,.060)]))
    return o
def _shrink(C,k):
    def g(v):
        from scipy.spatial import cKDTree
        from scipy.interpolate import CubicSpline
        P=CubicSpline(np.linspace(0,1,len(C)),np.array(C,float))(np.linspace(0,1,200));i=cKDTree(P).query(v)[1];return P[i]+(v-P[i])*(k+.10*np.sin(i/9.)[:,None])
    return g
shr=_shrink([c0+[0,.004,.004],(-.034,.362,.038),J,(-.034,.338,.045),(-.035,.322,.043),AMP],.42)
def shr2(v):return v
shr3=_shrink([J,(-.044,.350,.048),(-.050,.354,.050),(-.055,.362,.050),(-.059,.370,.048)],.5)
shrg=_shrink([(-.057,.366,.049),(-.063,.378,.046),(-.070,.396,.044),(-.078,.416,.044),(-.084,.432,.046)],.42)
if __name__=='__main__':
    if sys.argv[1]=='t':
        a=run('t')['ok'];b=run('t',ext=.13,cen=(-.036,.350,.03))['ok'];show([a,b],'/home/claude/px/vid/yellowlunch/t/lv.png',k=2)
    else:
        o=dict(far=run(''),near=run('',ext=.130,cen=(-.036,.350,.03),aol=.015));pickle.dump(o,open(OUT+'liver.pkl','wb'))
        for n in('far','near'):show([o[n][k] for k in('ok','scar','green','kasai','loop')],f'/home/claude/px/vid/yellowlunch/t/lv_{n}.png',k=1)
