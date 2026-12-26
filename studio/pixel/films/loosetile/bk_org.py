"""insides: whole womb with the placenta high on its side wall (middle lifts, edges hold), the real placenta model, the baby"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loosetile')
import time;t0=time.time();HERE='/home/claude/px/vid/loosetile/';A_=HERE+'a/'
import womb as WB
from womb import *
import pickle
WB.WATR=hx('7c4018 9c5a20 b87428 d49434 e8b048 f4c868 fcdc8c fff0c0')
src=open(HERE+'womb.py').read()
src=src.replace("else:s0,s1,T=-Lh+8,-Lh+168,33.;sp=np.where(s>0,s-2*Lh,s);s0,s1=-Lh-42,-Lh+118","else:s0,s1,T=-Lh+34,-Lh+196,36.;sp=s")
a=src.index("        lf=np.clip(((s0+66)");b=src.index(";t=pthick(sp,s0,s1,T);dd=d-lf");src=src[:a]+"        qq=(sp-(s0+s1)/2)/((s1-s0)/2);lf=lift*np.clip(1-(qq/.80)**2,0,1)**1.5"+src[b:]
src=src.replace("gap=ins&(d<lf*np.sqrt(np.clip((sp-s0+2)/15,0,1)))&(sp>s0-2)&(sp<s1)&(lf>1.2)","gap=ins&(d<lf)&(sp>s0)&(sp<s1)&(lf>.8)").replace("4a0410 780a18 a81420 d02c2c ee5a48","24020a 3e0410 5a0816 780e1c 9a1c26")
src=src.replace("WATR=hx('180612 2c0a14 480f16 6a1c16 8e3216 b25018 d07a24 e8a840 f8d47c')","WATR=hx('7c4018 9c5a20 b87428 d49434 e8b048 f4c868 fcdc8c fff0c0')")
g={'__name__':'w2'};exec(src,g);womb=g['womb']
if __name__=='__main__':
    q='q' in sys.argv;W_=sys.argv[1:];
    if 'womb' in W_:
        o=[]
        for L in((0,22) if q else np.linspace(0,24,9)):
            r=womb(low=False,lift=float(L));k={x:r[x] for x in('back','wall','pl','gap','gapim','os')};k['plm']=r['plm'];o.append(k)
            if L==0:
                m=r['plm'];ys,xs=np.nonzero(m);k['c']=(xs.mean(),ys.mean());print(k['c'],xs.min(),xs.max(),ys.min(),ys.max(),r['os'])
        print(time.time()-t0,flush=True);f=fetus(0,0,46,158,232,rz=8);F=[f]+([] if q else [fetus(0,1,46,158,232,rz=8),fetus(.6,.5,46,158,232,rz=8)])
        pickle.dump(dict(w=o,f=F),open(A_+'womb.pkl','wb'));R=[]
        for k in(o[0],o[-1]):
            im=g['bgr']();lay=g['lay'];lay(im,k['back']);im[f['m']]=f['im'][f['m']];lay(im,k['pl']);im[k['gap']]=k['gapim'][k['gap']];lay(im,k['wall']);R.append(im)
        cv2.imwrite(HERE+'t/womb.png',np.concatenate(R,1)[...,::-1])
    if 'pla' in W_:
        sys.path.insert(0,'/home/claude/px/mesh');import organ as OG;P=hx
        LL=[('placenta','basal',P('2a0412 4a0a1e 741830 a02c40 c44c50 e07866 f4a688 fcd0b0 ffecd8 ffffff'),'lobe'),('placenta','chorionic',P('3a1420 5e2434 8a3c4a b45c60 d4847c eaaa98 f8ceb6 ffe8d2 ffffff ffffff'),'wet'),('placenta','placenta_vessels',P('0a1c4a 143070 244c9c 3e70c4 6494e0 94b8f0 c2d8fa e8f2ff ffffff ffffff'),'wet'),('placenta','umbilical_cord',P('4a2438 7a4a62 a87488 cca0a4 e6c6bc f6e2d2 fffaf0'),'wet'),('placenta','umbilical_vein|umbilical_art',P('0a1c4a 143070 244c9c 3e70c4 6494e0 94b8f0'),'wet')]
        o=[OG.sprite(LL,300,340,ext=.25,cen=(-.02,.20,.16),yaw=y,pitch=p,aon=5 if q else 18) for y,p in((0,-6),(-52,-4))];os.chdir('/home/claude/px');pickle.dump([(d['im'],d['m']) for d in o],open(A_+'pla.pkl','wb'));R=[]
        for d in o:im=np.full((340,300,3),(120,60,60),np.uint8);im[d['m']]=d['im'][d['m']];R.append(im)
        cv2.imwrite(HERE+'t/pla.png',np.concatenate(R,1)[...,::-1])
    print(time.time()-t0)
