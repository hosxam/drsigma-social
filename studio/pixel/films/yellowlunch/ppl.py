"""ray traced wedding guests: kandura + ghutra men, embroidered abaya + hijab women, waiter"""
from geo import *
GQ=dict(kan=hx('4a4e6a 686c88 888ca4 a4a8bc bec2d0 d2d6e0 e2e6ec eef1f5 f7f9fb ffffff ffffff'),plum=hx('16061e 260c32 3a1548 502060 68307a 824694 9c60ac b680c4 cea4d8 e4c8ea f6e6f8'),
 teal=hx('04181c 08282e 0e3c42 165258 206a6e 308486 4a9e9e 6cb8b6 96d0cc c0e4e0 e8f6f4'),rose=hx('2c0a18 481226 681e38 882e4c a64464 c05e7e d47c98 e49cb2 f0bccc f8dae2 fef0f4'),ink=hx('0c0a18 141226 1e1b34 2a2644 383456 4a4568 5e597c 767092 948eac b6b0c8 dcd8e8'),
 ivo=hx('4c3a40 6c5458 8c7272 aa908c c4aca4 dac4ba e8d8cc f2e6dc faf2ea ffffff ffffff'),blue=hx('0a1230 121e48 1c2e66 2a4284 3c5aa2 5474ba 7090ce 90aede b2caec d4e2f6 f0f6fc'),gold=hx('3a2408 5a3a10 7c541a 9e7026 bc8c36 d4a84e e6c26e f2d894 faeaba fff8e0 ffffff'),
 black=hx('040408 08080e 0e0e16 16161f 20202a 2c2c38 3a3a48 4e4e5e 686878 8a8a9a b8b8c4'))
def mix2(a,b,k):
    o=mix({i:v for i,v in a.items() if i not in('drop','sit')},{i:v for i,v in b.items() if i not in('drop','sit')},k);o['drop']=a.get('drop',0)*(1-k)+b.get('drop',0)*k
    if a.get('sit'):o['sit']=1
    return o
SKB=(P_['skin']*.45+P_['skindark']*.55).astype(np.uint8)
def robe2(P,pal,rx=1.,flare=1.,bend=None):
    """robe that bends at the waist; hem stays on the floor when the root drops"""
    ys=np.linspace(.605,-.86,90);th=np.linspace(0,2*np.pi,90,endpoint=False);R_=[]
    for y in ys:
        a=np.interp(y,[-.86,-.4,0,.2,.35,.5,.56,.605],[.235*flare,.215*flare,.200,.190,.190,.188,.166,.070])*rx;b=np.interp(y,[-.86,-.4,0,.2,.4,.5,.56,.605],[.205*flare,.175*flare,.150,.136,.156,.152,.118,.060]);lo=ss_(np.array(y),.10,-.7);fold=(.012*np.sin(th*9+y*3)+.007*np.sin(th*17-y*5))*lo+.004*np.sin(y*46+3*np.sin(th))*ss_(np.array(y),.0,.15)*(1-ss_(np.array(y),.3,.42))
        R_.append(np.stack([(a+fold)*np.sin(th),np.full_like(th,y),(b+fold)*np.cos(th)-.015],1))
    m=loft(R_);v0=np.asarray(m.vertices).copy();v=v0.copy();r0=np.array(P.get('root',(0,0,0)),float);dr=P.get('drop',0.)
    j=np.array(J['waist']);w=ss_(v[:,1],-.02,.26)[:,None];u=(v-j)@rot(*P.get('waist',(0,0,0))).T+j;v=v*(1-w)+u*w
    lo=1-ss_(v0[:,1],-.86,.10);v[:,1]+=dr*lo*(1-0.)                 # hem lifted back by the drop
    if P.get('sit'):                                                # lap: the front goes forward and down over the knees
        y=v0[:,1];k=ss_(y,.02,-.16)*1.;f=np.clip((.02-y)/.88,0,1);v[:,2]+=k*(.40*np.minimum(1,f*2.1));v[:,1]=np.where(y<.02,-.02-.10*k-np.maximum(0,f-.45)*.75+ (v0[:,2]+.015)*.35*k,v[:,1])
    R0=rot(*P.get('rroot',(0,0,0)));return (trimesh.Trimesh(P.get('sc',1.)*((v*np.array([P.get('sx',1.),1,1]))@R0.T)+r0,m.faces,process=False),v0,pal,'cloth','robe')
