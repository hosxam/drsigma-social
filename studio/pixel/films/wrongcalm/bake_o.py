"""face, brain, receptor switches, smoke alarm + cutters, vial, glass"""
from bake_h import *
hbw=lambda y:1
def bust():
    w,h,s,cy=380,600,1050,.70;o={}
    for n,sh in(('b',None),):
        d=sprite([('h_skinc','.',LSK2,'skin'),('h_skcov','.',MINT[:8],'x'),('h_hair','.',GRY,'skin'),('h_shirt','.',MINT,'bone')],w=w,h=h,ext=h/s,cen=(0,cy,0.),yaw=0,pitch=0,aon=28,aol=.03);X=d['P'];nm=np.array(d['names']+['']);x,y,z=X[...,0],X[...,1],X[...,2];p=nm[d['pid']];sk=p=='h_skinc';im=d['im'];r=np.random.default_rng(4)
        hr=p=='h_hair';q=gaussian_filter(r.standard_normal(hr.shape),(1.4,.55));q/=q.std();k=hr&(q>.6);im[k]=np.clip(im[k]*1.35+12,0,255).astype(np.uint8);k=hr&(q<-.8);im[k]=(im[k]*.55).astype(np.uint8)
        ax=np.abs(x);b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.763,.788,.814])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);b=np.where(((ax/.030)**2+((y-.729)/.0125)**2)<1,0,b);b=np.where((y>.744)&(ax<.004),b*.3,b);hn=gaussian_filter(r.standard_normal(hr.shape),(1.1,.5));hn/=hn.std()
        k=sk&(z>-.01)&(b>.06)&((hn*.24+.5)<b*.42);im[k]=np.clip(im[k]*.55+np.array([46,46,52]),0,255).astype(np.uint8)
        # age lines
        for yy,wd,am in((.858,.036,.82),(.868,.030,.86),(.848,.026,.88)):
            k=sk&(ax<wd)&(np.abs(y-yy-.002*np.sin(x*90))<.0009)&(z>.03);im[k]=(im[k]*am).astype(np.uint8)
        for sd in(-1,1):
            u=(y-.735)/.030;k=sk&(u>0)&(u<1)&(np.abs(x*sd-(.0265-.010*u**1.3+.004*(1-u)))<.0010);im[k]=(im[k]*.87).astype(np.uint8)
        o=dict(im=im,m=d['m'],view={a:b_ for a,b_ in d['view'].items()},names=d['names'],pid=d['pid'],P=None)
        g=sprite([('brain','.','brain','brain')],w=w,h=h,ext=h/s,cen=(0,cy,0.),yaw=0,pitch=0,aon=22,aol=.012);o['brain']=(g['im'],g['m'])
    dump('bust',o);dump('b0',{k:o[k] for k in('im','m','view')});show([dict(im=o['im'],m=o['m']),dict(im=o['brain'][0],m=o['brain'][1])],HERE+'tmp/b.png')
