"""the ward inside the chart: a pop-up book. paper pages, a paper lamp, a paper table with two boxes, a flap in the floor"""
from oset import *
A=[a for a in sys.argv[1:] if a!='test'];AL=not A
CP=camera(-14,31,119,(.045,.62,.75))
FW,FD,WH=1.08,1.62,2.18                   # half width of the page, floor depth, wall height
HX=(.10,.74,.98,1.44)                      # hole x0 x1 z0 z1
WN=(.02,.72,1.02,1.80)                     # window x0 x1 y0 y1
PB=hx('081c40 0c2a5c 10397a 164a98 1e5cb4 2a70cc 3c86de 569cea 78b4f2 a0ccf8 d0e8fe');ORA=hx('401002 5c1a04 7e2806 a2380a c44c10 de601a f07828 f8923e fcac5e fec88a ffe8c8')
def tbox(x,y,z,w,h,d,pal,s=1.):
    """medicine box, white with a band round it"""
    return [(rbox(x-w/2,x+w/2,y,y+h,z-d/2,z+d/2,.008*s,3),None,K_['white'],'x','bxw'),(rbox(x-w/2-.004*s,x+w/2+.004*s,y+h*.10,y+h*.34,z-d/2-.004*s,z+d/2+.004*s,.006*s,3),None,pal,'x','bxb'),(rbox(x-w/2-.003*s,x+w/2+.003*s,y+h*.90,y+h*.955,z-d/2-.003*s,z+d/2+.003*s,.004*s,3),None,pal,'x','bxt')]
