from boy import *
import cot
for b in list(cot.SCA):cot.SCA[b]=np.eye(3)*1.0
SPL=66;PAL[SPL]=hx('4a4660 747294 a09fc0 c6c6de e2e3f0 f4f5fb ffffff')
# ankle bumps (inner and outer malleolus) added to the rest mesh
_n=np.asarray(trimesh.Trimesh(V0,FBODY,process=False).vertex_normals);_pose=pose
def _bump():
    o=np.zeros(len(V0))
    for s in(1,-1):
        x=V0[:,0]*s;ax=2.215
        for side,yc,zc,a in((-1,-7.50,.10,.125),(1,-7.60,-.12,.080)):
            k=(np.sign(x-ax)==side)&(x>0);o+=k*a*np.exp(-((V0[:,1]-yc)/.17)**2-((V0[:,2]-zc)/.17)**2)
    return _n*o[:,None]
BMP=_bump()
def pose(*a,**k):
    V,I=_pose(*a,**k);R=I['RW']
    for sd in 'LR':m=(V0[:,0]>0)==(sd=='L');V[m]+=(BMP[m]*1.0)@R['lowerleg02.'+sd].T
    return V,I
import boy;boy.pose=pose
# ---- standing, seen from behind; left leg shortened by k
TO=8.
def heels(k,scale=84,aon=14):
    L=1-.052*k;P=dict(STAND);a=np.radians(9.2*k)
    P.update(ulL=(.035,-1,.02),llL=(-.02,-1,-.05),ulR=(-.035,-1,.02),llR=(.02,-1,-.05),ftL=((.16,-np.sin(a),np.cos(a)),(0,np.cos(a),np.sin(a))),ftR=((-.16,0,1),(0,1,0)),toeL=TO*k)
    S,I=kid(P,parts='legs',l=L,ln=2);V=I['V'];y0=V[np.unique(F_LEG)][:,1];sd=V0[np.unique(F_LEG)][:,0];c=(0,-4.62,0);d,q=shotB(S,scale,c,R=rot(180,2.5),aon=aon);a=rgb(d);R=rot(180,2.5);pj=lambda p:((np.asarray(p,float)-c)@R.T*scale*[1,-1,1]+[150,260,0])[:2]
    u=np.unique(F_LEG);VL=V[u][sd>0];VR=V[u][sd<0];hl=VL[(VL[:,2]<-.25)&(VL[:,1]<-6)];hr=VR[(VR[:,2]<-.25)&(VR[:,1]<-6)];a['hl']=pj(hl[hl[:,1].argmin()]);a['hr']=pj(hr[hr[:,1].argmin()]);a['toeL']=VL[:,1].min();a['toeR']=VR[:,1].min();a['anL']=pj(I['HD']['foot.L']);a['anR']=pj(I['HD']['foot.R']);return a
