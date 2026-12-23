"""resus bay at night: bottle-green tiles, mustard curtain; the driver flat on the trolley, a doctor (hijab) with one hand on his belly"""
from wardx import *
import wardx as WX
AA='/home/claude/px/vid/woodenbelly/a/';TT='/home/claude/px/vid/woodenbelly/t/'
V_['apri']=hx('06120e 0b1f18 123024 1b4433 285a45 3a7259 528b70 72a58a 98c0a8 c0dac8 e8f4ea');V_['dado']=hx('0a0e10 141c1e 20302e 2e4440 3e5a54 54746c 709086 90aca2 b2c8c0 d4e2dc f4faf6')
V_['cur']=hx('2a1204 482208 6c380c 925212 b67020 d09036 e4ae54 f2c87a fae0a6 fef0ce fffbee');V_['navy']=hx('4a3a34 6a564a 8a7462 a8927c c4ae96 d8c6ae e8dac4 f2e8d8 faf4ea ffffff ffffff')
PL_['sea']=hx('14081e 241034 381c4e 502c6a 6a4086 8658a0 a074b8 ba94cc d2b6de e6d6ee f8f0fa')
FLN=hx('1c0a06 34140c 4e2010 6c3016 8c441e a85c2c c07a42 d49a62 e6ba88 f4dab6 fef4e2');TRO=hx('0a0c12 12161e 1c222c 28303c 363f4e 485262 5e6878 788292 98a0ae bcc2cc e4e8ec');SOCKS=PL_['linen']
OLV=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8);HR=hx('050406 0a080c 110e14 1a161d 251f27 322a33 443a43 5a4e57 766a72 988c92 bcb2b6')
RAW['h_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>-.012)&(c[:,1]<np.interp(np.abs(c[:,0]),[0,.05,.085,.12],[.600,.625,.668,.66])+.03*(c[:,2]<0))),lambda v:.016+.006*ss_(v[:,1],.10,.0),8)
WX.BA=14
MANP=dict(sc=1.,sx=1.,root=(0,.045,-.10),rroot=(-85,0,0),waist=(12,0,0),neck=(8,-22,3),hipL=(-4,0,-3),hipR=(-4,0,3),knL=(5,0,0),knR=(4,0,0),anL=(24,0,-6),anR=(24,0,8),shR=(4,0,18),elR=(-22,0,0),shL=(4,0,-20),elL=(-20,0,0))
def trs(P):
    m=RAW['h_trou'];q=trimesh.Trimesh(m.vertices,m.faces[m.triangles_center[:,1]<.050],process=False);q.remove_unreferenced_vertices();v=np.asarray(q.vertices,float);return (trimesh.Trimesh(poser(P)(v,'h_trou'),q.faces,process=False),v,TRO,'cloth','h_trou')
def patient(P):return [pose('h_skinc',P,OLV,'skin','skin'),pose('h_hair',P,HR,'hair','hair'),pose('h_brow',P,HR*.3,'x','brow'),trs(P),pose('h_boot',P,SOCKS,'cloth','sock'),pose('h_shirt',P,FLN,'cloth','flan')]
BY=.205
def docp(P,o):
    D_=dict(root=(.52,FL_+.90,-.06),rroot=(0,-90,0),waist=(36,0,0),neck=(-2,14,0),sc=.98,sx=.88,shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0));t=bel(P,.0,BY,o);n=-beln(P,0,BY);D_=hold2(D_,t,'R',(-.8,-.05,-.55),n);return dict(D_,shL=(-34,0,-14),elL=(-34,0,0),twL=70.)
