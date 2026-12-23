"""air sacs opened from the front with the small lung vessel running underneath, and the bathroom scale with his feet, the brass tap, the tablet, the boxes"""
import sys
ARG=sys.argv[1:]
import time;t0=time.time()
import math
if 'air' in ARG or 'airt' in ARG:
    from bk_filt import *
    import bk_filt as F
    F.xs=xs=np.arange(-1.8,1.8,.0225,np.float32);F.ys=ys=np.arange(-2.9,2.9,.0225,np.float32);F.zs=zs=np.arange(-1.15,.02,.0225,np.float32);F.S=.0225
    F.G=G=np.stack(np.meshgrid(xs,ys,zs,indexing='ij'),-1)
    def mesh(f):v,Fc,n,_=marching_cubes(f,0.);v=v*F.S+np.array([xs[0],ys[0],zs[0]]);return trimesh.Trimesh(v,Fc[:,::-1],process=False)
    SAC=[(-.72,1.02,.60),(.74,.98,.62),(-.92,-.12,.58),(.93,-.16,.58),(.0,.12,.60),(-.45,-1.02,.55),(.50,-1.04,.56)];Z=-.18
    duct=spl([(.02,3.2,Z),(.0,2.2,Z),(.02,1.55,Z),(.0,.7,Z)],40);i=tubed(duct,np.interp(np.linspace(0,1,40),[0,.6,1],[.30,.30,.36]));o=i-.10
    for x,y,r in SAC:s=np.linalg.norm((G-np.array([x,y,Z]))*[1,1,1.02],axis=-1)-r;i=smin(i,s,.10);o=smin(o,s-.085,.14)
    wall=np.maximum(np.maximum(o,-i),G[...,2]+.10)
    VES=spl([(-1.95,-1.02,Z),(-1.42,-1.32,Z),(-.95,-1.72,Z),(-.1,-1.92,Z),(.75,-1.80,Z),(1.35,-1.36,Z),(1.95,-1.0,Z)],80);vi=tubed(VES,.20);vo=tubed(VES,.275);ves=np.maximum(np.maximum(vo,-vi),G[...,2]+.08)
    a,b=mesh(wall),mesh(ves)
    SACP=hx('1a1428 34203c 562e4c 7c3e58 a25464 c06e74 d88e8a eab0a4 f6d0c2 fdeae0 ffffff')
    d=spr([(a,SACP,'wet'),(b,WALL,'wet')]);X=d['P']*40;q=lambda f:None
    px,py=np.meshgrid(((np.arange(360)+.5)-180)/100.,(300-(np.arange(600)+.5))/100.);ix=np.clip(((px-xs[0])/F.S).round().astype(int),0,len(xs)-1);iy=np.clip(((py-ys[0])/F.S).round().astype(int),0,len(ys)-1);iz=int(round((Z-zs[0])/F.S))
    o_=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),din=i[ix,iy,iz].astype(np.float32),dves=vi[ix,iy,iz].astype(np.float32),dout=o[ix,iy,iz].astype(np.float32),sac=SAC,ves=VES,duct=duct)
    pickle.dump(o_,open(A_+'air.pkl','wb'));a_=d['im'].copy();a_[~d['m']]=(30,16,44);cv2.imwrite(HERE+'t/air.png',a_[...,::-1]);print('air',time.time()-t0)
