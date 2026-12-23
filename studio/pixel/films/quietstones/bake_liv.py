"""liver (HRA mesh) seen a little from below, duodenum and pancreas (HRA), gallbladder and ducts built as meshes on the liver's own landmarks (the atlas has no gallbladder part)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietstones')
from geo_liv import *
Q='/home/claude/px/vid/quietstones/'
LV=hx('1e060c 3c0e16 5c181e 7e2624 a03a30 bc5440 d0705a e09278 eeb89c fadcc8 ffffff')
AX=[(-.0790,.2700,.0560),(-.0775,.2840,.0545),(-.0740,.3000,.0520),(-.0690,.3160,.0490),(-.0625,.3310,.0450),(-.0560,.3420,.0410)]
AR_=[.0105,.0163,.0172,.0152,.0108,.0058]
CY=[(-.0560,.3420,.0410),(-.0515,.3490,.0400),(-.0465,.3525,.0400),(-.0415,.3500,.0410),(-.0380,.3430,.0420),(-.0355,.3360,.0420)]
JN=CY[-1]
CB=[(-.0330,.3720,.0300),(-.0335,.3600,.0380),(-.0350,.3480,.0415),JN,(-.0350,.3220,.0410),(-.0360,.3080,.0380),(-.0420,.2960,.0330)]
def rprof(n=90):
    t=np.linspace(0,1,n);r=np.interp(t,np.linspace(0,1,6),[.0165,.0172,.0172,.0150,.0108,.0056]);e=np.clip(t/.21,0,1);return np.convolve(np.pad(r,4,'edge'),np.ones(9)/9,'valid')*np.sqrt(np.clip(1-(1-e)**2,.0004,1))
O._C['gb']=[('g',tube(AX,rprof(),n=40,cap=False)[0])]
O._C['cys']=[('d',tube(CY,[.0040,.0026,.0030,.0025,.0028,.0026])[0])]
O._C['cbd']=[('d',tube(CB,[.0036,.0036,.0037,.0038,.0038,.0036,.0030])[0])]
O._C['rhd']=[('d',tube([(-.060,.386,.022),(-.048,.380,.026),(-.034,.370,.031)],[.0018,.0024,.0032])[0]),('d2',tube([(-.004,.388,.026),(-.018,.380,.030),(-.032,.370,.031)],[.0018,.0024,.0032])[0])]
O._C['ha']=[('a',tube([(.006,.330,.030),(-.012,.342,.034),(-.022,.354,.034),(-.026,.368,.030),(-.040,.378,.024)],[.0026,.0026,.0024,.0022,.0016])[0])]
O._C['pv']=[('v',tube([(-.006,.316,.012),(-.016,.334,.020),(-.022,.352,.024),(-.026,.372,.020),(-.030,.384,.014)],[.0060]*5)[0])]
LIV_=('liver','capsule|round|falci|caudate|porta|bare|quadrate',LV,'lobe')
BASE=[LIV_,('sbowel','duoden','gut','tube'),('pancreas','.','pancreas','lobe'),('pv','.','vein','smooth'),('ha','.','artery','smooth'),('cbd','.',DUC,'wet'),('rhd','.',DUC,'wet')]
GB_=[('gb','.',GBL,'wet')];CY_=[('cys','.',DUC,'wet')]
FAR=dict(w=300,h=520,ext=.30,cen=(-.040,.345,.03),yaw=0,pitch=-25,aon=20)
NEAR=dict(FAR,ext=.148,cen=(-.0600,.3045,.045),aol=.016)
f=lambda L,K:(lambda d:dict(im=d['im'],m=d['m'],view=d['view']))(sprite(L,**K))
if __name__=='__main__':
    o={}
    for n,K in(('far',FAR),('near',NEAR)):
        q=dict(full=f(BASE+CY_+GB_,K),nogb=f(BASE,K));q['nocy']=q['nogb'];q['gb']=f(CY_+GB_,K);q['liv']=f([LIV_],K);pix=sprite(GB_,**dict(K,aon=1))['pix']
        px=lambda L:[tuple(float(x) for x in pix(np.array(p,float))) for p in L];q['p']=dict(ax=px(AX),cy=px(CY),cb=px(CB),r=(rprof()*520/K['ext']).tolist(),s=520/K['ext'])
        o[n]=q;print(n,{k:np.round(v,0).tolist() for k,v in q['p'].items() if k!='r'})
    pickle.dump(o,open(Q+'a/liv.pkl','wb'));show([o['far']['full'],o['far']['nogb'],o['near']['full'],o['near']['nogb']],Q+'t/liv.png',k=1)
