"""the throat clinic in the hospital: he sits, the doctor (hijab, white coat) brings the pen torch up"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
from ent0 import *
E_=dict(mint=hx('04201e 08322e 0e4842 165f56 22776a 33907f 4aa895 68bfab 90d4c1 bce7d8 e6f8f0'),navy=hx('060a1c 0c142e 142044 1e305e 2a4278 3a5890 5070a6 6c8cbc 90acd0 bcd0e6 e8f0fa'),cob=hx('050a26 0a1440 10205c 182e7c 22409e 3058be 4a76d4 6e98e4 98b8ee c4d8f6 eef4fc'),peach=hx('4a1e10 6e301a 924628 b45e3a ce7a52 e2966e f0b08e f8c8ac fcdcc8 feeee2 ffffff'))
Q['cob']=E_['cob'];WHO['D']=dict(sk=SKH,hj=E_['peach'],dr=E_['navy'],sc=.98,sx=.82)
YSK=hx('2c1010 522219 7e3e2a a45c3c c27a50 da9868 ecb688 f7cfa6 fde3c4 fff2dc fffaf0')
SGN=(-.20,.44,.98,1.15)
def room_():
    P=[(BX(-2.2,2.2,FL_-.05,FL_,ZW,2.),None,U_['lino'],'floor','floor')];a,b,y0,y1=-1.02,-.30,.52,1.50
    P.append((cat(BX(-2.2,a,.30,2.4,ZW-.06,ZW),BX(b,2.2,.30,2.4,ZW-.06,ZW),BX(a,b,.30,y0,ZW-.06,ZW),BX(a,b,y1,2.4,ZW-.06,ZW)),None,E_['mint'],'wall','wall'));P.append((BX(-2.2,2.2,FL_,.30,ZW-.06,ZW),None,E_['navy'],'wall','dado'));P.append((BX(-2.2,2.2,.27,.33,ZW,ZW+.025),None,PL_['linen'],'x','rail'))
    P.append((cat(BX(a-.045,a,y0-.045,y1+.045,ZW-.05,ZW+.03),BX(b,b+.045,y0-.045,y1+.045,ZW-.05,ZW+.03),BX(a,b,y1,y1+.045,ZW-.05,ZW+.03),BX(a-.08,b+.08,y0-.05,y0,ZW-.05,ZW+.08),BX((a+b)/2-.012,(a+b)/2+.012,y0,y1,ZW-.05,ZW)),None,PL_['linen'],'x','win'));P.append((BX(a-.02,b+.02,y0-.02,y1+.02,ZW-.09,ZW-.08),None,PL_['linen'],'x','tsky'))
    P.append((BX(SGN[0],SGN[1],SGN[2],SGN[3],ZW,ZW+.03),None,E_['navy'],'x','sign'));P.append((cat(BX(.05,1.3,.62,.66,ZW,ZW+.22)),None,PL_['linen'],'x','shelf'))
    for i,(x,h,c) in enumerate(((.20,.15,'rasp'),(.36,.20,'teal'),(.52,.13,'sun'),(.70,.18,'rasp'),(.86,.16,'teal'))):P.append((cyl((x,.66,ZW+.11),(x,.66+h,ZW+.11),.052,24),None,U_[c],'gloss','jar%d'%i));P.append((cyl((x,.66+h,ZW+.11),(x,.68+h,ZW+.11),.056,24),None,PL_['linen'],'x','lid%d'%i))
    # the tall chair behind him
    P.append((cat(rbox(-.40,.06,-.45,.40,-.36,-.24,.05,5),rbox(-.28,-.06,.44,.62,-.35,-.25,.04,5)),None,U_['burg'],'gloss','chair'));return P
lerp_=lambda a,b,k:a*(1-k)+b*k
def ppl_(k,ph=0):
    HP=dict(root=(-.17,-.10,-.02),rroot=(0,20,0),neck=(-10*k,6,0),waist=(-2,0,0),sc=1.,sx=.88,twL=0.,twR=0.,shL=(2,0,-10),elL=(-20,0,0),shR=(0,0,10),elR=(-20,0,0))
    h=man(HP,'cob','ash',YSK)
    f=poser(HP);mo=f(np.array([[0,.728,.135]]),'h_skinc')[0]
    DP=base('D',root=(.40,-.02,.10),rroot=(0,-62,0),neck=(8,6,0),waist=(4,0,0),shL=(2,0,-12),elL=(-22,0,0),shR=(2,0,12),elR=(-14,0,0));R0=rot(*DP['rroot']);tgt=np.array([.10,.60-.22*(1-k),.30]);sh=f(np.array([[.150,.592,.0]]),'h_shirt')[0]+np.array([.040,.012,.045]);tgt=lerp_(np.array([.16,.30,.30]),sh,k);rel=(tgt-np.array(DP['root']))@R0
    DP=hands_(DP,R=(tuple(rel),(.45,.10,.95),(.05,-1.,.15)))
    d,_=doctor(DP);g=hpt(DP,'R');dr=mo-g;dr/=np.linalg.norm(dr);tor=cyl(tuple(g-dr*.03),tuple(g+dr*.115),.010,16);tip=cyl(tuple(g+dr*.115),tuple(g+dr*.125),.012,16)
    return h+d,g,mo
CE=camera(-4,4,330,(.10,.52,0))
if __name__=='__main__':
    bg=room_();o=[];n=4 if 't' in sys.argv else 13
    for k,m in ((0.,0.),(.5,.12),(1.,.22)):
        P,a,b=ppl_(k);q=shot(bg+P,CE,(('skin',dict(brow=.6,mouth=m)),('fskinD',dict(brow=.2))),aon=n,g=(1.15,.95));q['tip']=proj(CE,np.array([a]))[0,:2];q['mo']=proj(CE,np.array([b]))[0,:2];q['sign']=proj(CE,np.array([(SGN[0],SGN[3],ZW+.03),(SGN[1],SGN[2],ZW+.03)]))[:,:2];o.append(q);print(k,time.time()-t0,flush=True)
    pickle.dump(o,open(A_+'ent.pkl','wb'));cv2.imwrite(HERE+'t/ent.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
