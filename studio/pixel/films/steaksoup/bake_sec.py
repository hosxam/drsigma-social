"""lengthwise cut of the gullet: windpipe in front (left), aorta behind (right). own gap per side, a pale growth in the wall"""
import sys
src=open('/home/claude/px/vid/battery/bake_sec.py').read().split("BURNP=")[0]
src=src.replace("D=wv*78","D=wv*78;GAP=g").replace("def base(extra):","def base(gL,gR):").replace("g=gap(extra);s=np.abs(X-XC)","g=np.where(X>XC,gR[:,None],gL[:,None]);s=np.abs(X-XC)").replace("gg=gap(extra)[min(519,y0),0]","gg=(gR if sd>0 else gL)[min(519,y0)]")
exec(src)
import time,pickle
A_='/home/claude/px/vid/steaksoup/a/';T_='/home/claude/px/vid/steaksoup/t/'
GP=hx('5a2c38 966058 c49080 e2b8a0 f4d8c0 fdeeda fffaf0')
gt,_,_=cells(HH,260,8.5,8.5,GP,(86,40,56),21,jit=.42,nuc=(2.0,3.1,[(70,24,74),(96,36,92),(120,54,104)],1.))
y=np.arange(HH).astype(float);GY=292
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def shape(g,s):          # height the mass pushes into the tunnel
    w=.55 if s<0 else 1.;gg=np.clip(g*1.35-(.45 if s<0 else 0),0,1)
    e=np.exp(-np.abs((y-GY-(8 if s<0 else 0))/(30+34*gg))**2.6);k=e*gg*(1+.13*np.sin(y*.21+s)+.09*np.sin(y*.47+2*s));return k*(27 if s>0 else 19),e*gg
R0=18
def sect(g=0.,by=None,bw=0.,bh=34.,wide=None,ph=0.,lazy=0.):
    pL,eL=shape(g,-1);pR,eR=shape(g,1);r0=(R0+2.2*np.sin(y*.035+ph)+1.2*np.sin(y*.09+ph*2)) if wide is None else wide+3*np.sin(y*.021+ph)+1.5*np.sin(y*.06+1)
    G=[]
    for s,p,e in((-1,pL,eL),(1,pR,eR)):
        f=np.clip(p/(27 if s>0 else 19)*(1.04 if g>.9 else 1.),0,1)*(1 if s>0 else .93);q=r0*(1-f)+(3.6+1.8*np.sin(y*.31+s)*(1-f))*f
        if by is not None:
            b=np.exp(-np.abs((y-by)/bh)**2.7)*bw;q=np.maximum(q,b*(1-.93*np.clip(e*1.3,0,1)))
        G.append(gaussian_filter(q,1.6))
    im,w=base(*G);S_=np.abs(X-XC);gg=np.where(X>XC,G[1][:,None],G[0][:,None]);d=S_-gg
    if g>0:
        for s,p,e in((-1,pL,eL),(1,pR,eR)):
            dep=(p*1.05+34*e*np.clip(g*1.1,0,1))[:,None]+3.2*n2+1.6*n1;k=((X>XC) if s>0 else (X<=XC))&(d>=0)&(d<dep)&(e[:,None]>.06)
            t=gt[(Y.astype(int)+(90 if s>0 else 0))%HH,np.clip(d,0,259).astype(int)].astype(float);sh=np.clip(1.06-.0045*d,.7,1.1)*(1+.05*n2);im[k]=np.clip(t*sh[...,None],0,255).astype(np.uint8)[k]
            q=k&(d>dep-2.0);im[q]=(120,34,56);q=k&(d<2.2);im[q]=(255,240,224);q=k&(d>=2.2)&(d<3.4);im[q]=(150,96,100)
            r=np.random.default_rng(3 if s>0 else 9)               # few new vessels
            for j in range(4):
                y0=GY+r.uniform(-34,34);x0=XC+s*(G[1 if s>0 else 0][int(y0)]+r.uniform(12,30));z=np.hypot(X-x0,(Y-y0)*.8);z=np.where(k,z,99);im[z<3.6]=(70,8,20);im[z<2.6]=(196,44,48)
    if lazy>0:              # tired muscle: washed out
        k=(w>.50)&(w<1.);u=im[k].astype(float);m=u.mean(1,keepdims=True);im[k]=np.clip((u*.35+m*.65)*np.array([.96,.92,1.08])*.92+18,0,255).astype(np.uint8)
    return im.astype(np.uint8),[a.astype('f4') for a in G]
if __name__=='__main__':
    T0=time.time()
    if sys.argv[1]=='t':
        o=[sect(.0)[0],sect(.55)[0],sect(.55,190,43)[0],sect(1.)[0],sect(0,wide=40,lazy=1)[0]];print(time.time()-T0);cv2.imwrite(T_+'sec.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=.72,fy=.72,interpolation=3));cv2.imwrite(T_+'sec1.png',cv2.resize(np.concatenate([a[100:430,90:380] for a in(o[2],o[3])],1)[...,::-1],None,fx=2.4,fy=2.4,interpolation=0))
    else:
        o={};o['grow']=[sect(g) for g in np.linspace(0,.6,13)];o['by']=np.linspace(-50,206,27);o['bol']=[sect(.6,b,43) for b in o['by']];o['close']=[sect(g) for g in np.linspace(.6,1.,13)];o['stuck']=[sect(g,206,43) for g in np.linspace(.6,1.,13)]
        o['lazy']=[sect(0,wide=40,lazy=1,ph=p) for p in np.linspace(0,2*np.pi,8,endpoint=False)];pickle.dump(o,open(A_+'sec.pkl','wb'),4);print(time.time()-T0)