def book(k=1.,trap=0.,fix=False,items=True):
    """k 0 shut .. 1 the back page stands up"""
    a=lp(-90,8,k);R=rot(-a if 0 else 0,0,0);R=rot(90-lp(0,82+8,k)*1.0,0,0)
    P=[];x0,x1,z0,z1=HX;F_=lambda *b:BX(*b)
    P.append((cat(rbox(-FW-.05,FW+.05,-.10,-.055,-.04,FD+.05,.02,3)),None,K_['red'],'x','cov1'))
    pg=[F_(-FW,x0,-.055,0,0,FD),F_(x1,FW,-.055,0,0,FD),F_(x0,x1,-.055,0,0,z0),F_(x0,x1,-.055,0,z1,FD)];P.append((cat(*pg),None,K_['pap'],'x','floor'));P.append((cat(F_(x0,x1,-.056,-.05,z0,z1)),None,K_['dark'][:5].repeat(3,0)[:11],'x','pit'))
    f=mv(rbox(x0+.006,x1-.006,-.012,.004,0,z1-z0-.012,.004,2),rot(-trap,0,0),(0,0,z0+.004));P.append((f,None,K_['pap'],'x','flap'))
    # back page with a window cut out, hinged at z=0
    a,b,c,e=WN;W_=[F_(-FW,a,0,WH,-.05,0),F_(b,FW,0,WH,-.05,0),F_(a,b,0,c,-.05,0),F_(a,b,e,WH,-.05,0)];Rw=rot(lp(90,-4,k),0,0);g=lambda m:mv(m,Rw)
    P.append((g(cat(*W_)),None,K_['pap'],'x','wall'));P.append((g(rbox(-FW-.05,FW+.05,-.04,WH+.05,-.095,-.052,.02,3)),None,K_['red'],'x','cov2'));P.append((g(F_(a-.01,b+.01,c-.01,e+.01,-.051,-.046)),None,K_['pap'],'x','sky'))
    ln=[]
    for i in range(1,15):
        y=i*.145
        if c-.08<y<e+.08:ln+=[F_(-FW+.08,a-.08,y,y+.007,0,.003),F_(b+.08,FW-.08,y,y+.007,0,.003)]
        else:ln.append(F_(-FW+.08,FW-.08,y,y+.007,0,.003))
    P.append((g(cat(*ln)),None,G_['lav'][3:].repeat(2,0)[:11],'x','rule'));P.append((g(cat(F_(a-.05,a,c-.05,e+.05,0,.03),F_(b,b+.05,c-.05,e+.05,0,.03),F_(a-.05,b+.05,c-.05,c,0,.05),F_(a-.05,b+.05,e,e+.05,0,.03),F_((a+b)/2-.013,(a+b)/2+.013,c,e,-.03,.0),F_(a,b,(c+e)/2-.013,(c+e)/2+.013,-.03,.0))),None,K_['mar'],'x','wfr'))
    if items and k>.25:
        q=ss_(np.array(k),.3,1.);Sq=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*np.array([1,q,1]),m.faces,process=False)
        # paper lamp on a folded arm
        lx,ly,lz=-.50,1.66,.46;P.append((Sq(cat(BX(lx-.02,lx+.02,ly+.17,ly+.21,0,lz+.02),BX(lx-.006,lx+.006,ly+.08,ly+.18,lz-.006,lz+.006))),None,K_['red'],'x','larm'));P.append((Sq(mv(lathe([(.075,.10),(.20,-.10),(.19,-.10),(.07,.09)],10),t=(lx,ly,lz))),None,K_['mar'],'x','lsh'));P.append((Sq(ball((lx,ly-.075,lz),.055)),None,K_['pap'][[10]*11],'flatc','bulb'))
        # paper table
        tx,tz=.62,.42;P.append((Sq(cat(BX(tx-.32,tx+.32,.44,.475,tz-.17,tz+.17),BX(tx-.30,tx-.27,0,.44,tz-.15,tz+.15),BX(tx+.27,tx+.30,0,.44,tz-.15,tz+.15),BX(tx-.27,tx+.27,.16,.185,tz-.15,tz+.15))),None,K_['ind'][3:].repeat(2,0)[:11],'x','tab'))
        for sx,p in((-.15,PB),(.15,ORA if fix else PB)):P+=[(Sq(m[0]),)+m[1:] for m in tbox(tx+sx*(1.12 if fix else 1),.475,tz,.20,.27,.11,p)]
        if fix:P.append((Sq(BX(tx-.012,tx+.012,.475,.70,tz-.15,tz+.15)),None,K_['mar'],'x','div'))
        # empty paper chair by the bed
        cx,cz=-.02,.66;P.append((Sq(cat(BX(cx-.12,cx+.12,.24,.265,cz-.12,cz+.12),BX(cx+.10,cx+.12,.26,.58,cz-.12,cz+.12),*[BX(cx+i*.105-.012,cx+i*.105+.012,0,.24,cz+j*.105-.012,cz+j*.105+.012) for i in(-1,1) for j in(-1,1)])),None,K_['scr'][2:].repeat(2,0)[:11],'x','chr'))
    P.append((BX(-6,6,-.16,-.10,-5,5),np.asarray(BX(-6,6,-.16,-.10,-5,5).vertices)*np.array([1,1,.12]),G_['lav'][:9],'wood','desk'));return P
PLP=[((-.50,1.55,.50),1.35,.15),((1.7,3.0,2.6),2.9,.25),((-1.7,2.6,2.6),3.3,.35)]
def layp(d):
    e=d['e'];o={};p=np.array(d['names']+[''])[d['pid']]
    for k,L,c,amb in(('l',d['PL'][0]*1.7,(1.15,.80,.44),(0,0,0)),('n',d['PL'][1]*1.2,(.34,.46,.86),(.20,.22,.46)),('d',d['PL'][2]*1.5,(.86,.80,.70),(.36,.35,.40))):
        a=pal_(d,(.16 if k!='d' else .06)+.62*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));q=(p=='bulb')|(p=='lsh')
        if k=='l':a[p=='bulb']=(255,236,170);a[p=='lsh']=a[p=='lsh']*.6+np.array([150,90,20])
        a[e]=a[e]*.1+np.array([8,4,16])*(k!='l');o[k]=np.clip(a,0,255).astype(np.uint8)
    o['sky']=p=='sky';o['floor']=p=='floor';o['wall']=p=='wall';o['bulb']=p=='bulb';return o
