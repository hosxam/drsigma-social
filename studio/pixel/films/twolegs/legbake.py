"""two men's lower legs, seen from the front and inner side, trousers rolled below the knee"""
from reuse import *
import pickle,numpy as np,time
B=use('bones',sd='lib/')
if not os.path.exists(ME+'a/bones.pkl'):pickle.dump(dict(foot=B.foot()),open(ME+'a/bones.pkl','wb'))
G0=use('leg0')
L=use('legs',("if i==CUF_:t=c&","if i==BDG:t=c&(np.abs(f-.52)<.10);pid[t]=SOS\n        if i==CUF_:t=c&"))
from legs import *
U=L.U;_v=L._v;sw=L.sw;ARM_=175;SW_=.25
PAL[BDG]=hx('3c4668 66749a 929fc0 bcc6de dde3f0 f2f5fb ffffff');PAL[SOS]=hx('0c1a5a 1a3490 2c56c8 4c80e8 88b0f8 c4dcff ffffff')
MAT[ARM_]=('2a0408 5a0a12 941820 c82c2c e85040 fa8468 ffc0a4 ffffff',.004,.5);PAL[ARM_]=hx(MAT[ARM_][0]);PAL[NAIL]=hx('6a3428 9c6050 c88c78 e6b8a4 f6d8c8 fff0e6')
one=dict(TRO='04201c 0a3a30 125846 1e7a5c 389c74 62bc92 9cdab6 d8f6e2',HEM='0a3a30 125846 1e7a5c 389c74 62bc92 9cdab6 c8f0d8 f0fff6',SK='30150e 502416 743a22 985634 b8724a d09066 e4ae86 f2caa6 fbe2c6',NAIL='6a3428 9c6050 c88c78 e6b8a4 f6d8c8 fff0e6')
two=dict(TRO='140c30 241a54 382c7c 5044a4 6e64c4 968ede c2bcf0 eae6ff',HEM='241a54 382c7c 5044a4 6e64c4 968ede bab4ee dcd8fa ffffff',SK='140808 28110d 3e1c14 57291b 723a26 8c5036 a86c4c c69070 e2bc9c',NAIL='4a2420 7a4a3e a8786a cca294 e4c6b8 f6e4da')
ID=dict(TRO=TRO,HEM=HEM,SK=SK,NAIL=NAIL);_col=L.color;LAST=[None]
def color2(pid,v,P):LAST[0]=(pid.copy(),v.copy());return _col(pid,v,P)
L.color=color2
CAMS['T']=(rot(43,8),np.array([.232,-.668,.050])*U,58,150,430)
CAMS['F']=(rot(50,24),np.array([.236,-.838,.090])*U,150,300,520)
def sh(cam,fs,aon=14):
    """same picture for both men: (im1, im2, mask, maps)"""
    d=L.shot(cam,fs,aon);pid,v=LAST[0];r={};pid[(d['part']==10)&(pid==NAIL)]=SKA
    for n,pp in((1,one),(2,two)):
        Q=PAL.copy() if hasattr(PAL,'copy') else dict(PAL)
        for k,c in pp.items():Q[ID[k]]=hx(c)
        r[n]=_col(pid,v,Q)
    return dict(im=r[1],im2=r[2],m=d['m'],nz=d['nz'],br=d['br'],ul=d['ul'],dr=d['dr'],toe=d['toe'])
_mp=L.maps
def maps2(A,m):
    o=_mp(A,m);p=A[...,:3].astype(float)/U;w=-p[...,1]+p[...,2];o['toe']=(np.clip(ss(w,.90,1.03),0,1)*m*255).astype(np.uint8);return o
L.maps=maps2
# arteries: down behind the ankle bone, and down the front to the top of the foot and the toes
def rad(P,dips,r=.0044):
    s=np.linspace(0,1,len(P));k=1-sum(a*np.exp(-((s-c)/w)**2) for c,w,a in dips);return r*np.clip(k,.22,1)
PTA=path([(.180,-.36,.004),(.196,-.45,.0),(.214,-.55,-.010),(.226,-.66,-.012),(.226,-.76,-.012),(.2160,-.818,-.012),(.2140,-.848,.012),(.226,-.868,.070),(.236,-.874,.130)],110)
ATA=path([(.186,-.37,.010),(.212,-.45,.030),(.228,-.56,.036),(.236,-.68,.036),(.234,-.78,.036),(.230,-.822,.056),(.223,-.838,.090),(.220,-.852,.125),(.216,-.862,.160),(.212,-.866,.190)],110)
def arts(S,k=1.):
    for P,d in((PTA,((.30,.05,.6),(.52,.04,.72),(.74,.05,.6))),(ATA,((.24,.04,.62),(.45,.06,.74),(.66,.04,.6)))):
        r=rad(P,d) if k else rad(P,());S.tube(P*U*fl_,r*U,ARM_,k=12)
