"""arm targets by optimisation; prints poses"""
from khead import *
from scipy.optimize import minimize
def ptw(P,q,n,kid):
    P=ks(P) if kid else dict(dict(sc=.95,sx=.86),**P);return poser(P)(np.array([q,q]),n)[0]
def solve(P,s,target,kid,x0,reach=(.355,.03,.0)):
    sd='L' if s>0 else 'R'
    def f(a):
        A=dict(P);A['sh'+sd]=(a[0],0,s*a[1]);A['el'+sd]=(a[2],s*a[3],0);h=ptw(A,(s*reach[0],reach[1],reach[2]),'h_skinc',kid);return 900*((h-target)**2).sum()+.00002*((a-np.array(x0))**2).sum()
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500));a=r.x;h=dict(P);h['sh'+sd]=(a[0],0,s*a[1]);h['el'+sd]=(a[2],s*a[3],0);print(sd,a.round(1),f(a));return h
def arms(G,M,gx0=(-50,-6,-10,-20)):
    for s in(1,-1):
        kn=ptw(G,(s*.135,-.33,.085),'h_trou',1);G=solve(G,s,kn+np.array([0,.012,0]),True,gx0)
    for s in(1,-1):
        w=ptw(G,(s*.215,.12,.02),'h_shirt',1);M=solve(M,s,w,False,(-35,-8,-60,-40))
    return G,M