def rnd(parts,cam,w=300,h=520):d=render(parts,cam,w=w,h=h,aon=AO,aol=.25,edge=.014,pls=PLP,line=(14,8,20));o=layp(d);o['m']=d['m'];return o,d
fl=lambda o,w:np.clip(o['l']*float(w[0])+o['n']*float(w[1])+o['d']*float(w[2]),0,255).astype(np.uint8)
Pj=lambda *p:proj(CP,np.array(p,float))[:,:2]
if 'book' in A or AL:
    o={};K=(0,.5,1.) if T else (0,.12,.28,.46,.64,.80,.92,1.);o['open']=[]
    for k in K:o['open'].append(rnd(book(k),CP)[0]);print(k,round(time.time()-t0,1),flush=True)
    o['trap']=[rnd(book(1.,a),CP)[0] for a in((100,) if T else (100,70,35))];o['fix']=rnd(book(1.,0,True),CP)[0]
    a,b,c,e=WN;Rw=rot(-4,0,0);ww=lambda x,y:Rw@np.array([x,y,-.046]);o['win']=Pj(ww(a,e),ww(b,e),ww(b,c),ww(a,c));o['lamp']=Pj((-.50,1.60,.46))[0];o['bed']=Pj((-.55,0,.50))[0];o['hole']=Pj((HX[0],0,HX[2]),(HX[1],0,HX[2]),(HX[1],0,HX[3]),(HX[0],0,HX[3]));o['tab']=Pj((.62,.62,.42))[0];o['u']=119.
    save('pop',o);pic('pop',[fl(o['open'][0],(0,0,1)),fl(o['open'][len(K)//2],(0,0,1)),fl(o['open'][-1],(1,1,0)),fl(o['open'][-1],(0,1,0)),fl(o['trap'][0],(.3,0,1)),fl(o['fix'],(.4,0,1))],1.0)
CB=camera(-17,15,330,(.0,.30,.0))
BW,BH,BD=.34,.50,.20
def shelf(fix=False):
    P=[(rbox(-1.3,1.3,-.05,0,-.42,.42,.012,3),None,K_['ind'][3:].repeat(2,0)[:11],'x','top'),(BX(-1.3,1.3,-.30,-.05,.36,.40),None,K_['ind'][2:].repeat(2,0)[:11],'x','tfr'),(BX(-3,3,-1.6,2.4,-1.05,-1.0),None,K_['pap'],'x','wall'),(cat(*[BX(-3,3,-1.4+i*.17,-1.392+i*.17,-1.0,-.998) for i in range(23)]),None,G_['lav'],'x','rule'),(BX(-1.3,1.3,-1.2,-.30,-.42,.30),None,K_['aub'][:8],'x','und')]
    if fix:P.append((rbox(-.022,.022,0,.62,-.30,.30,.01,2),None,K_['mar'],'x','div'))
    return P
if 'box' in A or AL:
    o={};xa,xb=-.215,.215;L=tbox(xa,0,0,BW,BH,BD,PB);Rr_=tbox(xb,0,0,BW,BH,BD,PB);Fx=.26;R2=tbox(Fx,0,0,BW,BH,BD,ORA);L2=tbox(-Fx,0,0,BW,BH,BD,PB)
    o['two'],_=rnd(shelf()+L+Rr_,CB);print('two',time.time()-t0,flush=True);o['one'],_=rnd(shelf()+L,CB);b,_=rnd(Rr_,CB);o['b']=b;o['fix'],_=rnd(shelf(True)+L2+R2,CB)
    fq=lambda x:proj(CB,np.array([(x-BW/2,BH,BD/2),(x+BW/2,BH,BD/2),(x+BW/2,0,BD/2),(x-BW/2,0,BD/2)]))[:,:2];o['qa'],o['qb'],o['qa2'],o['qb2']=[fq(x) for x in(xa,xb,-Fx,Fx)];save('box',o);pic('box',[fl(o['two'],(0,1,0)),fl(o['two'],(0,0,1)),fl(o['one'],(0,0,1)),fl(o['b'],(0,0,1)),fl(o['fix'],(.3,0,1))],1.2)
