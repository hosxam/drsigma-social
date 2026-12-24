"""her, on the edge of her bed tonight: cramps, basin; and calm in the hospital chair"""
import sys;sys.path.insert(0,'/home/claude/px/vid/oldscar')
from her0 import *
HERE='/home/claude/px/vid/oldscar/'
C_.update(hij=hx('2a1030 44204a 623468 804a86 9c64a0 b482b6 c89eca dabadc ead4ec f6eaf6 ffffff'),dress=hx('02201c 06342e 0c4c42 146658 1e8270 36a08a 5cbaa2 8ad0ba b4e4d2 daf4ea ffffff'),
 wall=hx('1a0c14 2e141e 46202a 602e36 7c4040 98564c b06e5a c68a70 daaa8e ecccb4 faeade'),low=hx('140a16 241224 381c34 4e2a46 66385a 804c70 9a6488 b484a2 ceaac0 e4cede f6ecf2'),
 tile=hx('1c1410 32241a 4c3626 684c34 866444 a27e58 ba9870 d0b48e e2ceb0 f2e6d2 fffaf0'),bed=hx('0c1430 142048 1e3064 2c4482 3e5c9e 5678b6 7496ca 98b4dc bcd0ea dee8f6 ffffff'))
A=sys.argv[1:];t0=time.time()
def basin(c,r=.13):return [(lathe([(.001,-.075),(r*.62,-.075),(r*.72,-.06),(r,.0),(r*1.08,.004),(r*1.08,.012),(r*.97,.010),(r*.66,-.055),(.001,-.058)],44,None,c),None,hx('08263a 0e3a54 16526e 226c8a 3488a4 50a2ba 74bace 9ed2de c4e6ec e4f6f8 ffffff'),'gloss','basin')]
f=A_+'ladyp.pkl'
if os.path.exists(f):PP=pickle.load(open(f,'rb'))
else:
    B0=dict(SITB,waist=(16,0,0),neck=(14,4,0));PP={}
    for k,w,n in((0,14,10),(1,30,20),(2,46,26)):
        q=dict(B0,waist=(w,0,0),neck=(n,4,0));q=handbel(q,'R',-.035,.17,.045);q=handbel(q,'L',.045,.13,.045);PP[k]=q
    pickle.dump(PP,open(f,'wb'))
nb=lambda P,**k:lady(P,preg=False,feet=False,shoe=C_['low'],**k)
base=room_()+ntable()
CMD=camera(-32,8,330,(.16,.36,.12));CWD=camera(-26,12,216,(.20,.20,0))
if 'q' in A:
    o=[go(base+nb(PP[0]),CWD,5),go(base+nb(PP[1]),CMD,5),go(base+nb(PP[2]),CMD,5)];showl(o,'t/lady.png');print(time.time()-t0)
else:
    o={};bs=basin((.13,.12,.50));o['wide']=[go(base+nb(PP[k]),CWD,10,o=e,brow=b) for k,e,b in((0,1.,-.2),(1,.4,-1.),(2,0.05,-1.))];print(time.time()-t0,flush=True)
    o['med']=[go(base+nb(PP[k]),CMD,10,o=e,brow=b,mouth=m) for k,e,b,m in((0,1.,-.3,0),(1,.3,-1.,.4),(2,.05,-1.,.6))];print(time.time()-t0,flush=True)
    V=dict(PP[2],waist=(50,0,0),neck=(34,0,0));o['vom']=[go(base+nb(dict(V,neck=(n,0,0),waist=(w,0,0)))+bs,CMD,10,o=.05,brow=-1.,mouth=.6) for n,w in((26,44),(34,52))]
    pickle.dump(o,open(A_+'lady.pkl','wb'));showl(o['wide']+o['med']+o['vom'],'t/lady.png',1.);print(time.time()-t0)
