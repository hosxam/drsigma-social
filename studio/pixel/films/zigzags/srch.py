from bake_ph import *
import time
# joints only: cut the mesh work out of build()
s=grip.src;i=s.index("    acc=np.zeros");j=s.index("    tr=lambda nme");s2=s[:i]+s[j:];s2=s2.replace("return m,r,dict(wr=wr,el=el,","m=r=None;return m,r,dict(wr=wr,el=0,")
# cache loads
g0={};exec(s2.replace("curl={","CURL_={",0),g0)
def J_(C,S):
    q=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",s2);g={};exec(q,g);g['SG']=-1;g['CU']=C;g['SP']=S;_,_,I=g['build']();u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);return {k:[(p-I['wr'])@A.T for p in v] for k,v in I['jp'].items()}
t=time.time();r=np.random.default_rng(0)
base={2:(40,44,24),3:(46,52,28),4:(56,62,34),5:(60,64,34)};S={2:1,3:-2,4:-3,5:-6}
x=np.array([14,18,30,4.]);best=(9,x)
for i in range(60):
    y=best[1]+r.normal(0,[14,14,14,12])*(1 if i<30 else .4) if i else x;y=np.clip(y,[-20,-5,-5,-40],[60,50,50,40]);J=J_({**base,1:tuple(y[:3])},{**S,1:y[3]});d=np.linalg.norm(J[1][3]-(J[2][3]*.6+J[3][3]*.4)-0);
    if abs(d-.13)<best[0]:best=(abs(d-.13),y);print(i,round(d,3),y.round(1),J[1][3].round(2),J[2][3].round(2),J[3][3].round(2),flush=True)
print(time.time()-t)
