from bake_wire import *
sys.path.insert(0,'/home/claude/px/vid/floorhole')
import sect as SE
from comp import comp
from scipy.ndimage import distance_transform_edt as edt
A_=D+'a/'
TC=hx('2c0a26 581644 862a5c b0446c d0647a e48a88 f2b49c fad8be fff0e2');PC_=hx('2c0a14 6a1a2c a03848 cc6066 e88c86 f8bcae fee2d6')
GS=np.linspace(0,1,13)
def go(n,mri=False):
    L=pickle.load(open(A_+'sag_%s.pkl'%n,'rb'));sc,h,w=L['S'],L['h'],L['w'];Z,Y=L['Z'].astype(float),L['Y'].astype(float);im0,f0,q=comp(L,0,0);bg=L['im'].copy();bone=L['bone']|L['base'];cd=L['cord'];bg[cd]=L['cim'][cd]
    # take the painted pea and its pocket out of the picture
    pk=(Z>.0185)&(Z<.0362)&(Y>.7975)&(Y<.8092)&~bone;out=[]
    air=~(L['cav']|L['can'])&~bone
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    for g in GS:
        lf=.0100*S(g,.12,1.);tp=.8135+.0085*S(g,0,1)
        y=Y-lf*np.exp(-(np.abs(Z-.0272)/.0115)**2.2)*np.exp(-np.maximum(0,Y-tp)/.012)*S(Y,.806,.8125+.003*g);py=((L['yt']-y)*sc-.5).astype(np.float32);px=((Z-L['z0'])*sc-.5).astype(np.float32)
        b=cv2.remap(im0,px,py,0,borderMode=cv2.BORDER_REPLICATE);m=cv2.remap((q&~pk&~cd).astype(np.uint8),px,py,0)>0;m&=~bone&~air
        im=bg.copy();im[pk]=(96,38,52);im[m]=b[m];fl=(L['fl']|pk)&~m&~bone&~cd;fl&=~pk
        cl3=cv2.remap(L['cls'].astype(np.int16),px,py,0)
        d1=pea(0,Y,Z,g);d2=gsdf(0,Y,Z,g) if g>.02 else np.full(Z.shape,9.)
        sh_=lambda d,wd:SE.bevel(d,sc,wd)
        r=np.random.default_rng(3);nz=SE.smn(h,w,1.4*sc/3000,3);n2=SE.smn(h,w,(2.5*sc/3000,.8*sc/3000),5)
        if g>.02:
            k=(d2<0)&~bone;v=np.clip(.60+.34*sh_(d2,.0030)+.05*nz+.05*n2-.05*np.clip(-d2/.006,0,1),0,.99);im[k]=SE.rmp(v,TC,.8)[k];ve=k&(np.abs(n2+.4*nz)<.05)&(d2<-.0008);im[ve]=(150,30,70);o=(d2>=0)&(d2<1.6/sc)&~bone;im[o]=(30,4,24);fl&=~(k|o);m&=~(k|o)
            cp=k&(d2>-1.8/sc);im[cp]=SE.rmp(v+.16,TC,.8)[cp]
        k=(d1<0)&~bone&(d2>0);v=np.clip(.62+.34*sh_(d1,.0024)+.03*nz,0,.99);im[k]=SE.rmp(v,PC_,.8)[k];o=(d1>=0)&(d1<1.4/sc)&~bone&(d2>0);im[o]=(44,6,18);fl&=~(k|o)
        ds=cv2.distanceTransform(fl.astype(np.uint8),cv2.DIST_L2,3);u=lambda z_,y_:((z_-L['z0'])*sc-.5,(L['yt']-y_)*sc-.5)
        o=dict(g=float(g),im=im,fl=np.packbits(fl),fd=np.clip(1-ds/2.2,0,1).astype(np.float16),lf=lf)
        if mri:
            G=np.zeros((h,w));cg={0:.04,1:.44,2:.52,3:.62,4:.46};
            for c_,v_ in cg.items():G=np.where(m&(cl3==c_),v_,G)
            G=np.where(m,G*(.72+.45*b.mean(-1)/255.),G);G=np.where(cd,.55,G);bd=sd_=SE.sd(bone,sc);G=np.where(bone,np.where(bd<-.0016,.40,.08),G);G=np.where(L['vb']|L['sp'],.36,G)
            G=np.where(fl,.06,G);sk=mri['m'];im_l=mri['im'].mean(-1)/255.
            soft=sk&~L['cav']&~L['can']&~bone&~L['vb']&~L['sp'];de=edt(sk)/sc;G=np.where(soft,np.where(de<.0050,.72,.27+.05*SE.smn(h,w,(3,1.2),8)+.10*(SE.smn(h,w,6,9)>.9)),G);G=np.where(~sk&~L['cav'],0.,G)
            # nose and throat air, tongue
            for c_,r_ in(((.070,.775),(.030,.010)),((.0265,.752),(.0065,.026)),((.030,.7885),(.012,.006))):e=((Z-c_[0])/r_[0])**2+((Y-c_[1])/r_[1])**2;G=np.where(soft&(e<1)|(e<1)&bone&(c_[1]>.785),.03,G)
            e=((Z-.062)/.030)**2+((Y-.738)/.022)**2;G=np.where(soft&(e<1),.42+.04*SE.smn(h,w,(1.,4),4),G)
            if g>.02:G=np.where((d2<0)&~bone,.93+.03*nz,G)
            G=np.where((d1<0)&~bone&(d2>0),.80,G);G=gaussian_filter(G,.55)+.028*SE.smn(h,w,.7,7)*(G>-1)*(.4+G)
            P=hx('020306 0a0e14 161c26 28303c 3e4856 566272 707e8e 8e9cac acbac6 ccd8e0 eaf2f6 ffffff');o['im']=SE.rmp(np.clip(G,0,.999),P,.7);o['de']=None
        out.append(o)
    pickle.dump(dict(F=out,S=sc,z0=L['z0'],yt=L['yt'],h=h,w=w),open(A_+'sg_%s%s.pkl'%(n,'_mri' if mri else ''),'wb'));log(n);return out
if __name__=='__main__':
    P=[]
    for n in('near','mid'):o=go(n);P+=[o[0]['im'],o[6]['im'],o[12]['im']]
    L=pickle.load(open(A_+'sag_far.pkl','rb'));V=dict(w=300,h=520,ext=520/L['S'],cen=(0,L['yt']-L['h']/L['S']/2,L['z0']+L['w']/L['S']/2),yaw=90,pitch=0)
    s=sprite([('skinm','.','skin','skin')],aon=8,aol=.06,edge=.012,**V);s=slim(s);pickle.dump(s,open(A_+'prof.pkl','wb'));o=go('far',s);P+=[o[0]['im'],o[12]['im']];o=go('far');P+=[o[0]['im']]
    cv2.imwrite(D+'t.png',np.concatenate(P,1)[...,::-1])
