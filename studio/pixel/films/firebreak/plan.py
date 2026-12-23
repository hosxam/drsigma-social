"""the class plan: 8 rows of 5 = 40 children. row 1 is nearest to us (front), row 8 is the back. 38 immune + the boy + her."""
import numpy as np
ROWS,COLS=8,5;DX,DZ=.75,.86;CY,CP=-9,40;P0=64;CEN=(0.,.12,-.35);FY=-.30;ZW=-3.86
def nv(yaw,pitch):y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
R=nv(CY,CP)
def pos(r,c):z=(4.5-r)*DZ;return np.array([(c-3)*DX+.13*z,0.,z])
def px(X):
    """world metres -> pixels on the 300x520 plan canvas (64 px per metre)"""
    q=(np.asarray(X,float)-np.array(CEN))@R.T;return q[...,0]*P0+150,260-q[...,1]*P0
SEATS=[(r,c) for r in range(ROWS,0,-1) for c in range(1,COLS+1)]     # painted back to front
BOY=(4,3);HER=(8,3);IMM=[s for s in SEATS if s not in(BOY,HER)]
LEFT,RIGHT,BEHIND=(4,2),(4,4),(5,3)
OFF=[(5,3),(2,4),(5,2),(3,1),(6,2),(6,5),(7,2),(7,3)]                 # immune children taken away, in this order
PATH=[BOY,(5,3),(5,2),(6,2),(7,2),(7,3),HER]
assert len(SEATS)==40 and len(IMM)==38 and len(IMM)/len(SEATS)==.95 and HER[0]-BEHIND[0]==3
assert all(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a,b in zip(PATH,PATH[1:])) and all(s in OFF for s in PATH[1:-1]) and all(s in IMM for s in OFF) and len(set(OFF))==8
_r=np.random.default_rng(12);LOOKS={};
for r in range(1,9):
    p=list(_r.permutation(range(2,10)))
    for c in range(1,6):LOOKS[r,c]=int(p[c-1])
LOOKS[BOY]=1;LOOKS[HER]=0;GIRLS=(0,3,5,7,9)
_q=[c for c in range(1,6) if LOOKS[4,c]==3 or c==2];_j=[c for c in range(1,6) if (4,c)!=BOY and LOOKS[4,c]==3]
if _j:LOOKS[4,_j[0]]=LOOKS[LEFT]
LOOKS[LEFT]=3;assert LOOKS[LEFT] in GIRLS and sum(v==0 for v in LOOKS.values())==1 and sum(v==1 for v in LOOKS.values())==1
PHS={s:float(_r.uniform(0,9)) for s in SEATS}
