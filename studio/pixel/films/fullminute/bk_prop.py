"""hospital doors sliding open; medicine bottle with its spoon"""
from ppl import *
import time;t0=time.time();T='t' in sys.argv;AO=5 if T else 16
Q.update(bluew=hx('06122a 0c2042 14305e 1e447c 2c5c9c 4278b8 6296ce 8cb4de b6d0ec dce8f6 f8fbff'),glas=hx('0c3446 14506a 22708c 3890a8 5caec0 88cad4 b4e0e4 d8f0f0 f2fbfa ffffff ffffff'),redc=hx('4a0410 7a0c1c aa1828 d02c34 ea5048 f8806c fcac94 ffd0bc ffe8dc fff6f0 ffffff'),amb=hx('2a0c04 4a1a06 6e2c0a 964410 be6018 dc8228 f0a444 fac470 fde0a4 fff2d4 ffffff'))
def hosp(o):
    a=.52*o;P=[(cat(BX(-2,-.62,FL,1.8,-.05,.05),BX(.62,2,FL,1.8,-.05,.05),BX(-.62,.62,.62,1.8,-.05,.05)),None,Q['bluew'],'x','fac'),(BX(-2,2,FL-.05,FL,-3,4.5),None,Q['grey'] if 'grey' in Q else Q['steel'],'x','floor'),(cat(BX(-.66,-.60,FL,.66,-.07,.09),BX(.60,.66,FL,.66,-.07,.09),BX(-.66,.66,.60,.66,-.07,.09)),None,Q['white'],'x','frame')]
    P.append((BX(-1.4,1.4,.80,1.12,.05,.13),None,Q['white'],'x','sign'))
    for s in(-1,1):
        x0,x1=sorted((s*(.01+a),s*(.60+a)));P.append((cat(BX(x0,x0+.045,FL,.60,-.03,-.0),BX(x1-.045,x1,FL,.60,-.03,-.0),BX(x0,x1,.55,.60,-.03,0.),BX(x0,x1,FL,FL+.09,-.03,0.)),None,Q['steel'],'gloss','dfr%d'%s));P.append((BX(x0+.04,x1-.04,FL+.08,.56,-.022,-.012),None,Q['glas'],'gloss','pane%d'%s))
    # inside: warm lit room, bed, oxygen point, drip stand
    P.append((cat(BX(-1.5,1.5,FL,1.4,-2.3,-2.25),BX(-1.5,-1.45,FL,1.4,-2.3,-.05),BX(1.45,1.5,FL,1.4,-2.3,-.05)),None,Q['mint'],'x','in'));P.append((cat(rbox(-.42,.42,-.52,-.34,-2.1,-.75,.05,4),rbox(-.26,.26,-.36,-.20,-2.1,-1.80,.06,4)),None,Q['white'],'cloth','matt'));P.append((rbox(-.44,.44,-.50,-.29,-1.62,-.72,.05,4),None,Q['sky'],'cloth','blan'))
    P.append((cat(rbox(-.46,.46,-.60,-.10,-2.20,-2.14,.02,3),*[cyl((x,FL,z),(x,-.5,z),.022) for x in(-.38,.38) for z in(-2.0,-.85)]),None,Q['steel'],'gloss','bed'));P.append((rbox(-.60,.60,.16,.34,-2.25,-2.20,.02,3),None,Q['ivory'],'x','rail'));P.append((cat(cyl((.18,.08,-2.15),(.18,.30,-2.15),.035),ball((.18,.02,-2.15),(.045,.06,.045))),None,Q['forest'],'gloss','oxy'));P.append((cyl((-.22,.16,-2.18),(-.22,.34,-2.18),.03),None,Q['sun_'],'gloss','suc'))
    P.append((cat(cyl((.54,FL,-1.75),(.54,.42,-1.75),.014),cyl((.44,.42,-1.75),(.64,.42,-1.75),.010)),None,Q['steel'],'gloss','pole'));P.append((rbox(.40,.50,.14,.40,-1.78,-1.72,.02,3),None,Q['sky'],'gloss','bag'));return P
def bottle():
    th=np.linspace(0,2*np.pi,48,endpoint=False);f=lambda L:loft([np.stack([r*np.sin(th),np.full(48,y),r*np.cos(th)],1) for y,r in L])
    B=f([(.60,.12),(.56,.125),(.50,.15),(.44,.225),(.36,.25),(-.36,.25),(-.40,.235),(-.41,.20)]);C=f([(.80,.14),(.79,.155),(.62,.155),(.61,.14)]);C=cat(C,cyl((0,.78,0),(0,.795,0),.150,40));L=f([(.24,.257),(.235,.2575),(-.24,.2575),(-.245,.257)])
    S=[(rbox(-.07,.07,-.02,.02,.0,.62,.018,4),None,Q['white'],'gloss','spoon')];sp=loft([np.stack([.62+.16*r*np.sin(th),np.full(48,-.39+y),.35+.12*r*np.cos(th)],1) for y,r in((.0,.35),(.02,.75),(.06,.95),(.09,1.0))]);hd=rbox(.70,1.25,-.32,-.29,.31,.39,.014,4)
    liq=loft([np.stack([.62+.14*r*np.sin(th),np.full(48,-.31+y),.35+.105*r*np.cos(th)],1) for y,r in((-.004,1.),(.0,1.),(.001,.02))]);return [(B,None,Q['amb'],'gloss','glass'),(C,None,Q['white'],'gloss','cap'),(L,None,Q['white'],'x','lab'),(cat(sp,hd),None,Q['sky'],'gloss','spn'),(liq,None,Q['berry'],'gloss','liq')]
if __name__=='__main__':
    o={};HC2=camera(0,3,196,(0,.10,-.2));o['h']=[]
    for q in(0,1) if T else np.linspace(0,1,8):
        d=render(hosp(q),HC2,aon=AO,aol=.5,edge=.03);nm=np.array(d['names']+[''])[d['pid']];im=np.where(d['m'][...,None],d['im'],0).astype(np.uint8);dp=render([p for p in hosp(q) if not p[4].startswith('pane')],HC2,aon=4,aol=.5,edge=.03) if q<1 or 1 else d;k=np.char.startswith(nm,'pane');im[k]=(im[k]*.45+dp['im'][k]*.55).astype(np.uint8);o['h'].append(dict(im=im,sg=proj(HC2,np.array([(-1.4,1.12,.13),(1.4,.80,.13)]))[:,:2]))
    d=render(bottle(),camera(-14,14,170,(.30,.12,0)),aon=AO,aol=.4,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o['bot']=dict(im=np.where(d['m'][...,None],d['im'],0).astype(np.uint8),m=d['m'],lab=(nm=='lab'))
    pickle.dump(o,open(ME+'a/prop.pkl','wb'));print(time.time()-t0,o['h'][0]['sg']);cv2.imwrite(ME+'t/h.png',np.concatenate([o['h'][0]['im'],o['h'][-1]['im'],o['bot']['im']],1)[...,::-1])
