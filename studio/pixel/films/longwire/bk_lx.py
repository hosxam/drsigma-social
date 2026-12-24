"""voice box from above (front of the neck at the bottom, his left on screen right). real cartilage, moving cords"""
from anat import *
os.chdir('/home/claude/px')
from kit import noise,polyd,ramp,cells
os.chdir('/home/claude/px/mesh')
W_,H_=330,560;EXT=.0540;C_=(-.0018,.655,.0405);R=nview(0,90);A=dict(R=R,c=C_,ext=EXT,w=W_,h=H_);pr=proj(**A);S=H_/EXT
MID=-.0018;AC=np.array([MID,.654,.0510])
Y,X=np.mgrid[0:H_,0:W_].astype(float);n1=noise(H_,W_,1.1,2);n2=noise(H_,W_,4,5);n3=noise(H_,W_,13,6);B=bb(H_,W_)
MU=hx('2a0618 52102a 80243c a83e4e c8605e e0887a f2b09a fcd6c0');DP=hx('0a0312 160720 280e30 3e1840 582650');CO=hx('6a3a48 a8747a d8b0a6 f2dcc8 fdf4e4 fffffa')
def ary(sd,vp):
    """sd +1 his left; vp = vocal process distance from the midline (m)"""
    o=G('hra/larynx.glb','arytenoid_cartilage_%s|corniculate_cartilage_%s'%(('L','L') if sd>0 else ('R','R')));m=cat(o);v=np.asarray(m.vertices).copy();piv=np.array([MID+sd*.0085,.655,.0330]);tip0=np.array([MID+sd*(.0045 if sd>0 else .0024),.652,.043]);tip1=np.array([MID+sd*vp,.652,.0425])
    a0=math.atan2(*(tip0-piv)[[0,2]]);a1=math.atan2(*(tip1-piv)[[0,2]]);a=(a1-a0);d=v-piv;c,s=math.cos(a),math.sin(a);v=np.stack([d[:,0]*c+d[:,2]*s,d[:,1],-d[:,0]*s+d[:,2]*c],1)+piv;d=tip0-piv;t=np.array([d[0]*c+d[2]*s,d[1],-d[0]*s+d[2]*c])+piv;return trimesh.Trimesh(v,m.faces,process=False),t
def frame_(r,l):
    aR,tR=ary(-1,r);aL,tL=ary(1,l);d=scene([(cat(G('hra/larynx.glb','thyroid')),PL['lar'],.25),(aR,MU,.45),(aL,MU,.45)],R,np.array(C_),EXT,W_,H_,aol=.012,aon=8,edge=.008);im=d['im'];hit=d['m']
    a,b,c=pr(AC)[0],pr(tR)[0],pr(tL)[0];ary0=min(b[1],c[1])
    th=np.arctan2(X-a[0],a[1]-Y+1e-6);rr=np.hypot(X-a[0],Y-a[1]);inn=(Y<a[1]+8)&(((X-a[0])/182)**2+((Y-a[1]+128)/152)**2<1)
    fib=np.sin(th*46+1.2*np.sin(rr*.05)+n2*.5);base=ramp(np.clip(.50+.11*fib+.03*n1+.04*n3-.16*np.clip(np.abs(th)-.55,0,1)-.10*np.clip((a[1]-190-Y)/60,0,1),0,.99),MU,.85)
    out=ramp(np.clip(.36+.05*n3+.10*np.sin(np.hypot((X-a[0])*.9,Y-a[1]+128)*.085+n3*.4)-.0008*np.abs(X-a[0]),0,.99),hx('0c0418 1c0a2c 301444 48205a 643070 86488a'),.9);base[~inn]=out[~inn];e=inn&~(cv2.erode(inn.astype(np.uint8),np.ones((5,5)))>0);base[e]=(214,130,140);o=np.where(hit[...,None],im,base).astype(np.uint8)
    # false folds: soft ridges outside the cords
    gb=(b[0]*.5+c[0]*.5,ary0-34)                           # back of the gap
    pl=np.array([a+[-1,0],b+[5,0],(b[0]+3,gb[1]+16),gb,(c[0]-3,gb[1]+16),c+[-5,0],a+[1,0]]);k=np.zeros((H_,W_),np.uint8);cv2.fillPoly(k,[np.round(pl).astype(np.int32)],1);gap=k>0
    for t,sd in((b,-1),(c,1)):
        dv=(X-(a[0]+(t[0]-a[0])*np.clip((Y-a[1])/(t[1]-a[1]),0,1)))*sd;ven=~gap&~hit&(dv>14)&(dv<23)&(Y>t[1]-6)&(Y<a[1]-6)&(B+.5<np.clip(1.1-np.abs(dv-17)/7,0,1));o[ven]=(o[ven]*.45).astype(np.uint8)
    dep=np.hypot(X-(a[0]*.5+gb[0]*.5),(Y-(a[1]+gb[1])*.5));ri=np.sin(dep*.34+n2*.3);g=ramp(np.clip(.34+.22*ri+.10*n2-.004*dep,0,.99),DP,.9);o[gap]=g[gap]
    for t,sd in((b,-1),(c,1)):                              # the cords themselves
        p0=np.array([a[0]+sd*5.5,a[1]+1]);p1=np.array([t[0]+sd*7.5,t[1]-3]);dd,u=polyd(X,Y,[tuple(p0),tuple(p1)]);wd=6.5+4.4*np.clip(u,0,1);k=dd<wd;s=((X-(p0[0]+(p1[0]-p0[0])*u))*sd)/wd;v=.72-.22*s+.06*np.sin(s*9+n2)+.05*n1-.10*(np.abs(u-.5)>.46);kk=dd<wd+1.6;o[kk]=(40,8,28);o[k]=ramp(np.clip(v,0,.99),CO,.8)[k]
    for i in(1,2):                                          # arytenoid mounds sit on top
        q=d['pid']==i;o[q]=im[q]
    r2=((X-165)/230)**2+((Y-270)/300)**2;o=np.clip(o*np.clip(1.25-.55*r2,.25,1)[...,None],0,255).astype(np.uint8);return dict(im=o,gap=gap,a=a,b=b,c=c)
if __name__=='__main__':
    op=np.linspace(.0001,.0050,9);D=dict(ok=[frame_(x,x) for x in op],bad=[frame_(x,.0046) for x in np.linspace(.0000,.0050,9)]);pickle.dump(D,open(OUT+'lx.pkl','wb'),4)
    cv2.imwrite(TT+'lx.png',np.concatenate([D['ok'][0]['im'],D['ok'][8]['im'],D['bad'][0]['im'],D['bad'][8]['im']],1)[...,::-1])