def switches():
    """two membrane switches: five-fold barrel with a round cup (CALM) and a slimmer one with a square cup; phase 0 up .. 1 pressed"""
    BL=hx('050c28 0a1a48 122c70 1c449a 2c62c4 4484e2 68a6f4 94c4fc bcdcff e0f0ff ffffff');PU=hx('1a0620 340c3e 541660 782484 9c3aa4 be58c0 d880d6 eaa8e6 f6cef2 fce8fa ffffff');RIM=hx('1a2030 343e54 566278 7a889c 9caabc bccad6 d6e0e8 eaf0f4 f8fbfd ffffff ffffff')
    def helix(a,b,r,R,n,ph=0):
        t=np.linspace(0,1,n*22);a,b=np.array(a),np.array(b);return tubeh(np.stack([a[0]+(b[0]-a[0])*t+R*np.cos(t*n*6.283+ph),a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t+R*np.sin(t*n*6.283+ph)],1),r)
    def tubeh(P,r,n=9):
        T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,[.31,.93,.2]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
    o={}
    for kind in('calm','other'):
        F=[]
        for i in range(7):
            k=i/6;dy=-.62*k;n=5 if kind=='calm' else 7;R0=.70 if kind=='calm' else .60;M=[]
            for j in range(n):
                a=j*2*np.pi/n+.35;tw=.22*k;p0=(R0*np.cos(a+tw),1.02+dy*.98,R0*np.sin(a+tw));p1=((R0*.86)*np.cos(a-tw+.25),-1.45,(R0*.86)*np.sin(a-tw+.25));M.append(helix(p0,p1,.105,.135,9,j))
                if kind=='calm':q=a+np.pi/n;M.append(helix((R0*1.28*np.cos(q+tw),.80+dy*.9,R0*1.28*np.sin(q+tw)),(R0*1.12*np.cos(q-tw+.2),-1.32,R0*1.12*np.sin(q-tw+.2)),.095,.12,8,j+2))
            reg('w_b',cat(*M))
            if kind=='calm':cup=lathe([(0,1.18+dy),(.60,1.20+dy),(.92,1.36+dy),(1.06,1.66+dy),(1.16,1.66+dy),(1.14,1.36+dy),(.98,1.06+dy),(.60,.94+dy),(0,.92+dy)],60)
            else:
                pts=[];W=.80;cup=cat(rbox(-W-.1,W+.1,.94+dy,1.14+dy,-W,W,.05,3),*[rbox(a,b,1.0+dy,1.62+dy,c,e,.05,3) for a,b,c,e in((-W-.12,-W+.05,-W-.05,W+.05),(W-.05,W+.12,-W-.05,W+.05),(-W-.1,W+.1,-W-.08,-W+.06),(-W-.1,W+.1,W-.06,W+.08))])
            reg('w_c',cup);d=sprite([('w_b','.',BL if kind=='calm' else PU,'cartilage'),('w_c','.',RIM if 0 else (BL if kind=='calm' else PU)[2:],'cartilage')],w=170,h=230,ext=3.9,cen=(0,.05,0),yaw=0,pitch=16,aon=16,aol=.25,edge=.005);c=d['pix'](np.array([0,1.25+dy,0]));F.append((d['im'],d['m'],(float(c[0])-85,float(c[1])-115)))
        o[kind]=F
    dump('sw',o);show([dict(im=f[0],m=f[1]) for k in o for f in(o[k][0],o[k][3],o[k][6])],HERE+'tmp/s.png')
