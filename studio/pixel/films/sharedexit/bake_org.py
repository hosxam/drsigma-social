"""the real organs (HRA meshes, one body frame): liver, duodenum, pancreas; gallbladder and pipes modelled on the mesh landmarks. bile = lime, pancreas juice = aqua"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sharedexit')
exec(open('/home/claude/px/vid/sharedexit/lp_geo_q.py').read().split("HIL=np")[0])
Q='/home/claude/px/vid/sharedexit/'
LV=hx('1c0610 380e1c 5a1826 7c2430 9c343a bc4c48 d66c5c ea9478 f6bea0 fce0cc ffffff')
LVG=hx('04101c 081e30 0e3048 164460 205a78 30748e 4890a4 6cacba 98c8d0 c8e4e6 f0fafa')
DUO=hx('3a0a2a 5c143e 82244e a63a60 c65876 de7c8c f0a2a6 fac4c0 fee0d8 fff2ec ffffff')
PAN=hx('4a1c0c 74300f 9c4c1a c06e2e da9048 eeb06a f8cc92 fee2ba fff2da fffaf0 ffffff')
HOT=hx('3a040c 640a14 921420 bc2426 da4030 f2643e fc8c5c ffb488 ffd6b4 fff0e0 ffffff')
BIL=hx('0c2008 1a3c0c 2e600e 4a8814 6eae1e 98cc32 c0e254 e0f28c f4fcc8 ffffff ffffff')
JUI=hx('04222e 083e4e 0e6072 168696 24acb4 48ccca 80e4dc bcf6ec ecfffa ffffff ffffff')
AMP=(-.0350,.3108,.0520)
CB=[(-.0330,.3720,.0300),(-.0335,.3600,.0400),(-.0345,.3480,.0480),(-.0320,.3360,.0530),(-.0300,.3240,.0545),AMP]
AX=[(-.0790,.2700,.0560),(-.0775,.2840,.0545),(-.0740,.3000,.0520),(-.0690,.3160,.0490),(-.0625,.3310,.0450),(-.0560,.3420,.0410)]
CY=[(-.0560,.3420,.0410),(-.0515,.3490,.0420),(-.0465,.3525,.0440),(-.0415,.3500,.0460),(-.0375,.3440,.0480),(-.0335,.3370,.0525)]
PDC=[(.0720,.3650,.012),(.0580,.3636,.018),(.0400,.3595,.034),(.0200,.3530,.054),(.0020,.3440,.060),(-.0130,.3300,.060),(-.0250,.3180,.057),AMP]
def rprof(n=90):
    t=np.linspace(0,1,n);r=np.interp(t,np.linspace(0,1,6),[.0165,.0172,.0172,.0150,.0108,.0056]);e=np.clip(t/.21,0,1);return np.convolve(np.pad(r,4,'edge'),np.ones(9)/9,'valid')*np.sqrt(np.clip(1-(1-e)**2,.0004,1))
O._C['cb']=[('c',trimesh.util.concatenate([tube(CB,[.0034,.0036,.0038,.0038,.0036,.0028],cap=False)[0],tube(CY,[.0040,.0026,.0030,.0025,.0028,.0026])[0],tube([(-.066,.388,.018),(-.050,.380,.026),(-.036,.372,.030)],[.0020,.0026,.0034])[0],tube([(.002,.392,.022),(-.016,.384,.030),(-.034,.372,.030)],[.0020,.0026,.0034])[0]]))]
O._C['gbx']=[('g',tube(AX,rprof(),n=40,cap=False)[0])]
br=[tube([p,(np.array(p)+np.array(q))/2+[.001,0,.001],q],[.0017,.0013,.0008])[0] for p,q in (((.056,.3632,.020),(.051,.3710,.018)),((.044,.3605,.030),(.049,.3520,.030)),((.030,.3565,.044),(.025,.3640,.044)),((.014,.3505,.057),(.020,.3420,.052)),((-.004,.3400,.061),(-.007,.3500,.058)),((-.014,.3290,.061),(-.008,.3200,.056)))]
O._C['pd']=[('p',trimesh.util.concatenate([tube(PDC,[.0012,.0016,.0020,.0023,.0025,.0026,.0027,.0024])[0]]+br))]
LIV=lambda p:('liver','capsule|round|falci|caudate|porta|bare|quadrate|lobe',p,'lobe')
FAR=dict(w=300,h=520,ext=.36,cen=(-.018,.345,.03),yaw=0,pitch=-10,aon=16);NEAR=dict(w=300,h=520,ext=.235,cen=(.0145,.330,.03),yaw=0,pitch=-6,aon=16,aol=.02)
BODY=dict(w=300,h=520,ext=.75,cen=(0,.545,0),yaw=0,pitch=-6,aon=12)
f=lambda L,K,**k:(lambda d:dict(im=d['im'],m=d['m'],view=d['view']))(sprite(L,**K,**k))
def swell(v,n):
    if 'pancrea' in n:c=np.array([.012,.345,.02]);return c+(v-c)*np.array([1.04,1.16,1.25])
    return v
if __name__=='__main__':
    D=[('sbowel','duodenum|sphinct',DUO,'tube')];P=[('pancreas','.',PAN,'lobe')];o={}
    if len(sys.argv)>1:
        show([f([LIV(LV)]+D+P+[('cb','.',BIL,'wet'),('gbx','.',BIL,'wet'),('pd','.',JUI,'wet')],K) for K in(FAR,)]+[f(D+P+[('cb','.',BIL,'wet'),('gbx','.',BIL,'wet'),('pd','.',JUI,'wet')],NEAR),f(D+[('pancreas','.',HOT,'lobe')],NEAR,deform=swell)],Q+'t/org.png',k=2);sys.exit()
    for n,K in(('far',FAR),('near',NEAR),('body',BODY)):
        q=dict(liv=f([LIV(LV)],K,gain=.90),livg=f([LIV(LVG)],K),org=f(D+P,K),hot=f(D+[('pancreas','.',HOT,'lobe')],K,deform=swell),cb=f([('cb','.',BIL,'wet')],K),gb=f([('gbx','.',BIL,'wet')],K),pd=f([('pd','.',JUI,'wet')],K),pan=f(P,K)['m'])
        pix=sprite([('cb','.',BIL,'x')],**dict(K,aon=1))['pix'];px=lambda L:[tuple(float(x) for x in pix(np.array(p,float))) for p in L]
        q['p']=dict(cb=px(CB),cy=px(CY),ax=px(AX),pd=px(PDC));o[n]=q;print(n,np.round(q['p']['cb']).tolist(),flush=True)
    pickle.dump(o,open(Q+'a/org.pkl','wb'))