def _ghut():
    """head cloth: tight over the crown, falls to the shoulders, open in front"""
    th=np.linspace(-np.pi*.80,np.pi*.80,84);V=[];n=len(th);ys=np.concatenate([np.linspace(0,1,16),np.linspace(1.03,2.2,40)]);c=np.array([0,.835,-.020])
    for q in ys:
        if q<=1:ph=q*np.pi/2;rx=.094*np.sin(ph)**.86;rz=.114*np.sin(ph)**.86;y=c[1]+.105*np.cos(ph);op=0.
        else:
            k=(q-1)/1.2;y=c[1]-.31*k;rx=.094+.140*ss_(k,.46,.86)+.012*k;rz=.114+.005*k-.006*ss_(k,.2,.6)+.022*ss_(k,.6,1);op=ss_(k,.0,.16)
        a=th*(1-op*.10);f=(.006*np.sin(a*7+y*9)+.004*np.sin(a*13))*op;V.append(np.stack([(rx+f)*np.sin(a+np.pi),np.full(n,y)-.03*op*np.cos(a+np.pi)*0,c[2]+(rz+f)*np.cos(a+np.pi)],1))
    F=[]
    for j in range(len(V)-1):
        for i in range(n-1):a,b=j*n+i,j*n+i+1;F+=[[a,b,a+n],[b,b+n,a+n]]
    v=np.concatenate(V);m=trimesh.Trimesh(v,np.array(F),process=False);cap=trimesh.creation.icosphere(4);k=(cap.vertices[:,1]>.02);cap=trimesh.Trimesh(cap.vertices*np.array([.0955,.106,.1155])+c,cap.faces[k[cap.faces].all(1)],process=False);t1=[]
    a=np.linspace(0,2*np.pi,50,endpoint=False)
    for yy,s in((.888,.90),(.902,.80)):t1.append(loft([np.stack([(.0985*s+.0065*np.cos(b))*np.sin(a),yy+.0065*np.sin(b)-.012*np.cos(a),c[2]+(.119*s+.0065*np.cos(b))*np.cos(a)],1) for b in np.linspace(0,2*np.pi,9)]))
    return cat(m,cap),cat(*t1)
def _shawl():
    th=np.linspace(0,2*np.pi,90,endpoint=False);R_=[]
    for y in np.linspace(.680,.33,54):
        rx=np.interp(y,[.33,.42,.50,.56,.61,.65,.680],[.345,.345,.340,.328,.292,.190,.084]);rz=np.interp(y,[.33,.42,.50,.56,.61,.65,.680],[.190,.190,.184,.168,.146,.118,.076]);lo=ss_(np.array(y),.62,.42);f=(.010*np.sin(th*7+y*14)+.005*np.sin(th*15-y*20))*lo
        R_.append(np.stack([(rx+f)*np.sin(th),y+.035*np.cos(th*1)*lo*-1+.02*np.sin(th*3+1)*lo,(rz+f)*np.cos(th)-.012],1))
    return loft(R_)
RAW['f_shawl']=_shawl()
RAW['h_hair2'],RAW['g_hair2']=_ghut()     # renamed keys below are treated as head parts by the poser
def hp(n,P,pal,st,name):m=RAW[n];v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(P)(v,'h_hair'),m.faces,process=False),v,pal,st,name)
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.56),lambda v:.034-.010*ss_(v[:,1],.38,.50)-.016*ss_(v[:,1],.50,.58),45)
RAW['m_yoke']=shell(lambda c:((isarm(c)&(c[:,1]>.40))|(tors(c)&(c[:,1]>.36)&(c[:,1]<.655-.030*np.clip(c[:,2]/.08,0,1)))),lambda v:np.where(isarm(v),.026-.006*ss_(v[:,1],.45,.56),-.050+.069*ss_(v[:,1],.45,.57)-.008*ss_(v[:,1],.60,.66)),45)
def kman(P,rob='kan',cloth='ivo',agal='black',skin=None):
    P=dict(dict(sx=.95),**P);s=SKB if skin is None else skin
    return [armcut('h_skinc',P,s,'skin',lambda c:(c[:,1]>.56)|(isarm(c)&(c[:,1]<.13)))[:4]+('skin',),pose('h_brow',P,Q['hairp'],'x','brow'),pose('m_yoke',P,GQ[rob],'cloth','yoke'),hp('h_hair2',P,GQ[cloth],'cloth','ghut'),hp('g_hair2',P,GQ[agal],'x','agal'),armcut('m_slv',P,GQ[rob],'cloth',lambda c:c[:,1]>-9),robe2(P,GQ[rob])]
