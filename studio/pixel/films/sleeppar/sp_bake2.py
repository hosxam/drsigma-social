from sp_poses import *
import sp_room as RM
B={}
def gain(d,mode):
    q=dict(d);q['im']=np.full(d['im'].shape,100,np.uint8);nm=np.array(d['names']+['']);q['names']=[('xx_' if n in('r_sky','f_hall','c_face') else '')+n for n in d['names']];return (RM.relight(q,mode,None)/100.).astype(np.float16)
STB=B1+BED_
def bedface(s,cz,ks,h=520,w=300):
    c=dict(yaw=0,pitch=90,ext=h/s,cen=(0,0,cz),w=w,h=h);P=dict(LY,neck=(0,0,0));o=[]
    for k in ks:
        O._C['b_duv']=[('b_duv',duvet(-.36,k))];O._C['b_fold']=[('b_fold',foldf(-.36,k))]
        d=sprite(STB+DUV+[m for m in MAN if m[0]!='h_brow'],deform=chest(P,k),aol=.06,aon=20,edge=.0025,**c);nm=np.array(d['names']+['']);p=nm[d['pid']];im=d['im'];r=np.random.default_rng(4)
        hr=p=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(s/500.,.55));n/=n.std();q=hr&(n>.6);im[q]=np.clip(im[q]*1.5+12,0,255).astype(np.uint8);q=hr&(n<-.8);im[q]=(im[q]*.5).astype(np.uint8)
        fr=cv2.dilate(hr.astype(np.uint8),np.ones((5,3),np.uint8))>0;q=(p=='h_skinc')&fr&(n>-.1);im[q]=(im[q]*.42).astype(np.uint8)
        man=np.char.startswith(p,'h_');duv=np.isin(p,['b_duv','b_fold'])
        o.append(dict(im=im,m=d['m'],man=man,duv=duv,skin=p=='h_skinc',hr=hr,view=dict(s=s,c=np.array([0,-cz,0]),w=w,h=h),**{g:gain(d,g) for g in('night','lamp','day')}))
    return o
B['bust']=lambda:bedface(600,-.56,(0,.5,1))
B['face']=lambda:bedface(1120,-.745,(0,))
# ------------ brake lever
def box(sz,c,R=None):
    m=rbox(-sz[0]/2,sz[0]/2,-sz[1]/2,sz[1]/2,-sz[2]/2,sz[2]/2,min(sz)*.22,2);v=np.asarray(m.vertices);v=v@R.T if R is not None else v;return trimesh.Trimesh(v+np.array(c),m.faces,process=False)