def flannel(d):
    """checked shirt, and its wooden twin: planks run along the body"""
    nm=np.array(d['names']+['']);k=nm[d['pid']]=='flan';A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];v=d['v'].copy();c=np.zeros(k.shape)
    for q,s,w,a in((x,.052,.26,-.16),(y,.052,.26,-.16),(x+.026,.052,.07,.16),(y+.026,.052,.07,.16)):c+=a*((q/s-np.floor(q/s))<w)
    h,w=k.shape;bb=BBt(h,w);pl=FLN;im=pl[np.clip(np.floor(np.clip(d['v']+c,0,.999)*11+bb*.8),0,10).astype(int)]
    WD=hx('1a0a04 321606 4e260c 6c3a14 8c5220 a86c30 c28a46 d8a862 eac686 f8e0ae fff4d8');pk_=np.floor(x/.036);n=vn(np.stack([x*1.,y*.10+pk_*3.1,z*.5],-1),190,4);n2=vn(np.stack([x,y*.18+pk_*1.7,z*.4],-1),70,9);g=np.minimum(np.abs(x/.036-pk_),1-np.abs(x/.036-pk_))
    vv=d['v']+.075*n+.06*np.sin((x*60+n2*3.2+y*3)*4)+.10*(np.sin(pk_*7.7))*.6-.30*(g<.055);
    for kx,ky in((.028,.26),(-.062,.13),(.10,.36),(-.02,.40)):r=np.hypot((x-kx),(y-ky)*.62);vv=np.where(r<.012,d['v']-.22+.10*np.sin(r*1500),vv)
    wd=WD[np.clip(np.floor(np.clip(vv+.04,0,.999)*11+bb*.8),0,10).astype(int)]
    d['ovm']=np.zeros((h,w),bool);d['ovc']=np.zeros((h,w,3));return k,im,wd
def bay_(P,D_,cam,aon,face=dict(),edge=.02):
    ps=ward()+hbed()+patient(P)+(doc(D_) if D_ else []);d=render(ps,cam,aon=aon,aol=.3,edge=edge,pls=PLW);k,fl,wd=flannel(d);m=c=None
    for who,kw in([('dskin',dict(brow=.4,bd=False))] if D_ else [])+[('skin',dict(dict(o=.5,mouth=.5,brow=-1.),**face))]:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:q=d['ovm'];m|=q;c[q]=d['ovc'][q]
    out=[]
    for tex in(fl,wd):
        m2,c2=m.copy(),c.copy();m2|=k;c2[k]=tex[k];d['ovm'],d['ovc']=m2,c2;o=lay3(d,cam);out.append(np.clip(o['f']*1.+o['s']*.8,0,255).astype(np.uint8))
    r=np.clip(o['r'],0,255).astype(np.uint8);A=d['A'];f=lambda x,y,off=0:proj(cam,bel(P,x,y,off)[None])[0,:2]
    return dict(im=out[0],wd=out[1],r=r,k=k,mlcd=o['mlcd'],lcd=o['lcd'],A=A.astype(np.float32),pt=f(0,BY),m=d['m'])
CC=camera(62,30,700,(.02,.14,-.16));CM=camera(62,20,212,(.20,.34,-.40));CF=camera(60,40,760,(.0,.115,-.74))
if __name__=='__main__':
    a=sys.argv[1];q=5 if 'q' in sys.argv else 11;o=[];P=dict(MANP)
    if a=='pose':pickle.dump([docp(P,x) for x in(.115,.060,.026)],open(AA+'dp.pkl','wb'))
    DPS=pickle.load(open(AA+'dp.pkl','rb'))
    if a=='mid':
        for i in((2,) if q==5 else (0,1,2)):o.append(bay_(P,DPS[i],CM,q));print(time.time()-t0,flush=True)
        if q>5:o.append(bay_(P,None,CM,q))
    if a=='close':
        for i in((2,) if q==5 else (0,1,2)):o.append(bay_(P,DPS[i],CC,q,edge=.008));print(time.time()-t0,flush=True)
    if a=='solo':
        for f in([dict()] if q==5 else [dict(o=.45,mouth=.35),dict(o=.0,mouth=.6),dict(o=.45,mouth=.8)]):o.append(bay_(P,None,CM,q,f));print(time.time()-t0,flush=True)
    if a=='face':
        for f in([dict(o=.9,mouth=.4)] if q==5 else [dict(o=.95,mouth=.25),dict(o=.95,mouth=.8),dict(o=.5,mouth=.9),dict(o=0.,mouth=.7),dict(o=.6,mouth=.1)]):o.append(bay_(P,None,CF,q,f,edge=.006));print(time.time()-t0,flush=True)
    if o:
        pickle.dump(o,open(AA+a+'.pkl','wb'));cv2.imwrite(TT+a+'.png',np.concatenate([z[k] for z in o for k in(('im','wd') if q==5 else ('im',))]+[o[-1]['wd']],1)[...,::-1])