def rigid(n,P,pal,st,name):
    m=RAW[n];v0=np.asarray(m.vertices,float);j=np.array(J['waist']);u=(v0-j)@rot(*P.get('waist',(0,0,0))).T+j;u=u*np.array([P.get('sx',1.),1,1]);return (trimesh.Trimesh(P.get('sc',1.)*(u@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v0,pal,st,name)
def lady(P,rob='plum',hij='rose',skin=None):
    P=dict(dict(sc=.95,sx=.78),**P);s=SKM if skin is None else skin
    return [pose('f_skin',P,s,'skin','fskin'),pose('f_hijab',P,GQ[hij],'cloth','hijab'),rigid('f_shawl',P,GQ[hij],'cloth','shawl'),pose('m_yoke',P,GQ[rob],'cloth','yoke'),armcut('h_skinc',P,s,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,GQ[rob],'cloth',lambda c:c[:,1]>-9),robe2(P,GQ[rob],flare=1.15)]
def trim(d,gold=True,smile=0.):
    """embroidery on a woman's dress, collar on the kandura, short beard"""
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];im=d['im'];R_=np.isin(nm[d['pid']],['robe','yoke'])&(np.abs(x)<.17)|(nm[d['pid']]=='robe');b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]+.5;px=1/d['ppm'];L=(im@np.array([.3,.59,.11]))/255
    if gold:
        g=GQ['gold'];w=.030+.008*np.sin(y*60);k=R_&(z>0)&(np.abs(x)<w)&(((np.sin(y*150)*np.sin(x*190+.9)>-.25)));k|=R_&(y<-.70)&(np.sin(np.arctan2(x,z)*28)*np.sin(y*75)>-.1);k|=(nm[d['pid']]=='m_slv')&(y<.155)&(y>.115);im[k]=g[np.clip((L*7+3+b*1.5).astype(int),2,9)][k]
    else:
        k=R_&(z>0)&(np.abs(x)<max(.002,px*.55))&(y>.18);im[k]=(120,124,150)
        for yy in(.50,.42,.34):k=R_&(z>0)&(np.hypot(x-.012,y-yy)<max(.006,px*.8));im[k]=(150,154,176)
        f=(nm[d['pid']]=='skin')&(z>-.02);q=((y<.752)&(y>.690)|(np.abs(x)>.050-.02*(.77-y)/.05)&(y<.772)&(y>.69))&(np.abs(y-.7355)>.006+0*x)&~((np.abs(x)<.017)&(y<.7355)&(y>.722));n=vn(A,240,5);k=f&q&(n>-.9);im[k]=(im[k]*(.40 if px>.003 else .34)+np.array([12,7,10])).astype(np.uint8)
    if smile:
        w='fskin' if gold else 'skin';my,mx=(.699,-.006) if gold else (.7355,0.);sk=(nm[d['pid']]==w)&(z>.02);k=sk&(np.abs(x-mx)<.030)&(np.abs(y-my)<max(px*1.6,.006));c=im[sk&(np.abs(x-mx)<.03)&(np.abs(y-my+.014)<px*1.2)];im[k]=np.median(c,0) if len(c) else im[k]
        u=(x-mx)/.027;k=sk&(np.abs(u)<1)&(np.abs(y-my-.0105*u*u*smile+.002)<max(px*.62,.0028));im[k]=(110,30,36);k=sk&(np.abs(u)<.6)&(np.abs(y-my-.0105*u*u*smile+.002+max(px*1.1,.005))<px*.55);im[k]=(206,110,100)
    return d
if __name__=='__main__':
    ST=dict(shL=(2,0,-15),shR=(2,0,15),elL=(-12,0,0),elR=(-12,0,0));BE=lambda k:mix2(ST,dict(waist=(38,0,0),neck=(-6,0,0),shL=(6,0,-20),shR=(6,0,20),elL=(-62,-74,0),elR=(-62,74,0),drop=.10,root=(0,-.10,0)),k)
    TC=camera(30,8,205,(0,-.02,0));o=[]
    for ps,w in((kman(dict(BE(0))),0),(kman(BE(.5)),0),(kman(BE(1.)),0),(lady(ST),1),(kman(dict(ST,sit=1,hipL=(-88,0,0))),0)):
        d=trim(faceit(render(ps,TC,w=250,h=430,aon=10),who='fskin' if w else 'skin'),bool(w),1.);o.append((d['im'],d['m']))
    show(o,'/home/claude/px/vid/yellowlunch/t/p.png',2)