vsk=lambda S:veins(S)
tr=lambda S:trouser(S,-.470,top=-.14)
_lo=_v[:,1]<-.440
sk=lambda k:(lambda S:add(S,sw(k),LF[_lo[LF].all(1)],LA,9))
skf=lambda k:(lambda S:add(S,sw(k),LF,LA,9))
def sv(n,o):pickle.dump(o,open(ME+f'a/{n}.pkl','wb'));print(n,round(time.time()-T0),flush=True)
T0=time.time();N_=14
def go(w,aon=N_):
    if 'T' in w:
        o=dict(leg=sh('T',[sk(SW_),tr],aon),sil=sh('T',[skf(SW_)],2),inv=sh('T',[lambda S:(bonesS(S),veins(S))],aon),ina=sh('T',[lambda S:(bonesS(S),arts(S))],aon),inb=sh('T',[lambda S:(bonesS(S),arts(S),veins(S))],aon))
        o['wrap']=[sh('T',[sk(SW_),tr,lambda S,t=t:wrap(S,sw(SW_),t,.09,BDG,-.490)],aon) for t in WT];o['cuff']=[sh('T',[sk(SW_),tr,lambda S,k=k:cuffband(S,sw(SW_),k)],aon) for k in(0,.5,1)];sv('T',o)
    if 'M' in w:sv('M',dict(leg=[sh('M',[sk(k)],aon) for k in(0,.35,.7,1.05)],sil=sh('M',[sk(.25)],2),inv=sh('M',[lambda S:(bonesS(S),veins(S))],aon),ina=sh('M',[lambda S:(bonesS(S),arts(S))],aon)))
    if 'P' in w:sv('P',[press(o,aon) for o in(1.3,.5,0,-.05)])
    if 'F' in w:sv('F',dict(leg=sh('F',[sk(.1)],aon),wrap=sh('F',[sk(.1),lambda S:wrap(S,sw(.1),99,.09,BDG,-.490)],aon),sil=sh('F',[sk(.1)],2),ina=sh('F',[lambda S:(bonesS(S),arts(S))],aon)))
PTS=lambda:{c:{n:prj(c,q) for n,q in dict(DEEP=DEEP,SKV=SKV,PTA=PTA,ATA=ATA).items()} for c in 'TMF'}
WT=np.r_[np.linspace(.5,3.4,6),np.linspace(4.2,9.0,8)]
P_DP=dict(dr=(-.45,-.62,-.62),la=(-.70,-.50,-.35),dor=(-.10,.72,.68),sd='R',curl=(20,14,58,66,70))
def press(off,aon=N_,cam='F',**k):
    q=dict(P_DP);q.update(k);p=np.array(k.pop('p',(.236,-.83,.075)));q=dict(P_DP);q.update(k);c=CAMS[cam]
    return sh(cam,[sk(.1),lambda S:G0.hand(S,c[:3],p,sw(.1),off,**q)],aon)
def pj(cam,P):return prj(cam,P)
if __name__=='__main__':
    if sys.argv[1]=='test':
        r=[]
        for cam,fs in(('T',[sk(SW_),tr]),('T',[sk(SW_),tr,lambda S:wrap(S,sw(SW_),3.4,.09,BDG,-.490)]),('T',[sk(SW_),tr,lambda S:wrap(S,sw(SW_),99,.09,BDG,-.490)]),('T',[lambda S:(bonesS(S),arts(S))]),('T',[lambda S:(bonesS(S),veins(S))]),('F',[sk(.1)]),('F',[lambda S:(bonesS(S),arts(S))])):
            d=sh(cam,fs,4);a=np.where(d['m'][...,None],d['im'],(40,60,110)).astype(np.uint8);b=np.where(d['m'][...,None],d['im2'],(110,30,50)).astype(np.uint8);a[d['ul']<1]=(250,200,180);r.append(np.pad(a,((0,520-a.shape[0]),(0,2),(0,0))))
            if len(r)==1:r.append(np.pad(b[:,::-1],((0,520-a.shape[0]),(0,2),(0,0))))
        cv2.imwrite(ME+'a/p.png',np.concatenate(r,1)[...,::-1]);print(SMAX,time.time()-T0)
    elif sys.argv[1]=='hand':
        r=[]
        for k in(dict(),dict(p=(.232,-.83,.095)),dict(p=(.244,-.83,.070),dr=(-.60,-.55,-.55))):
            d=press(0,4,**k);a=np.where(d['m'][...,None],d['im'],(40,60,110)).astype(np.uint8);r.append(a)
        cv2.imwrite(ME+'a/p.png',np.concatenate(r,1)[...,::-1])
    elif sys.argv[1]=='pts':sv('pts',PTS())
    else:go(sys.argv[2:],int(sys.argv[1]))