def lever(k):
    """k 1 = ON (pulled down to the left), 0 = OFF"""
    a=lp_(-30,40,k);pv=np.array([.34,-.10,.10]);R=rot(0,0,a);T=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+pv,m.faces,process=False)
    arm_=cat(T(box((.085,.86,.055),(0,.42,.0))),T(cyl((0,0,-.09),(0,0,.09),.10)));grip=T(cat(cyl((0,.72,0),(0,1.08,0),.075),trimesh.creation.icosphere(subdivisions=3,radius=.095).apply_translation((0,1.10,0))));gb=T(cat(*[lathe([(.082,y-.012),(.088,y),(.082,y+.012)],(0,0,0)) for y in np.linspace(.76,1.0,6)]))
    th=np.radians(np.linspace(38,142,30));q=[]
    for t in np.linspace(38,142,14):t=np.radians(t);q.append(box((.055,.055,.06),(pv[0]+.50*np.cos(t),pv[1]+.50*np.sin(t),-.02),rot(0,0,np.degrees(t)+45)))
    arc=[cyl((pv[0]+.46*np.cos(t0),pv[1]+.46*np.sin(t0),-.02),(pv[0]+.46*np.cos(t1),pv[1]+.46*np.sin(t1),-.02),.035) for t0,t1 in zip(th,th[1:])]
    plate=cat(box((.62,.60,.07),(pv[0],pv[1]-.02,-.10)));bolts=cat(*[trimesh.creation.icosphere(subdivisions=2,radius=.035).apply_translation((pv[0]+x,pv[1]+y,-.055)) for x in(-.25,.25) for y in(-.25,.22)])
    # jaws squeeze the cable bundle at x = -.42
    g=lp_(.235,.128,k);cx=-.42;jy=-.42;J=[];Pd=[]
    for s in(-1,1):
        x=cx+s*(g+.09);J.append(box((.15,.40,.24),(x,jy,.02)));Pd.append(box((.05,.36,.20),(cx+s*(g+.005),jy,.02)));J.append(cyl((x,jy+.26,.02),(x,jy-.26,.02),.035))
    link=cat(cyl((cx+g+.16,jy,.02),(pv[0]-.02,jy,.02),.045),cyl((pv[0],pv[1],.02),(pv[0],jy,.02),.05),cyl((cx-g-.16,jy-.26,-.14),(pv[0],jy-.26,-.14),.04),cyl((cx-g-.12,jy-.26,-.14),(cx-g-.09,jy-.26,.02),.04),cyl((pv[0],jy,-.0),(pv[0],jy-.26,-.14),.04))
    L=dict(z1=cat(arm_,link),z2=grip,z3=gb,z4=cat(*q,*arc),z5=plate,z6=bolts,z7=cat(*J),z8=cat(*Pd))
    for n,m in L.items():O._C[n]=[(n,m)]
    ST_=hx('0a0e16 161e2a 26323f 3a4856 54646f 71828c 91a1a8 b4c1c5 d4dddf eef3f3 ffffff');RD=hx('2c0408 580a12 88141c b42428 d83c38 ee6050 f88a74 fcb4a0 fed8ca fff0e8 ffffff');BL=hx('0c1426 16223c 223356 304872 42608e 587ca8 7498be 96b4d0 bacee0 dce8f0 ffffff')
    d=sprite([('z1','.',ST_,'cartilage'),('z2','.',RD,'cartilage'),('z3','.',PL['dark'],'cartilage'),('z4','.',PL['brass'],'cartilage'),('z5','.',BL,'cartilage'),('z6','.',ST_,'cartilage'),('z7','.',BL,'cartilage'),('z8','.',PL['brass'],'cartilage')],w=340,h=400,ext=2.42,cen=(.08,.22,0),yaw=-9,pitch=9,aol=.12,aon=20,edge=.004)
    o={k_:d[k_] for k_ in('im','m')};o['cx']=[float(x) for x in d['pix']((cx,jy,.02))];o['tip']=[float(x) for x in d['pix'](R@np.array([0,1.1,0])+pv)];o['gap']=g*400/2.42;return o
B['lever']=lambda:[lever(k) for k in np.linspace(0,1,10)]
# ------------ hand on the sheet
def hand():
    sys.path.insert(0,'/home/claude/px/vid/carpal');import handrig as H_
    os.chdir('/home/claude/px/mesh');u,n,lat,wr=H_.u,H_.n,H_.lat,H_.wr;D=-n;z=D*.80+lat*.34-u*.0+u*.50;up=u*-.0+D*.45-u*.75;R=H_.Rv(up,z);o=[]
    C0={2:(10,16,10),3:(12,20,12),4:(14,22,12),5:(14,20,12),1:(0,8,10)}
    for k in np.linspace(0,1,9):
        c=dict(C0);c[2]=(10-34*k,16+4*k,10);c[3]=(12-9*k,20,12);q=H_.shot(R,wr+u*.42-D*.1,2.6,300,300,18,curl=c);im=H_.view(q);o.append(dict(im=im,m=q['m'],tip=q['jp'][2][3]))
    return o
B['hand']=hand
if __name__=='__main__':
    for k in(sys.argv[1:] or B):
        r=B[k]();sv(k,r);x=[a['im'].copy() for a in r][::max(1,len(r)//4)]
        for a,b in zip(x,r[::max(1,len(r)//4)]):a[~b['m']]=(60,70,110)
        pv(x,f'/tmp/sp/k_{k}.png',1)