# ---- left ankle from the inner side, foot to the right
RA=rot(58,6);SA_=122
PA=dict(STAND);PA.update(ulL=(.06,-1,.02),llL=(.0,-1,-.03),ftL=((.10,0,1),(0,1,0)))
def ankle(hand=None,off=(0,0,0),splint=False,aon=14,scale=SA_):
    S,I=kid(PA,parts='legs',ln=2,side='L',rolled=.10);S.F=S.F;V=I['V'];an=I['HD']['foot.L'];c=an+np.array([0,1.02,.42]);
    F=F_LEG[V0[F_LEG].mean(1)[:,0]>0];u=np.unique(F);r=V0[u];k=(np.abs(r[:,1]+7.16)<.2);q=u[k];p=q[(V0[q][:,0]-.35*V0[q][:,2]).argmin()];pt=V[p]     # inner shin over the growth plate
    tr=trimesh.Trimesh(V,F,process=False);nrml=np.asarray(tr.vertex_normals)[p]
    if hand:hand(S,pt+np.array(off),nrml)
    if splint:
        v,f,a=sub(V,F,np.c_[V0,np.zeros(len(V0))],3);k=((a[:,1]<-4.25)&((a[:,2]<1.15)|(a[:,1]>-7.35)))[f].all(1);m=trimesh.Trimesh(v,f[k],process=False);back=ss(-a[:,2],-.35,.35)*(a[:,1]>-7.6)+ss(-a[:,1],7.75,8.0);m.vertices=m.vertices+np.asarray(m.vertex_normals)*(.10+.11*np.clip(back,0,1))[:,None];trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=30);S.add(np.asarray(m.vertices)*[1,-1,1],m.faces,a,12)
    d,q=shotB(S,scale,c,R=RA,aon=aon);pid=d['pid'];v=d['v'].astype(float)/255;PT=q['part'];A=q['A']
    if splint:
        k=PT==12;y=A[...,1];z=A[...,2];t=y*3.1+.55*z+.25*np.sin(np.arctan2(z,A[...,0]-2.2)*1);w=t%1;b=light(q['N'],q['ao'],.03*scale*(w*.8+.25*vn(A[...,:3],14.,4)),.02,.22,.52);b=b-.13*(w<.10)+.05*(w>.86);pid[k]=SPL;v[k]=np.clip(b+.02*np.sin(z*60)*np.sin(y*60),0,.99)[k];e=edges(q['P'],q['m'],.10*scale)&k;pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8)
    a=rgb(d);pj=lambda p:((np.asarray(p,float)-c)@RA.T*scale*[1,-1,1]+[150,260,0])[:2];a['pt']=pj(pt);a['y']=A[...,1].astype(np.float16);a['part']=PT.astype(np.int8);a['z']=A[...,2].astype(np.float16);a['x']=A[...,0].astype(np.float16);return a
CR,CU,CZ=RA[0],RA[1],RA[2];cw=lambda r,u,z:nrm(CR*r+CU*u+CZ*z);co=lambda r,u,z:CR*r+CU*u+CZ*z
def thumb(S,p,n):
    """right hand: fingers wrap behind the calf, thumb pad on the inner shin"""
    ahand(S,'R',p+co(.0,.0,.13),'finger1-3.R',cw(-.62,-.10,-.78),cw(-.55,.10,.83),cw(-.50,.40,-.5)*-1,curl=[0,34,34,36,40],thumb=[cw(.7,-.1,.5),cw(.8,-.35,.1),cw(.75,-.5,-.3)],sleeve=.5)
def splinted(V,F):
    v,f,a=sub(V,F,np.c_[V0,np.zeros(len(V0))],3);k=((a[:,1]<-4.25)&((a[:,2]<1.15)|(a[:,1]>-7.35)))[f].all(1);m=trimesh.Trimesh(v,f[k],process=False);back=ss(-a[:,2],-.35,.35)*(a[:,1]>-7.6)+ss(-a[:,1],7.75,8.0);m.vertices=m.vertices+np.asarray(m.vertex_normals)*(.10+.11*np.clip(back,0,1))[:,None];trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=30);return m,a
if __name__=='__main__' and 'bake' in sys.argv:
    pickle.dump([heels(k) for k in np.linspace(0,1,6)],open('a/heels.pkl','wb'));o=dict(leg=ankle(),spl=ankle(splint=True),th=[])
    for q in(1,.6,.3,.1,0):o['th'].append(ankle(thumb,off=co(-1.25*q,-.25*q,.22*min(1,q*3))))
    o['th2']=ankle(thumb,off=co(0,.0,-.05));pickle.dump(o,open('a/ankle.pkl','wb'))
elif __name__=='__main__':
    o=[heels(1,aon=6)]+[(globals().update(TO=x),heels(1,aon=6))[1] for x in(-14,)]+[ankle(aon=6),ankle(thumb,aon=6),ankle(splint=True,aon=6)]
    for a in o[:2]:print(a['hl'],a['hr'],a['toeL'],a['toeR'])
    print(o[2]['pt']);cv2.circle(o[2]['im'],tuple(int(x) for x in o[2]['pt']),4,(0,255,0),1)
    cv2.imwrite('p.png',np.concatenate([np.where(a['m'][...,None],a['im'],90) for a in o],1)[...,::-1].astype(np.uint8))
