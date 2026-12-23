from hp import *
SLV={'oa':hx('1e0a10 3c121a 5e1e26 822e32 a24440 be5f50 d68068 e8a488 f4c8ac fce6d2'),'ra':hx('0c1028 161e44 243262 364a82 4e66a0 6c86bc 90a8d2 b4c8e6 d6e4f4 f4faff')}
def sleeve(kind,R,c,ext,w,h,lx=1,cut=-.40,**kw):
    m,r,I=build(sub=1,**kw);cc=(r.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.085,m.faces[cc<cut],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(.028*np.sin(al*17+((v-wr)@lat)*5)+.016*np.sin(al*33+1)+.045*np.exp(-((al-cut+.05)/.055)**2))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3);a,b=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a,b,process=False)
    IR,t,N,P=cast(q,R,np.asarray(c,float),ext,w,h);M=t>=0;A=ao(IR,t,N,P,.5,14,1);L=nrm(np.array([-.48*lx,.60,.64]));X=P@R+c;al=(X-wr)@u;v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A+(.05*np.sin(((X-wr)@lat)*60) if kind=='oa' else .035*np.sin(al*95))*M;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=SLV[kind][np.clip(np.floor(v*10+bb*.75),0,9).astype(int)];z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
    for dy,dx in((0,1),(1,0)):e|=M&(np.roll(z,(dy,dx),(0,1))-z>.08)
    im[e]=(20,10,22);return im.astype(np.uint8),M