else:
    from bk_room import *
    sv=lambda d:dict(im=d['im'],m=d['m'],e=d['e'],X=d['X'].astype(np.float32),pid=d['pid'].astype(np.int8),names=d['names'])
    TIL=hx('04161c 08262e 0e3a42 165058 22686e 348284 4e9c9a 72b8b2 9cd2ca c8e8e0 eefaf6');WHT=hx('2c3040 464c5e 646c80 848c9e a4acba c0c6d0 d8dce2 eaedf0 f6f8fa ffffff ffffff')
    if 'feet' in ARG or 'feett' in ARG:
        L=[l.split() for l in open('/home/claude/px/mesh/mh.obj')];V=np.array([[float(x) for x in l[1:4]] for l in L if l and l[0]=='v']);F_=[];g=''
        for l in L:
            if not l:continue
            if l[0]=='g':g=l[1]
            if l[0]=='f' and g=='body':i=[int(z.split('/')[0])-1 for z in l[1:]];F_+=[[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)]
        F_=np.array(F_);V*=1.8/np.ptp(V[np.unique(F_),1]);lo=V[np.unique(F_),1].min();c=V[F_].mean(1);m=trimesh.Trimesh(V,F_[(c[:,0]>0)&(c[:,1]<lo+.42)],process=False);m.remove_unreferenced_vertices();v,f=trimesh.remesh.subdivide_loop(m.vertices,m.faces,2);v=v-np.array([0,v[:,1].min()+.918,0]);n=trimesh.Trimesh(v,f,process=False).vertex_normals
        k=(v[:,1]>-.62);kx,kz=v[k,0].mean(),v[k,2].mean();k=np.abs(v[:,1]+.80)<.02;ax,az=v[k,0].mean(),v[k,2].mean();print('ankle',ax,az,'shin',kx,kz,v.min(0),v.max(0))
        v[:,0]-=ax-.128;v[:,2]-=az+.045;nv=len(v);V=np.concatenate([v,v*[-1,1,1]]);N_=np.concatenate([n,n*[-1,1,1]]);q=trimesh.Trimesh(V,np.concatenate([f,f[:,::-1]+nv]),process=False);tr=RAW['h_trou'];TV=np.asarray(tr.vertices);tq=trimesh.Trimesh(TV,tr.faces[tr.triangles_center[:,1]<.0],process=False)
        def feet(s):
            y=V[:,1];w=np.exp(-((y+.800)/.050)**2)*.0215+np.exp(-(((y+.865)/.030)**2))*.0095*(V[:,2]>-.06)*np.clip((.10-V[:,2])/.08,0,1);v=V+N_*(w*s)[:,None];v=v.copy();sd=np.sign(v[:,0]);return trimesh.Trimesh(v,q.faces,process=False)
        th=np.linspace(0,2*np.pi,64,endpoint=False);ls=[]
        for sd in(1,-1):
            Rg=[]
            for y in np.r_[-.668,np.linspace(-.700,.0,70)]:
                x=.128-.0435*(y+.80)/.27 if y<-.42 else .128-.0435*.38/.27+(y+.42)*.10;z=-.048+.03*np.clip((y+.7)/.3,0,1);r=np.interp(y,[-.70,-.62,-.42,0],[.074,.074,.084,.108])-(.012 if len(Rg)==0 else 0)
                wr=(.0045*np.sin(y*75+2.2*np.sin(th+sd)+1.3*sd)+.003*np.sin(y*140+3*np.sin(th*2)))*np.clip((y+.70)/.03,0,1)*np.interp(y,[-.7,-.5,-.3],[1.,.8,.4]);Rg.append(np.stack([sd*x+(r+wr)*np.sin(th),np.full(64,y),z+(r*1.05+wr)*np.cos(th)],1))
            ls.append(loft(Rg))
        trs=cat(*ls);TV=np.asarray(trs.vertices)
        Y=-.918;R=[]
        P=[(cat(*[BX(x,x+.142,Y-.10,Y-.055,z,z+.142) for x in np.arange(-1.05,1.05,.15) for z in np.arange(-1.2,1.2,.15)]),None,TIL,'gloss','tile'),(BX(-1.1,1.1,Y-.12,Y-.062,-1.2,1.2),None,CRM,'x','grout')]
        P.append((rbox(-.215,.215,Y-.055,Y,-.165,.33,.024,5),None,WHT,'gloss','scale'));P.append((cat(*[BX(-.19,.19,Y,Y+.0022,z,z+.006) for z in np.arange(-.14,.125,.018)]),None,OLV,'x','rib'))
        P.append((trimesh.Trimesh(np.asarray((t_:=trimesh.creation.torus(.086,.0085,60,12)).vertices)[:,[0,2,1]]+[0,Y+.002,.222],t_.faces,process=False),None,BRS,'gloss','ring'));P.append((cyl((0,Y-.002,.222),(0,Y+.0015,.222),.084,60),None,CRM,'flatc','dial'))
        cams=dict(top=camera(-8,52,560,(.0,-.80,.10)),low=camera(-38,16,900,(.03,-.775,.03)))
        for nm,ss in((('top',(0.,1.)),('low',(1.,))) if 'feett' in ARG else (('top',(1.,)),('low',(0.,.2,.4,.6,.8,1.)))):
            o=[]
            for s in ss:
                f=feet(s);d=render(P+[(f,V,SKO,'skin','skin'),(trs,TV,OLV,'cloth','trou')],cams[nm],aon=8 if 'feett' in ARG else 18,aol=.12,edge=.012,pls=[((-.9,.6,.9),1.5,.25)]);L=np.minimum(d['PL'][0]*1.5,1.3);im=pal_(d,.08+.62*d['v']+.26*np.minimum(L,1))*(np.array((.50,.56,.66))+q8(L)*np.array((.58,.46,.30)));im[d['e']]=im[d['e']]*.12+np.array([10,6,14]);d['im']=np.clip(im,0,255).astype(np.uint8);o.append(sv(d))
            dl=proj(cams[nm],np.array([[0,Y,.222],[.07,Y,.222],[0,Y,.292],[0,Y,.152]]))[:,:2];R.append(o)
            if 'feett' not in ARG:pickle.dump(dict(fr=o,dial=dl),open(A_+f'feet_{nm}.pkl','wb'))
            print(nm,time.time()-t0,flush=True)
        cv2.imwrite(HERE+'t/feet.png',np.concatenate([a['im'] for r in R for a in(r[0],r[-1])],1)[...,::-1])
    if 'props' in ARG:
        BRZ=hx('241004 482208 743c10 a05c1a c47f28 dea23c f0c25c fadc88 fff0ba fffae2 ffffff');GR=hx('1a1c24 30343e 4a505a 666c76 848a92 a2a8ae bec2c6 d6d8da eaebec ffffff ffffff')
        o={};s2=lambda d:(d['im'],d['m'])
        tor=lambda R,r,n=64,k=14:trimesh.Trimesh(np.asarray((t_:=trimesh.creation.torus(R,r,n,k)).vertices),t_.faces,process=False)
        def wheel(a,ns=5):
            p=[tor(1.,.125)]
            for i in range(ns):q=a+i*2*math.pi/ns;p+=[cyl((.18*math.cos(q),.18*math.sin(q),.05),(.96*math.cos(q),.96*math.sin(q),0),.085,12),ball((1.0*math.cos(q+math.pi/ns),1.0*math.sin(q+math.pi/ns),0),(.17,.17,.15))]
            return cat(*p,cyl((0,0,-.10),(0,0,.17),.27,30),cyl((0,0,.17),(0,0,.25),.16,6))
        for i in range(12):O._C['wh']=[('wh',wheel(-2*math.pi/5*i/12))];o.setdefault('wheel',[]).append(s2(sprite([('wh','.',BRZ,'cartilage')],128,128,ext=2.7,cen=(0,0,0),yaw=-22,pitch=20,aon=20,aol=30,edge=.03,gain=1.05)))
        # collar that grips the vessel, vessel runs along x; stem to the wheel
        st=cat(cyl((-.34,0,0),(.34,0,0),1.0,48),cyl((-.42,0,0),(-.26,0,0),1.16,48),cyl((.26,0,0),(.42,0,0),1.16,48));O._C['co']=[('co',cat(cyl((0,.9,.2),(0,2.2,.2),.22,20),cyl((0,1.0,.2),(0,1.35,.2),.40,6),cyl((0,1.6,.2),(0,1.72,.2),.33,24)))];o['stem']=s2(sprite([('co','.',BRZ,'cartilage')],80,160,ext=4.4,cen=(0,1.2,0),yaw=0,pitch=8,aon=20,aol=30,edge=.03))
        # tablet
        pr=[(.001,-.20),(.86,-.20),(.97,-.13),(1.0,0),(.97,.13),(.86,.20),(.001,.20)];tb=lathe(pr,72);gv=BX(-.92,.92,.195,.206,-.045,.045);O._C['tb']=[('tb',tb)];O._C['tg']=[('tg',cat(gv,trimesh.Trimesh(np.asarray(gv.vertices)*[1,-1,1],gv.faces[:,::-1],process=False)))]
        for nm,px in(('tab',110),('tabs',44)):o[nm]=[s2(sprite([('tb','.',CRM,'cartilage'),('tg','.',GR,'x')],px,px,ext=2.3,cen=(0,0,0),yaw=20,pitch=20+i*22.5,roll=14+i*9,aon=16,aol=30,edge=.03)) for i in range(16)]
        bd=trimesh.creation.icosphere(subdivisions=3);O._C['bd']=[('bd',bd)];o['bead']=s2(sprite([('bd','.',GR,'wet')],20,20,ext=2.2,cen=(0,0,0),yaw=0,pitch=0,aon=8,aol=30))
        # messenger: a small gold molecule, ring with two tails (prostaglandin shape)
        ring=[(.42*math.cos(a)-.75,.42*math.sin(a),0) for a in np.arange(5)*2*math.pi/5+.0];ta=[(-.33,.0,0),(-.05,.26,0),(.25,.05,0),(.55,.30,0),(.85,.08,0),(1.12,.30,0)]
        atoms=ring+[(-.30,.30,0),(.0,.50,0),(.30,.28,0),(.62,.50,0),(.94,.28,0),(1.22,.48,0)]+[(-.30,-.30,0),(.0,-.50,0),(.30,-.28,0),(.62,-.50,0),(.94,-.28,0),(1.22,-.48,0)]
        ms=cat(*[ball(a,(.19,.19,.19)) for a in atoms]);bo=cat(*[cyl(a,b,.09,8) for a,b in list(zip(ring,ring[1:]+ring[:1]))+list(zip([ring[1]]+atoms[5:11],atoms[5:11]))[0:6]+list(zip([ring[4]]+atoms[11:17],atoms[11:17]))[0:6] if np.hypot(*(np.array(a)-np.array(b))[:2])>1e-6]);O._C['mg']=[('mg',cat(ms,bo))]
        t1=[(-.42,.34,0),(.02,.62,0),(.46,.36,0),(.92,.62,0)];t2=[(a,-b,0) for a,b,_ in t1];O._C['ms']=[('ms',cat(ball((-.78,0,0),(.56,.56,.45)),*[ball(a,(.23,.23,.23)) for a in t1+t2],*[cyl(a,b,.13,10) for q in(t1,t2) for a,b in zip([(-.78,0,0)]+q,q)]))]
        for nm,p in(('gold',BRZ),('dead',GR)):
            for nn,px,sh in(('',40,'ms'),('L',96,'mg')):o[nm+nn]=[s2(sprite([(sh,'.',p,'wet')],px,px,ext=3.0,cen=(.12,0,0),yaw=25*math.sin(i),pitch=20*math.cos(i*1.3),roll=i*30,aon=14,aol=20,edge=.03)) for i in range(12)]
        # salt crystal
        cb=rbox(-1,1,-1,1,-1,1,.16,4);ICE=hx('3a4a6a 5c7090 8296b2 a6b8cc c4d2e0 dce6ee eef4f8 fafcfe ffffff ffffff ffffff');O._C['cb']=[('cb',cb)];o['salt']=[s2(sprite([('cb','.',ICE,'cartilage')],24,24,ext=3.6,cen=(0,0,0),yaw=28+15*i,pitch=26,roll=10*i,aon=10,aol=30,edge=.05)) for i in range(6)];o['saltL']=[s2(sprite([('cb','.',ICE,'cartilage')],56,56,ext=3.6,cen=(0,0,0),yaw=28+15*i,pitch=26,roll=10*i,aon=14,aol=30,edge=.05)) for i in range(6)]
        RP=hx('2a0208 52060e 860e18 b41c22 d63a34 ec6450 f89478 fec4aa ffe6d8 ffffff ffffff');rc=lathe([(.001,-.13),(.35,-.17),(.7,-.31),(.92,-.24),(1.,0),(.92,.24),(.7,.31),(.35,.17),(.001,.13)],48);O._C['rc']=[('rc',rc)];o['rbc']=[s2(sprite([('rc','.',RP,'cartilage')],30,30,ext=2.3,cen=(0,0,0),yaw=0,pitch=78-i*15,roll=i*31,aon=12,aol=30,edge=.03)) for i in range(12)]
        # boxes
        for nm,pal in(('dic',CRI),('ibu',hx('040c20 0a1a38 122a54 1c3e74 2a5694 3e70b0 5a8cc6 7ea8d8 a8c6e8 d2e2f4 f4f9fd')),('nap',hx('140a28 26143e 3c2058 543072 6c448c 885ea4 a47cba be9ece d6c0e0 eae0f0 fcf9fd')),('cel',hx('1e1004 3c2008 60360e 865016 aa6e20 c88e32 deac50 eec878 f8dfa6 fdf0d2 fffbf0')),('par',hx('04180e 08301e 0e4a30 186644 26825a 3c9e74 5cb890 84ceac b0e2ca d8f2e4 f6fdf9'))):
            O._C['bx1']=[('bx1',BX(-1.45,1.45,-.62,.62,-.34,.34))];O._C['bx2']=[('bx2',cat(BX(-1.46,1.46,-.62,-.40,.33,.345),BX(-1.46,1.46,.44,.62,.33,.345)))];o['box_'+nm]=s2(sprite([('bx1','.',CRM,'x'),('bx2','.',pal,'x')],230,130,ext=1.72,cen=(0,0,0),yaw=-14,pitch=16,aon=14,aol=30,edge=.03))
        pickle.dump(o,open(A_+'props.pkl','wb'));cv=np.full((560,1000,3),(20,60,70),np.uint8)
        from kit import put as PT
        x=60
        for k in('wheel','tab','goldL','deadL','saltL'):
            for j in range(3):a,m_=o[k][j*3%len(o[k])];PT(cv,a,m_,x,70);x+=62
        for j,k in enumerate(('dic','ibu','nap','cel')):PT(cv,*o['box_'+k],125+j*240,220)
        PT(cv,*o['box_par'],125,380);PT(cv,*o['stem'],300,400);PT(cv,*o['gold'][0],400,360);PT(cv,*o['tabs'][2],460,360);PT(cv,*o['bead'],500,360);PT(cv,*o['salt'][2],540,360);PT(cv,*o['wheel'][5],660,400,1.5)
        cv2.imwrite(HERE+'t/props.png',cv[...,::-1]);print('props',time.time()-t0)
