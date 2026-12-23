from hall import *
RC=camera(16,20,215,(-.12,FY+.33,.0));o=[]
for i in range(12):
    k=i/11;x1=lp(RX[1],-.72,k);R_=math.sqrt(.028**2+(RX[1]-x1)*.0105/math.pi);f=np.linspace(x1+R_*.9,RX[1]-.01,12);P=[(x,FY+.001,RZ[1]) for x in f]+[(x,FY+.001,RZ[0]) for x in f[::-1]];o.append(proj(RC,np.array(P))[:,:2] if i else None)
pickle.dump(o,open(A_+'poly.pkl','wb'))