def alarm():
    o={};WH=hx('2a2430 443c4c 62586a 82788a a298a6 beb4be d4ccd2 e6e0e2 f4f0ee fdfbf8 ffffff')
    reg('al',cat(lathe([(0,.34),(.30,.34),(.34,.30),(.62,.30),(.90,.20),(1.0,.05),(1.0,-.05),(0,-.05)],72)));reg('as',cat(*[rot_m(BX(.42,.80,.255,.31,-.022,.022),j*360/28) for j in range(28)]));reg('ab',lathe([(0,.40),(.16,.40),(.20,.36),(.20,.30),(0,.30)],40));reg('ap',lathe([(1.02,.0),(1.10,0),(1.10,-.07),(0,-.07)],60))
    d=sprite([('al','.',WH,'cartilage'),('as','.',P_l['black'],'x'),('ab','.',P_l['red'],'cartilage'),('ap','.',WH[:8],'cartilage')],w=200,h=170,ext=2.4,cen=(0,.1,0),yaw=0,pitch=62,aon=18,aol=.3,edge=.005);o['al']=(d['im'],d['m'])
    # cutters: two halves about a pivot, 5 openings
    F=[]
    for i in range(6):
        a=26*(1-i/5);H=[]
        for s in(1,-1):
            ts=np.linspace(0,1,40);jaw=[];n=16
            xs=np.array([.16,.1,0,-.3,-.6,-.9,-1.12]);hi=np.array([.05,.20,.24,.29,.24,.14,.015])*s;lo=np.array([-.05,-.10,-.10,-.012,-.012,-.010,-.005])*s;RR=[]
            for q in range(20):
                x=np.interp(q/19,np.linspace(0,1,7),xs);a_,b_=np.interp(-x,-xs,hi),np.interp(-x,-xs,lo);RR.append(np.array([(x,a_,.06),(x,b_,.03),(x,b_,-.03),(x,a_,-.06)]))
            bl=flat(loft(RR));bl.fix_normals()
            P=np.stack([ts*2.6,-s*(.12+.62*np.sin(ts*1.9)*ts**.6),0*ts],1);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);b=np.array([0,0,1.]);aa=np.cross(T,b);th=np.linspace(0,2*np.pi,14,endpoint=False);rr=np.clip(.10+.10*np.clip((ts-.18)*8,0,1),0,.2);rr[-1]=.02;rr[-2]=.13
            hd=loft([P[j]+rr[j]*(np.cos(th)[:,None]*aa[j]+np.sin(th)[:,None]*b) for j in range(40)]);R=rot(0,0,-s*a/2*1.0);T_=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+[0,0,.05*s],m.faces,process=False);H.append((T_(bl),T_(hd)))
        reg('c_b',cat(H[0][0],H[1][0],cyl((0,0,-.2),(0,0,.2),.13,24)));reg('c_h',cat(H[0][1],H[1][1]));d=sprite([('c_b','.',P_l['steel'],'cartilage'),('c_h','.',P_l['red'],'cartilage')],w=260,h=170,ext=2.5,cen=(.75,0,0),yaw=0,pitch=0,aon=16,aol=.2,edge=.004);t=d['pix'](np.array([-.72,0,0]));F.append((d['im'],d['m'],(float(t[0])-130,float(t[1])-85)))
    o['cut']=F;dump('alarm',o);show([dict(im=o['al'][0],m=o['al'][1])]+[dict(im=f[0],m=f[1]) for f in(F[0],F[5])],HERE+'tmp/a.png')
def rot_m(m,a):return trimesh.Trimesh(np.asarray(m.vertices)@rot(0,a,0).T,m.faces,process=False)
def vial():
    o={};AMBR=hx('2a1002 4e2206 7a3a0a a65812 cc7a1c e89c30 f8bc50 fcd67c feeaa8 fff6d4 ffffff')
    reg('v_g',lathe([(0,-1.5),(.62,-1.5),(.70,-1.42),(.70,.55),(.62,.78),(.36,.95),(.34,1.12),(0,1.12)],60));reg('v_l',lathe([(.712,-1.1),(.712,.28)],60));reg('v_c',cat(lathe([(.44,1.08),(.44,1.38),(0,1.38)],48),flat(cyl((0,1.30,0),(0,1.44,0),.46,48))))
    d=sprite([('v_g','.',AMBR,'cartilage'),('v_l','.',P_l['sheet'],'x'),('v_c','.',P_l['yel'],'cartilage')],w=150,h=240,ext=3.5,cen=(0,-.05,0),yaw=0,pitch=10,aon=18,aol=.3,edge=.005);o['vial']=(d['im'],d['m'])
    reg('g_o',cat(flat(cyl((0,.98,0),(0,1.03,0),.60,60)),lathe([(.60,1.02),(.62,.98),(.78,-.95),(.86,-1.0),(.86,-1.03),(.70,-1.03),(.56,.86),(0,.86)],60)));d=sprite([('g_o','.',CLR,'cartilage')],w=140,h=170,ext=2.7,cen=(0,0,0),yaw=0,pitch=14,aon=16,aol=.3,edge=.005);o['glass']=(d['im'],d['m'])
    dump('vial',o);show([dict(im=a[0],m=a[1]) for a in o.values()],HERE+'tmp/v.png')
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
