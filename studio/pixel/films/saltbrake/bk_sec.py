"""his head and neck in true midline section (floorhole engine), male outline, with a mask of the pons"""
import sys,pickle,numpy as np,cv2
s=open('/home/claude/px/vid/floorhole/sect.py').read().split("if __name__=='__main__'")[0]
i=s.index("q=sprite([(P+'skinp.glb'");j=s.index("\n",i)
s=s[:i]+"q=sprite([('skinm','.','skin','skin')],aon=10,aol=.06,edge=.012,**W2)"+s[j:]
s=s.replace("im[sk]=a[sk];","").replace("0e1a2a 14283c 1c3850 284c66 38647e 4e7f98 6e9db4 98bfd0","1c1030 2a1a46 3c285e 523a78 6a5092 866cac a68ec6 ccb8e0").replace("050c12 08141c 0c1e28 122a36 1a3846","0c0618 140a24 1e1032 2a1842 3a2456").replace("(110,170,190)","(190,150,226)")
exec(s)
O_='/home/claude/px/vid/saltbrake/'
def go(S,z0,yt,w=300,h=520):
    d=build(S,z0,yt,w,h);im=d['im'].copy();fl=d['fl']
    a=rmp(np.clip(.45+.10*smn(h,w,9*S/1350,5),0,.99),hx('0e2c54 1a4678 28669c 4a90be 86bedc'),.8);im[fl]=a[fl]
    for m,b in((d['tail'],d['tim']),(d['cord'],d['cim']),(d['bm'],d['bim'])):im[m]=b[m]
    p=sprite([('brain',r'(?i)^(?!.*(_L$|ventric|aqueduct|canal|cerebell|white|deep|medulla|midbrain)).*(pons|pontine)','nerve','x')],w=w,h=h,ext=h/S,cen=(0,yt-h/S/2,z0+w/S/2),yaw=90,pitch=0,aon=1);print(p['names'])
    pm=p['m']&d['bm'];ys,xs=np.nonzero(pm);print('pons',xs.min(),xs.max(),ys.min(),ys.max(),pm.sum())
    return dict(im=im,pons=pm,c=(float(xs.mean()),float(ys.mean())),S=S,z0=z0,yt=yt,cord=d['cord'])
o=dict(wide=go(1120.,-.128,.945),close=go(3000.,-.052,.880));pickle.dump(o,open(O_+'a/sec.pkl','wb'))
r=[]
for k in o:
    a=o[k]['im'].copy();b=a.copy();e=o[k]['pons'];b[e]=(b[e]*.5+np.array([120,20,20])).astype(np.uint8);r+=[a,b]
cv2.imwrite(O_+'t/sec.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
