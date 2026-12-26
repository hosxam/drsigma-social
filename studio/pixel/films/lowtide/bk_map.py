"""the woman as a lamp-lit x-ray map from above (clothed outline): leg veins, big vein, heart place"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lowtide')
from bk_bed import *
P=dict(PRE,root=(0,.04,-.06),rroot=(-90,0,0),waist=(4,0,0),neck=(6,0,0),hipL=(0,0,-4),hipR=(0,0,4),shL=(0,0,-20),shR=(0,0,20),elL=(-10,0,0),elR=(-10,0,0));P=dict(P,**{k:v for k,v in dict(rroot=(0,0,0),root=(0,0,0)).items()})
CM=camera(0,0,255,(0,-.02,0))
if __name__=='__main__':
    L=lady(P)+[pose('foot2',dict(P),E_['gown'],'x','foot')] if 'foot2' in RAW else lady(P)
    d=render(L,CM,aon=12,aol=.3,edge=.03);f=poser(P);v=d['v'];m=d['m'];pal=hx('061a34 0a2a4c 103e66 1a5680 2a729a 4492b2 72b6c8 aadada')
    n=1-np.clip(d['N'][...,2],0,1);g=np.clip(.16+.14*v+.62*n**1.4,0,.99);im=np.zeros(m.shape+(3,));bb=np.tile(B8,(66,38))[:520,:300];im[m]=pal[np.clip(np.floor(g*8+bb*.8),0,7).astype(int)][m];nm=np.array(d['names']+['']);q=nm[d['pid']]
    ed=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[ed]=(150,232,232);im[d['e']&~ed]=(12,36,66)
    pr=lambda pts,n:proj(CM,f(np.array(pts,float),n))[:,:2]
    leg={}
    for s,k in((1,'L'),(-1,'R')):
        leg[k]=pr([(s*.150,-.80,0),(s*.148,-.66,0),(s*.146,-.52,0),(s*.142,-.40,0),(s*.128,-.24,0),(s*.108,-.10,0),(s*.080,.02,0),(s*.045,.095,0)],'h_trou');leg[k+'2']=pr([(s*.185,-.72,0),(s*.186,-.56,0),(s*.176,-.42,0),(s*.160,-.26,0),(s*.126,-.08,0),(s*.080,.02,0)],'h_trou')
    c=pr([(0,.135,0),(-.014,.17,0),(-.018,.25,0),(-.018,.34,0),(-.014,.42,0),(-.004,.47,0)],'b_tee');o=dict(im=im.astype(np.uint8),m=m,leg=leg,ivc=c,bel=pr([(0,.19,0)],'b_tee')[0])
    pickle.dump(o,open(A_+'map.pkl','wb'));a=o['im'].copy();a[~m]=(8,16,40)
    for k in leg:cv2.polylines(a,[leg[k].astype(np.int32)],False,(230,60,80),4)
    cv2.polylines(a,[c.astype(np.int32)],False,(90,120,240),7);cv2.imwrite(HERE+'t/map.png',cv2.resize(a[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
