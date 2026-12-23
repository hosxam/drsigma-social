import sys;sys.path.insert(0,'/home/claude/px/mesh')
src=open('/home/claude/px/vid/yellowlunch/lp_bakeman.py').read().split('MEN=dict(')[0];exec(src)
def bake(tag,sk,ha,sh,kinds,coat=False):
    LY=[('skinm','.',sk,'skin'),('hair','.','bone','smooth')]
    for n,kw in(('bust',dict(w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0)),('head',dict(w=420,h=520,ext=520/1350,cen=(0,.80,0.),yaw=0,pitch=0)),('eyes',dict(w=300,h=520,ext=.118,cen=(-.030,.800,0.),yaw=0,pitch=0,aol=.012))):
        if n not in kinds:continue
        d=sprite(LY,**kw);d['bald']=sprite(LY[:1],**kw);P0=d['P'].copy();d=finish(d,True,ha,sh)
        if coat:
            im,m=d['im'],d['m'];P=np.where(m[...,None],d['P'],0);x,y=P[...,0],P[...,1];ax=np.abs(x);lum=(im@np.array([.3,.59,.11]))/255.;h,w=m.shape
            col=.655+1.15*ax**1.35-.03*np.exp(-(x/.03)**2);c=m&(y<col)
            ed=.030+.20*np.clip((.63-y)/.25,0,1)*(.0)+.050*np.clip((.640-y)/.20,0,1);lap=c&(ax>ed*.75+.012)
            CT=hx('2a3040 48526a 6c7890 8e9cb2 aebccc c8d4e0 dde6ee ecf2f6 f8fafc ffffff ffffff')
            vv=np.clip(lum*1.05+.30,0,.99);im[lap]=CT[np.clip(np.floor(vv*11+bb(h,w)*.8),0,10).astype(int)][lap]
            s=d['view']['s'];e=c&(np.abs(ax-(ed*.75+.012))<1.3/s);im[e]=(26,30,44)
            # lapel fold
            fo=ed*.75+.012+.030*np.clip((.635-y)/.05,0,1)*np.clip((y-.46)/.12,0,1);k=c&(np.abs(ax-fo)<.8/s)&(y>.47);im[k]=(120,132,152);k=c&(ax>ed*.75+.012)&(ax<fo);im[k]=np.minimum(255,im[k].astype(int)+16).astype(np.uint8);k=c&(ax>fo)&(ax<fo+4/s);im[k]=(im[k]*.80).astype(np.uint8)
            # stethoscope round the neck
            for sd in(-1,1):
                xs=.052+.055*np.clip((.645-y)/.16,0,1)**.8;k=c&(np.abs(x*sd-xs)<.0062)&(y>.47);im[k]=(20,24,34);k=c&(np.abs(x*sd-xs+.002)<.0014)&(y>.47);im[k]=(108,122,146)
        for k in('bald','P','pid'):d.pop(k)
        sv(n+tag,d)
SKP=hx('2a120c 4c2214 703820 945030 b46c42 cc8656 e0a274 eebc92 f8d6b2 fdeacc fffaf0')
HAP=hx('0e0c10 1a181e 2a2830 3c3a44 52505a 6a6872 85838d a09ea8 bcbac2 d6d4da f2f0f4')
IVO=hx('3a3040 5c5058 847670 a89a88 c6b8a0 dccfb6 ebe1ca f5eedc fbf7ea fffdf6 ffffff')
SKD=hx('1c0c08 34180e 502818 6e3c24 8c5232 a66a44 be845a d29e74 e4ba94 f2d6b8 fff2e2');HAD=hx('060508 0a090d 100e14 18161d 221f28 2e2b35 3c3844 4e4a57 645f6e 7e7988 a09aa8')
TEAL=hx('04161a 08262c 0e3a42 16505a 206a74 32868e 50a2a8 78bcc0 a4d4d4 cce8e6 f0faf8')
if __name__=='__main__':
    bake('P',SKP,HAP,IVO,('bust','head','eyes'));bake('K',SKD,HAD,TEAL,('bust','head'),True)
    import geope;from geope import fix,hijab,drape
    HJ=hx('2a0a10 4c141c 74222c 9c343c bc4a4c d46660 e4867a f0a898 f8c8ba fce4da ffffff');geope.TUc=hx('1a0a18 2c1428 40203a 56304e 6e4464 88607e a27e98 bc9eb4 d4c0ce e8dce4 f8f4f6')
    TU=hx('06181a 0c2a2c 144042 1e5a5a 2c7674 44928e 66aca6 90c6be b8dcd4 dcf0ea ffffff')
    o=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),('/home/claude/px/vid/yellowlunch/a/tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),w=380,h=600,aon=16,ext=600/1100,cen=(0,.62,0),yaw=10,pitch=0))
    pickle.dump(dict(im=o['im'],m=o['m'],face=o['face'],P=o['P'].astype(np.float32),view=o['view']),open(L+'wife.pkl','wb'));show([o],'/home/claude/px/vid/yellowlunch/t/wife.png',k=1)
