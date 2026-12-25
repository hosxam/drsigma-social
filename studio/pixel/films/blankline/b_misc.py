"""trembling hands, the hand with the pen, his head with the real brain, the new hip on x-ray, his face from the front"""
import sys,os;sys.path.insert(0,'/home/claude/px/vid/blankline')
HERE='/home/claude/px/vid/blankline/';A=sys.argv[1:];q='q' in A
import time,pickle;t0=time.time();QK_=q
def pvw(n,L,bg=(70,60,90)):
    import numpy as np,cv2
    o=[]
    for a,m in L:
        b=a.copy()
        if m is not None:b[~m]=bg
        o.append(b)
    h=max(a.shape[0] for a in o);cv2.imwrite(HERE+'t/'+n+'.png',np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in o],1)[...,::-1]);print(n,round(time.time()-t0,1),flush=True)
def keepit(n,o):
    print('SAVE',n,QK_,open)
    if not QK_:pickle.dump(o,open('/home/claude/px/vid/blankline/a/'+n+'.pkl','wb'))
if 'hands' in A:
    import hcup as HC;from hcup import *
    HC.SLV=hx('08202c 0e3244 16485e 21627a 307e96 459aae 64b4c2 8cccd4 b6e0e4 dcf1f2').astype(np.uint8)
    P=dict(curl={2:(6,10,6),3:(4,10,6),4:(7,12,7),5:(12,14,8),1:(-6,2,4)},spr={2:9,3:2,4:-5,5:-14,1:10},op=(6,-14),flex=0);z=-NN*.86+U_*.50;z/=np.linalg.norm(z);R=Rv(U_,z);o=[]
    d=scene(R,wr+U_*.10+LAT*.02,430/118.,190,430,P,cup=False,lx=-1,aon=5 if QK_ else 16);keepit('hands',d);pvw('hands',[(d['im'],d['m']),(d['im'][:,::-1],d['m'][:,::-1])])
if 'pen' in A:
    import re
    from bake_ph import *
    import bake_ph as Bp
    Bp.WC=hx('1c0a2c 301446 482266 623488 7e4aa8 9864c2 b084d6 c8a6e6 dec8f2 f0e4fa ffffff');Bp.REDP=hx('24040a 460812 700e1a 9c1622 c4242c de4238 f06a54 f89a80 fcc4b0 fee4d8 ffffff');Bp.TAN=(P_['skin'].astype(float)*.55+P_['skindark']*.45).astype(np.uint8)
    d=pen(PC,PS,-1,225,40,55,(-.03,.03,0),(-.10,0,.12),w=420,h=440,ext=3.4,cen=(.55,.12,0));keepit('pen',dict(im=d['im'],m=d['m'],tip=d['tip']));print(d['tip']);pvw('pen',[(d['im'],d['m'])])
if 'head' in A:
    from b_ward import *
    import organ
    P=dict(S_,neck=(4,0,0),shL=(0,0,-10),shR=(0,0,10));cam=camera(-58,4,560,(.0,.74,.01));pl=[((-1.2,1.8,1.4),1.8,.3),((.0,.8,1.2),1.,.3),((1.2,1.2,.2),1.4,.2)]
    a=render(patient(P),cam,aon=5 if QK_ else 14,aol=.2,edge=.02,pls=pl);paint(a,o=.9,brow=.1,bd=False,who='skin');hairy(a);im=pal_(a,.12+.74*a['v'])*np.array([.92,.90,1.]);im[a['e']]=(8,6,16)
    m=cat(*[g for n,g in organ._load('brain') if 'atrium' not in n and re.search('gyrus|lobule|cerebell|pole|pons|medulla|cuneus|operculum',n)]);v=np.asarray(m.vertices,float);w=poser(P)(v,'h_hair')
    b=render([(trimesh.Trimesh(w,m.faces,process=False),v,organ.P_['brain'],'x','brain')],cam,aon=5 if QK_ else 16,aol=.03,edge=.006);yy,xx=np.nonzero(b['m']);im=np.clip(im,0,255).astype(np.uint8)
    keepit('head',dict(im=im,m=a['m'],bi=b['im'].astype(np.uint8),bm=b['m'],v=a['v'].astype(np.float32),c=(float(xx.mean()),float(yy.mean()))));z=im.copy();z[b['m']]=b['im'][b['m']];pvw('head',[(im,a['m']),(z,a['m'])]);print(xx.mean(),yy.mean())
