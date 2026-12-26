"""her hand: the violet bumps sit ON the joints (knuckle, middle, end), never between; grip hand; red kettle"""
import sys;sys.path.insert(0,'/home/claude/px/vid/kettleclock')
import hands as HD,inspect
s=inspect.getsource(HD.shotd);a='    ht=np.where(M,fine';assert a in s
s=s.replace(a,'    pap=papules(p0,M,dors)*(nail==0) if PAP else np.zeros((h,w));wri=wri*(1-.75*np.clip(pap,0,1))\n'+a,1).replace('+bmp-','+bmp+pap*.034-',1).replace("return dict(v=","return dict(pap=pap.astype(np.float32),v=",1)
def papules(p0,M,dors):
    import numpy as np
    from hands import FJ,fax,vn
    o=np.zeros(M.shape);r=np.random.default_rng(5);nz=vn(p0,26,4)
    for f in(2,3,4,5):
        for j,(R,am) in enumerate(((.066,1.),(.052,.95),(.036,.8))):
            d,dd,sx=fax(f,j if j else 1);x=p0-FJ[f][j]
            if j==0:d,dd,sx=fax(f,0)
            al=x@d;e=x@sx;up=x@dd;sc=.84 if f==5 else 1.
            for a0,e0,k in((.0,.0,1.),(r.uniform(-.8,-.5),r.uniform(-.6,.6),.52),(r.uniform(.5,.8),r.uniform(-.6,.6),.46)):
                q=np.hypot(al-a0*R*sc,e-e0*R*sc)/(R*k*sc)*(1+.10*nz);o=np.maximum(o,am*np.clip((1.12-q)/.34,0,1)*(up>.0)*M)
    return o*np.clip(dors*2.2,0,1)
HD.papules=papules;exec(s,HD.__dict__);HD.PAP=True
import bk_hand0 as K
from bk_hand0 import *
O_='/home/claude/px/vid/heavykettle/'
K.SLV['ra']=K.SLV['oa']=hx('060e2a 0c1a46 142a66 1e3e8a 2c56aa 4272c4 6090d8 86aee6 b0ccf2 daE8fa')
SKN=HD.P_RA*.86+np.array([255,226,196])*.14;PV=hx('1e0826 380f42 521e5c 6c3076 844690 9a5ea4 b07cb8 c8a0cc e0c6e2 f6eaf6')
def paint(o,kind,vi=1.):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=SKN[ix];p=o['pap']
    im=np.where((p*2.2+bb*.55>.42)[...,None],im*.55+PV[ix]*.45,im);im=np.where((p*2.+bb*.3>.95)[...,None],PV[np.clip(ix-1,0,7)],im)
    k=o['nail']>0;im[k]=np.clip(im[k]*.72+np.array([255,224,214])*.28,0,255);im[o['ne']]=im[o['ne']]*.72;im[o['e']]=(30,10,18);return np.clip(im,0,255).astype(np.uint8)
def one(R,c,ext,w,h,aon,kind=None,**kw):
    o=HD.shotd(None,R,c,ext,w,h,aon,**kw);im=paint(o,None);sl=K.sleeve('ra',R,c,ext,w,h,1,cut=kw.pop('cut',-.42),**kw);im[sl[1]]=sl[0][sl[1]];return dict(im=im,m=o['m']|sl[1],jp=o['jp'])
if __name__=='__main__':
    A=5 if 'test' in sys.argv else 16;o={}
    if 'k' not in sys.argv:
        R=CAMA(.24,.40);kw=pz(.16,'ra');o['B']=one(R,wr+u*.52+lat*.08,2.75,300,520,A,**kw);o['C']=one(CAMA(.10,.30),(FJ[3][0]+FJ[3][1])/2+u*.02+lat*.03,1.42,300,520,A,**kw)
    HD.PAP=False;R=Rv(-u+lat*.28,D_+lat*.25-u*.25);kw=dict(curl=FC,spr=SF,op=tuple(X1[3:]),flex=-6);o['grip']=one(R,wr+u*.30,2.6,260,300,A,**kw)
    import bk_prop as Q;Q.ENM=hx('2a0408 4c0a10 78121a a81e24 cc3230 e4524a f27c6c faa898 fdd2c6 ffffff');o['kettle']=Q.kettle(False)
    AMB=hx('3a1404 66280a 984412 c4681e e08c34 f2ae58 fccc84 fee4b4 fff4dc ffffff');CAPW=hx('5a6078 7c849c a0a8bc c0c8d4 dce2ea eef2f6 ffffff ffffff')
    for n,col in(('bot1',AMB),('bot2',hx('04222a 0a3e48 14606a 228490 3ca4ac 64c0c4 94d8d8 c2ecea e4f8f6 ffffff'))):
        b=Q.lathe([(0,-1.),(.56,-1.),(.62,-.94),(.62,.42),(.56,.56),(.44,.62),(.44,.70),(0,.70)]);cp=Q.lathe([(0,.62),(.52,.62),(.54,.66),(.54,.98),(.50,1.03),(0,1.03)]);lb=Q.lathe([(.60,-.62),(.632,-.62),(.632,.26),(.60,.26)],k=1)
        o[n]=Q.rend([(b,col,.6),(cp,CAPW,.25),(lb,CAPW,.05)],Q.nview_(0,12),(0,0,0),2.5,150,230)[:2]
    f=O_+'a/hand%s.pkl'%('_t' if A==5 else '');pickle.dump(o,open(f,'wb'));L=[]
    for k,q in o.items():
        im,m=(q['im'],q['m']) if isinstance(q,dict) else q[:2];z=np.full((520,im.shape[1],3),(60,80,96),np.uint8);z[:im.shape[0]][m]=im[m];L.append(z)
    cv2.imwrite(O_+'t/hand.png',np.concatenate(L,1)[...,::-1]);print(time.time()-t0)
