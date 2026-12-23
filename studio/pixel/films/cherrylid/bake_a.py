"""anatomy frames"""
import sys,os,pickle,numpy as np,cv2,time
import endo as E,sect as S
A='/home/claude/px/vid/cherrylid/a/';t0=time.time()
def dump(n,o):pickle.dump(o,open(A+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
sm=lambda k:k*k*(3-2*k)
def sl(d):return dict(im=d['im'],hole=d.get('hole'),lid=d['lid'])
def endo():
    o={}
    o['fly']=[sl(E.render(0,fold=-.25,pitch=40+66*sm(k),cen=(0,14-8*k,26*(1-k)**1.2),scale=4.6+.8*k)) for k in np.linspace(0,1,16)]
    o['sw']=[sl(E.render(k,fold=-.25+.05*k,pitch=106,cen=(0,6,0))) for k in np.linspace(0,1,12)]
    o['pu']=[sl(E.render(1,fold=-.2*(1-k),push=k,pitch=106,cen=(0,6,0))) for k in np.linspace(0,1,7)]
    dump('endo',o)
def sect():
    f=lambda d:dict(im=d['im'],air=np.packbits(d['air']),lid=d['lid']);o={}
    for nm,c in(('A',(190.,.75,6.28)),('B',(400.,.40,6.17))):
        S.setup(*c);o['fold'+nm]=[f(S.frame(0,-.25+1.25*k)) for k in np.linspace(0,1,8)];o['sw'+nm]=[f(S.frame(k,-.25+.05*k)) for k in np.linspace(0,1,8)];o['pr'+nm]=[f(S.frame(1,-.2*(1-k),k,k)) for k in np.linspace(0,1,8)];o['bk'+nm]=[f(S.frame(1,-.2*(1-k),.85*k,0,k)) for k in np.linspace(0,1,6)]
    dump('sect',o)
def film():
    """side film of the neck, made from the same cut"""
    S.setup();d=S.frame(1,-.2);im=np.zeros((S.h,S.w));g=S.gf;n=S.n3;sk=S.poly(S.SKO);air=d['air'];D=S.edt(sk);v=np.where(sk,.36+.10*np.clip(D/60,0,1),.03);v[air]=.10;px=S.px
    bone=lambda pts:S.poly(pts)
    for i in range(9):
        y=7.08-.265*i;z=-.045-.004*i;k=bone([(z-.16,y+.105),(z+.12,y+.115),(z+.135,y-.09),(z-.16,y-.10)]);v[k]=.74;e=k&(S.edt(k)<3);v[e]=.92
    for pts in([(1.12,6.33),(1.27,6.42),(1.325,6.36),(1.31,6.22),(1.22,6.165),(1.12,6.20)],[(1.43,6.955),(1.10,6.985),(.72,6.99),(.70,6.945),(1.10,6.945),(1.40,6.86)],[(1.405,6.82),(1.47,6.82),(1.455,6.655),(1.42,6.655)],[(1.285,6.40),(1.335,6.41),(1.325,6.525),(1.295,6.525)],[(.585,6.115),(.635,6.10),(.63,6.045),(.585,6.035),(.565,6.07)]):k=bone(pts);v[k]=.85
    k=bone([(.10,8.6),(1.38,8.6),(1.415,7.45),(1.20,7.37),(.80,7.36),(.46,7.30),(.22,7.26),(.02,7.30),(-.3,7.5)]);v[k]=.72+.05*S.n1[k];T=S.poly(S.tongue());v[T]=.42;v[d['lid']]=.60;v=g(v,1.1)+.035*n+.02*S.n2;p=S.hx('02060c 0a1826 183248 2e546e 507e98 82aabc b6d2da e4f2f4 ffffff');im=p[np.clip(np.floor(np.clip(v,0,.99)*9+S.b*.8),0,8).astype(int)].astype(np.uint8);dump('film',dict(im=im,lid=d['lid']))
def hero():
    sys.path.insert(0,'/home/claude/px/mesh');import organ as O;from organ import hx,P_;import trimesh
    os.chdir('/home/claude/px/mesh');c0=np.array([-.0035,.665,.035]);L=[('larynx','thyroid|cricoid','cart','cartilage'),('larynx','aryt|cornic','bone','cartilage'),('trachea','VH_M_trachea$','lung','wet'),('trachea','VH_M_tracheal_cartilage','cart','cartilage')]
    LEA=hx('4a2420 74403a a06054 c4867a dea89a eec4b4 f8dccc fdeee2 fffaf4 ffffff ffffff');GRE=hx('04180c 0a2e14 12481c 1c6426 2e8432 4aa444 72c060 9cd886 c6ecb0 e8fadc ffffff');CHE=hx('2a0008 480410 6e0616 960e1a be1a24 dc2a2e f04a3e fa7258 ffa284 ffd4c0 ffffff');o=dict(leaf=[],green=[],red=[])
    def go(sw,yaw,pal):
        v=E.lid(sw,0,-.12)/1000+c0;O._C['lidx']=[('lidx',trimesh.Trimesh(v,E.EP.faces,process=False))];d=O.sprite([('lidx','.',pal,'wet')]+L,w=300,h=520,ext=.108,cen=(-.0035,.672,.035),yaw=yaw,pitch=12,aon=14,aol=.012,edge=.0035);return d
    for i,yaw in enumerate(np.linspace(-32,82,14)):
        for nm,sw,p in(('leaf',0,LEA),('green',0,GRE)):
            d=go(sw,yaw,p);im=d['im']
            if nm=='green':
                k=d['pid']==0;P=d['P'].astype(float);x=P[...,0]+.0035;y=P[...,1]-.665;ve=k&((np.abs(x)<.0006)|((np.abs(((y-np.abs(x)*.75)/.0052)%1-.5)<.075)&(y>.004)));im[ve]=np.clip(im[ve]*1.35+34,0,255)
            o[nm].append(dict(im=im,m=d['m'],lid=d['pid']==0))
    for sw in np.linspace(0,1,9):d=go(sw,18,np.array([a+(b-a)*min(1,sw*1.6) for a,b in zip(LEA,CHE)]));o['red'].append(dict(im=d['im'],m=d['m'],lid=d['pid']==0))
    dump('hero',o)
B=dict(endo=endo,sect=sect,film=film,hero=hero)
if __name__=='__main__':
    for k in(sys.argv[1:] or B):B[k]()
    L=lambda n:pickle.load(open(A+n+'.pkl','rb'));e,s,f,h=[L(n) for n in B];o=[e['fly'][i]['im'] for i in(0,3,6,9,12)]+[e['sw'][9]['im'],s['prB'][4]['im'],s['bkA'][5]['im'],f['im']]+[np.where(q['m'][...,None],q['im'],40) for q in(h['leaf'][0],h['green'][7],h['leaf'][13],h['red'][5],h['red'][8])]
    while len(o)%7:o.append(o[0]*0)
    cv2.imwrite('/home/claude/px/vid/cherrylid/ref/ba.png',np.concatenate([np.concatenate(o[i:i+7],1) for i in range(0,len(o),7)])[...,::-1].astype(np.uint8))
