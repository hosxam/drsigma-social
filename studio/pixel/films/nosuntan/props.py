"""hand, organs close up, carriers, ferritin ball, red cells"""
from gate import *
IR=hx('1a0602 38100a 5e1e0c 8a3410 b45016 d87222 f09640 fab868 fed69a fff0cc ffffff')
def lump(c,r,s=0):m=trimesh.creation.icosphere(3);v=np.asarray(m.vertices);return trimesh.Trimesh(v*(1+.09*vn(v,2.2,30+s))[:,None]*r+np.array(c),m.faces,process=False)
def pic(parts,cam,w,h,aon=14,aol=.05,edge=.008):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=aol,edge=edge,pls=[((-.4,.7,.8),1.2,.25),((.5,-.2,.8),.8,.2)]);im,nm=fin(d);return im,d['m']
YL=hx('1c0c34 301858 4a2880 663ca4 8456c2 a276d8 be9ae8 d6bcf2 e8d8fa f6eefe ffffff')
def truck(full):
    """transferrin: a little carrier with two seats for iron"""
    P=[(cat(rbox(-.15,.10,-.035,.0,-.06,.06,.012,3)),None,YL,'gloss','bed'),(cat(rbox(.095,.17,-.035,.095,-.055,.055,.02,4)),None,YL,'gloss','cab'),(BX(.110,.158,.040,.078,.050,.057),None,G['post'],'flatc','win'),(cat(BX(-.15,-.14,0,.03,-.06,.06),BX(-.035,-.025,0,.03,-.06,.06),BX(.082,.092,0,.03,-.06,.06)),None,YL,'x','sep')]
    for x in(-.10,.02,.125):P.append((cyl((x,-.045,.045),(x,-.045,.072),.030,24),None,P2['dark'],'gloss','wh'));P.append((cyl((x,-.045,.070),(x,-.045,.076),.012,16),None,G['white'],'x','hub'))
    for i,x in enumerate((-.0875,.0285)):
        if i<full:P.append((lump((x,.045,0),.046,i),None,IR,'gloss','fe'))
        else:P.append((cat(cyl((x,.0,0),(x,.012,0),.036,24)),None,G['iron'],'x','seat'))
    return P
def ferr():
    """ferritin: a hollow ball of protein, cut open, packed with iron"""
    r=np.random.default_rng(3);n=150;i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i;S=np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1);k=~((S[:,2]>.35)&(np.hypot(S[:,0]-.1,S[:,1])<.74));C=hx('02201e 04383a 085458 0e7478 1a969a 34b6b4 5ed0c8 90e4da c0f4ea e6fcf6 ffffff')
    P=[(cat(*[ball(p*.20,(.026,)*3) for p in S[k]]),None,C,'gloss','sh')];Q=[]
    while len(Q)<48:
        p=r.uniform(-.15,.15,3)
        if np.linalg.norm(p)<.142 and all(np.linalg.norm(p-q)>.046 for q in Q):Q.append(p)
        elif r.random()<.0005:break
    return P+[(cat(*[lump(q,.031,j%5) for j,q in enumerate(Q)]),None,IR,'gloss','fe')]
def rbc(pal):
    pr=[(0,.016),(.03,.018),(.055,.030),(.080,.036),(.098,.026),(.104,0),(.098,-.026),(.080,-.036),(.055,-.030),(.03,-.018),(0,-.016)];th=np.linspace(0,2*np.pi,48,endpoint=False);m=loft([np.stack([r*np.cos(th),r*np.sin(th),np.full(48,y)],1) for r,y in pr]);R=rot(-38,18,0);return [(trimesh.Trimesh(np.asarray(m.vertices)@R.T,m.faces,process=False),None,pal,'gloss','rb')]
def main_():
    o={};c0=camera(-24,14,330,(0,.01,0));o['truck']=[pic(truck(k),c0,130,80) for k in(0,1,2)];o['ferr']=pic(ferr(),camera(-6,6,430,(0,0,0)),220,220,aol=.08)
    c1=camera(0,0,240,(0,0,0));o['rbc']=[pic(rbc(np.clip(hx('3a3040 564a5c 74687a 92869a b0a6b6 c8c0cc dcd6de ece8ec f6f4f6 ffffff ffffff')*(1-k)+hx('2c0408 500a12 7a121c a41e26 c83032 e04a42 f06c58 fa9478 fcbca0 fee0cc ffffff')*k,0,255).astype(np.uint8)),c1,56,56) for k in np.linspace(0,1,6)]
    o['pile']=[pic([(cat(*[lump((r_.uniform(-.55,.55)*(1-y*1.6),y*.62-.27,r_.uniform(-.1,.1)),.045,j%5) for j in range(int(90*k)) for y in [r_.random()**1.6*k]]),None,IR,'gloss','fe')],camera(0,8,280,(0,0,0)),330,200,10) for k in(1.,.8,.6,.42) for r_ in [np.random.default_rng(7)]]
    KW=dict(w=300,h=520,aon=22,aol=.03)
    o['panc']=[(lambda s:(s['im'],s['m']))(sprite([('pancreas','.','pancreas','lobe')],ext=.38,cen=tuple(PC_),yaw=y,pitch=4,**KW)) for y in(-12,)];o['liver']=[(lambda s:(s['im'],s['m']))(sprite([('liver','.','liver','lobe')],ext=.44,cen=tuple(LC_),yaw=-8,pitch=4,**KW))]
    pickle.dump(o,open(A_+'props.pkl','wb'),4);return o
from organ import sprite
PC_=np.concatenate([m.vertices for n,m in O._load('pancreas')]);PC_=(PC_.min(0)+PC_.max(0))/2;LC_=np.concatenate([m.vertices for n,m in O._load('liver')]);LC_=(LC_.min(0)+LC_.max(0))/2
if __name__=='__main__':
    o=main_();I=[o['truck'][2],o['truck'][0],o['ferr'],o['rbc'][0],o['rbc'][5],o['pile'][0],o['pile'][3],o['panc'][0],o['liver'][0]];c=np.full((520,1500,3),(24,30,50),np.uint8);x=0
    for im,m in I:
        h,w=m.shape;y=0
        if x+w>1500:break
        c[y:y+h,x:x+w][m]=im[m];x+=w
    cv2.imwrite(HERE+'t/props.png',c[...,::-1])
