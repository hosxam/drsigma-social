from scen import *
import time
o=[];T=time.time()
def add(im,n=''):
    global T
    if isinstance(im,tuple):im=im[0]
    print(len(o),n,round(time.time()-T,3));o.append(im);T=time.time()
L=loopim(seqf('swell',1),.4,glow=.5,tw=5)
add(strip(0.,150,2));add(strip(.5,230,2,1.,L));add(strip(1,None,0));add(strip(1,None,1));add(L);add(loopim(seqf('slide',.3),1.))
add(loopim(seqf('chok',1),2.,dusk=.6,vein=1.,art=.4));add(pipe(1.,0,0,pin=.0));add(pipe(1.3,1.,1.,((170,.4),)));add(face(1.,1,0,.55,bg=FBD));add(face(1.,.7,1.,tube=1,flow=1,pale=.2,bg=FBH));add(face(1.,.4,1.3,op=1,pale=.5,sweat=1))
im=knot(1,8);add(im);im=TBL.copy();bottle(im,150,240,1.5);add(im);im=FBH.copy();bag(im,1.);add(im);add(theatre(1,1.));add(room(LD['wide'][0],1));add(room(LD['med'][2],1));add(room(LD['vom'][1],1));
pad=lambda a:cv2.resize(a,(300,520),interpolation=0)
add(pad(dive(1,.6)[:520]));add(pad(dive(1,1,1)[340:]));add(body(1,1,1,1,1,1)[:,90:390]);add(ct(1,5,1)[:,:]);add(ct(1,4))
R=[]
for i in range(0,24,8):
    r=[(np.pad(a,((0,max(0,520-a.shape[0])),(0,0),(0,0)))[:520] if a.shape[1]==300 else cv2.resize(a,(300,520),interpolation=0)) for a in o[i:i+8]];R.append(np.concatenate(r+[r[0]*0]*(8-len(r)),1))
cv2.imwrite(A_+'../t/t1.png',np.concatenate(R,0)[...,::-1])