if 'hip' in A:
    from geo import *
    from room import lathe,pal_
    import organ,re
    pel=cat(*[m for n,m in organ._load('pelvis') if re.search('(?i)compact|sacrum|coccyx',n)]);F=[m for n,m in organ._load('knee') if n=='VH_M_femur_L'][0]
    fr=trimesh.Trimesh(np.asarray(F.vertices)*[-1,1,1],np.asarray(F.faces)[:,::-1],process=False);v=np.asarray(F.vertices);hd=v[v[:,1]>.02];top=v[(v[:,0]<.10)&(v[:,1]>.0)];c=(top.max(0)+top.min(0))/2;print('head',c,'troch',hd.max(0),hd.min(0))
    # axis of the shaft
    sh=[v[np.abs(v[:,1]-y)<.006].mean(0) for y in(-.10,-.20)];print('shaft',sh)
    r=.0235;c=np.array([.092,.030,-.012]) if abs(c[1]-.03)>.03 else c;s0=sh[0]+(sh[0]-sh[1])*.95;s1=sh[0]+(sh[1]-sh[0])*.35
    neck=c+(s0-c)*.0;stem=[];n=14
    for i in range(n):
        k0,k1=i/n,(i+1)/n;stem.append(cyl(s0+(s1-s0)*k0,s0+(s1-s0)*k1,.0135*(1-.62*k0),18))
    met=cat(ball(c,(r*.78,)*3),cyl(c,s0,.0075,16),ball(s0,(.0140,.0140,.0140)),*stem);ax=np.array([-.62,.70,.10]);ax/=np.linalg.norm(ax);cu=trimesh.creation.icosphere(4);k=(cu.triangles_center@ax)>.08;cu=trimesh.Trimesh(np.asarray(cu.vertices)*r*1.25+c,np.asarray(cu.faces)[k],process=False)
    k=(F.triangles_center[:,1]<s0[1]+.012)|(F.triangles_center[:,0]>s0[0]-.004);Fc=trimesh.Trimesh(F.vertices,F.faces[k],process=False)
    cam=camera(0,0,880,(.045,-.02,0));BON=hx('0a1826 12283c 1c3c56 2a5470 3c6e8a 5488a2 74a4ba 98c0d0 bcd8e2 dceef2 ffffff');MET=hx('4a5a68 708494 98acb8 bccad2 d8e2e6 eaf0f2 f6fafa ffffff ffffff ffffff ffffff')
    a=render([(pel,None,BON,'x','p'),(fr,None,BON,'x','f'),(Fc,None,BON,'x','g')],cam,aon=5 if QK_ else 14,aol=.05,edge=.006,line=(6,14,26));b=render([(met,None,MET,'gloss','m'),(cu,None,MET,'gloss','c')],cam,aon=4 if QK_ else 10,aol=.05,edge=.004,line=(20,40,60))
    keepit('hip',dict(im=a['im'],m=a['m'],mi=b['im'],mm=b['m'],c=tuple(float(x) for x in proj(cam,c[None])[0,:2])));z=a['im'].copy();z[b['m']]=b['im'][b['m']];pvw('hip',[(z,a['m']|b['m'])],(6,14,26));print(proj(cam,c[None]))
if 'vial' in A:
    from b_ward import *
    cam=camera(-12,16,330,(0,.02,0));GL=hx('10303a 1c4a56 2c6674 448492 64a2ae 88bcc6 acd2d8 cce6e8 e6f4f4 ffffff ffffff');YE=hx('4a2804 7c4a08 b07410 d89a1c f2be34 fcd85c ffec94 fff6c4 fffce6 ffffff ffffff')
    def vial(x,liq,cap):
        b=[(.001,0),(.120,0),(.130,.012),(.130,.24),(.110,.285),(.060,.315),(.060,.355),(.001,.355)];c=[(.001,.350),(.072,.350),(.074,.42),(.066,.43),(.001,.43)]
        return [(lathe([(r,y) for r,y in b if y>.19] if 0 else b[4:],44,None,(x,-.2,0)),None,GL,'gloss','neck'),(lathe([(.001,0),(.120,0),(.130,.012),(.130,.24),(.110,.285),(.001,.285)],44,None,(x,-.2,0)),None,liq,'gloss','body'),(lathe(c,40,None,(x,-.2,0)),None,cap,'gloss','cap'),(lathe([(.1312,.05),(.1312,.20)],60,None,(x,-.2,0)),None,G_['sheet'],'x','lab')]
    pl=[((-.9,1.0,1.1),1.2,.3),((.9,.5,.6),.9,.2),((0,1.4,-.4),1.2,.2)];o={}
    def lt(d):e=d['e'];L=np.minimum(d['PL'][0]*1.4,1.2);a=pal_(d,.15+.68*d['v']+.2*np.minimum(L,1))*(np.array((.46,.50,.60))+q8(L)*np.array((.62,.56,.46)));a[e]=(10,14,22);return np.clip(a,0,255).astype(np.uint8)
    n=5 if QK_ else 14;d=render([(rbox(-.62,.62,-.25,-.20,-.45,.35,.03,4),None,G_['steel'],'gloss','tray'),(BX(-3,3,-.40,-.32,-1.2,2.5),None,G_['low'],'cloth','top'),(BX(-3,3,-.4,3,-1.25,-1.2),None,G_['wall'],'wall','w')],cam,aon=n,aol=.3,edge=.02,pls=pl);o['bg']=lt(d)
    for k,x,l,c in(('a',-.235,YE,G_['coral']),('b',.235,GL,G_['nav'])):d=render(vial(x,l,c),cam,aon=n,aol=.2,edge=.012,pls=pl);o[k]=(lt(d),d['m']);o[k+'c']=tuple(float(v) for v in proj(cam,np.array([(x,-.075,.13)]))[0,:2])
    keepit('vial',o);z=o['bg'].copy()
    for k in 'ab':z[o[k][1]]=o[k][0][o[k][1]]
    pvw('vial',[(z,None)]);print(o['ac'],o['bc'])
