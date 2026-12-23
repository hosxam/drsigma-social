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

STR=hx('0a1236 121c4e 1c2c6c 283e8c 3852a8 4c6abe 6684d0 86a0de a8bcea ccd8f4 f0f4fc')
SKY_=hx('2c140c 50260f 763c1a 9c562a be7440 d6904f e8ac70 f4c896 fbdeb8 fff0d6 fffaf0')
HAY=hx('0c0607 170c0b 241310 341c16 47281e 5c3628 744836 8e5e48 a87a62 c49c84 e0c4b0')
SKF=hx('2a120c 4c2214 703820 945030 b46c42 cc8656 e0a274 eebc92 f8d6b2 fdeacc fffaf0');HAF=hx('2a2a34 42424e 5c5c68 767682 90909a a8a8b0 c0c0c6 d4d4d8 e4e4e6 f2f2f2 ffffff')
OLV=hx('0a1a10 12301c 1e4a2a 2e643a 42804e 5c9a66 7cb284 9ecaa4 c0dec2 deeede f6fcf6')
if __name__=='__main__':
    import geope;from geope import fix,hijab,drape
    bake('Y',SKY_,HAY,STR,('bust','head','eyes'));bake('F',SKF,HAF,OLV,('bust',))
    HJ=hx('06201e 0c3834 14524c 206e66 308a80 48a498 68bab0 90d0c6 b8e4dc daf4ee f6fdfb')
    TU=hx('220818 3e102a 5c1c40 7c2c58 9a4070 b45a88 ca7aa0 dc9cba ecbed2 f6dce8 fdf2f8')
    o=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(L+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),w=380,h=600,aon=16,ext=600/1100,cen=(0,.62,0),yaw=-10,pitch=0))
    pickle.dump(dict(im=o['im'],m=o['m'],face=o['face'],P=o['P'].astype(np.float32),view=o['view']),open(L+'wife.pkl','wb'))
    kw=dict(w=300,h=520,ext=.75,cen=(0,.545,0),yaw=0,pitch=0);LY=[('skinm','.',SKY_,'skin'),('hair','.','bone','smooth')]
    d=sprite(LY,**kw);d['bald']=sprite(LY[:1],**kw);d=finish(d,True,HAY,STR);[d.pop(k) for k in('bald','P','pid')];sv('torsY',d)
