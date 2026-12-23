"""her sewing room: shelves of cloth rolls, a sewing machine on a table, the woman (clothed, scarf) sitting beside it"""
import sys
sys.argv,_A=[sys.argv[0]],sys.argv[1:]
from bk_her import *
HERE='/home/claude/px/vid/shirtbutton/'
S_=dict(wall=hx('2a1a30 40284a 583a60 704c74 886088 a07a9c b894b0 ccaec4 dec8d6 eee0e8 faf4f8'),floor=hx('0c1a2a 12263a 1a344c 24445e 325872 446e86 5c869a 7a9eae 9ab8c4 bed2da e2ecf0'),
 tab=hx('24140c 3c2414 563620 70492c 8a5e3a a4764c bc9064 d2ac82 e4c8a4 f2e2c8 fcf6ea'),mach=hx('04201e 083432 0e4c48 16665e 228076 389a8e 58b2a6 82cabe aedfd6 d8f2ec ffffff'),
 hij=hx('062030 0a3044 12465c 1c5e76 2c788e 4492a6 64acbc 8cc6d0 b4dce2 daf0f2 ffffff'),dress=hx('1e0c3a 301658 482478 603698 784cb4 9268cc ac86de c4a6ec dac6f6 eee4fc ffffff'))
RC=[hx('3a0810 5e1018 861c24 ac2e32 cc4a46 e26e64 f0968a f8beb2 fee2dc ffffff ffffff'),hx('3a2004 5c3408 864e0c b06c14 d48e24 ecb044 f8cc70 fee09c fff0c8 fffae8 ffffff'),hx('04241a 083a2a 0e543c 187050 288c66 44a680 6cbe9e 98d4bc c2e8d8 e6f6f0 ffffff'),hx('0a1438 12225a 1c347e 2c4a9e 4264ba 6082d0 84a2e0 acc2ee d0dff8 eef4fe ffffff'),hx('300a28 4c1240 6e1e5c 90307a ae4c96 c66eb0 d892c8 e8b6dc f4d8ee fceffa ffffff')]
WX=-1.0
def shop():
    P=[(BX(-3,3,FLR-.05,FLR,-1.6,3),None,S_['floor'],'floor','floor'),(BX(-3,3,FLR,3,-1.15,-1.05),None,S_['wall'],'wall','wall'),(BX(-3,3,FLR,FLR+.09,-1.05,-1.03),None,C_['lin'],'x','skirt')]
    # shelves with cloth rolls seen end-on
    sh=[];r=np.random.default_rng(4)
    for j in range(4):
        y=.42+j*.24;sh.append(rbox(-1.3,1.5,y-.02,y,-1.05,-.80,.006,2))
        for i in range(13):
            x=-1.2+i*.205+r.uniform(-.01,.01);R_=r.uniform(.066,.088);p=RC[(i*2+j*3)%5];P.append((cyl((x,y+R_,-1.03),(x,y+R_,-.78+r.uniform(0,.03)),R_,30),None,p,'cloth','roll'));P.append((cyl((x,y+R_,-.90),(x,y+R_,-.742),.020,14),None,C_['lin'],'x','core'))
            for q in(.70,.42):P.append((trimesh.creation.annulus(r_min=R_*q-.003,r_max=R_*q+.003,height=.01,sections=26).apply_translation((x,y+R_,-.752)),None,C_['dark'],'x','spir')) if 0 else None
    P.append((cat(*sh,BX(-1.32,-1.29,.2,1.4,-1.05,-.8)),None,S_['tab'],'wood3','shelf'))
    # table
    ty=.06;P.append((rbox(.22,1.35,ty-.045,ty,-.62,.22,.014,3),None,S_['tab'],'wood3','table'));P.append((cat(*[cyl((x,FLR,z),(x,ty-.04,z),.025) for x in(.30,1.28) for z in(-.54,.14)]),None,C_['lin'],'gloss','tleg'))
    # sewing machine, plain
    z=-.22;m=[rbox(.36,1.02,ty,ty+.055,z-.10,z+.10,.02,3),rbox(.86,1.00,ty+.04,ty+.36,z-.075,z+.075,.035,4),rbox(.36,1.00,ty+.26,ty+.38,z-.07,z+.07,.045,4),rbox(.36,.47,ty+.14,ty+.36,z-.06,z+.06,.03,3)]
    P.append((cat(*m),None,S_['mach'],'gloss','mach'));P.append((cat(cyl((.41,ty+.05,z),(.41,ty+.16,z),.006,8),cyl((1.0,ty+.30,z),(1.045,ty+.30,z),.062,26),BX(.37,.46,ty+.055,ty+.062,z-.04,z+.04),cyl((.92,ty+.38,z),(.92,ty+.46,z),.006,8)),None,C_['lin'],'gloss','metal'))
    P.append((cat(cyl((.92,ty+.385,z),(.92,ty+.445,z),.026,16)),None,RC[0],'cloth','spool'));P.append((cat(cyl((.55,ty+.19,z+.068),(.55,ty+.20,z+.074),.0,3)),None,C_['lin'],'x','x')) if 0 else None
    # shirt being sewn: white cloth running off the table edge
    def cl_(u,v):x=lp(.24,.66,u);s=lp(0,.62,v);z=-.20+s if s<.42 else .235+.004*math.sin(x*60);y=ty+.012+.006*math.sin(x*37+s*20)+.004*math.sin(s*55) if s<.42 else ty+.012-(s-.42)*1.0;return (x,y+(0.05 if s<.05 else 0),z+.012*math.sin(x*44)*(s>.42))
    P.append((grid(cl_,60,60),None,C_['lin'],'cloth','shirt'))
    P.append((cat(*[cyl((x,ty,q),(x,ty+.07,q),.022,16) for x,q in((1.12,.02),)]),None,RC[1],'cloth','sp1'));P.append((cat(cyl((1.20,ty,.08),(1.20,ty+.07,.08),.022,16)),None,RC[2],'cloth','sp2'));P.append((cat(cyl((1.10,ty,.12),(1.10,ty+.07,.12),.022,16)),None,RC[3],'cloth','sp3'))
    # stool
    P.append((rbox(-.42,.14,MT-.055,MT,-.30,.20,.025,4),None,RC[1],'cloth','seat'));P.append((cat(*[cyl((x,MT-.04,z),(x*1.0,FLR,z),.018) for x in(-.36,.08) for z in(-.24,.14)]),None,S_['tab'],'gloss','slegs'));return P
W_P=dict(SITB,root=(-.14,MT+.095,-.05),rroot=(0,34,0),neck=(6,-4,0),waist=(6,0,0),shL=(-34,0,-8),elL=(-46,0,0),shR=(-20,0,8),elR=(-40,30,0))
def scene(k,e=1.,br=-.3,cam=None,aon=10,neck=(6,-4,0),lift=0,hw=0):
    P=dict(W_P,neck=neck,waist=(6+3*k,0,0),elL=(-46-22*hw,0,0),shL=(-34-10*hw,0,-8));P=dict(P)
    if lift:P['hipL']=(-86-lift*.1,0,-4);P['knL']=(80-lift,0,0)
    L=shop()+lady(P,hij=S_['hij'],dr=S_['dress'],preg=False,feet=False,shoe=C_['wood'] if 0 else C_['lin'])
    d=render(L,cam,aon=aon,aol=.3,edge=.02,pls=PLS_);paint(d,o=e,mouth=k,brow=br,who='fskin',bd=False,gaze=0.,gy=0.)
    r=d;ee=r['e'];v=pal_(r,.12+.70*r['v']+.18*np.minimum(r['PL'][0]*1.4,1)+.10*np.minimum(r['PL'][1],1));v=v*(np.array([.70,.70,.80])+q8(np.minimum(r['PL'][0]*1.3,1.2))*np.array([.44,.36,.24]));v[ee]=(16,8,26);return np.clip(v,0,255).astype(np.uint8)
PLS_=[((-1.9,2.4,2.2),2.6,.32),((.9,1.4,.3),1.5,.25),((9,9,9),.01,0.)]
CW=camera(-6,8,214,(.12,.30,0));CMM=camera(-14,5,470,(-.05,.64,.1))
if __name__=='__main__':
    q='q' in _A;a=5 if q else 12;o={}
    if q:L=[scene(0,cam=CW,aon=a),scene(.6,cam=CMM,aon=a)]
    else:
        o['med']=[scene(k,e,br,CMM,a,(6-3*h,-4,0),0,h) for k,e,br,h in((0,1.,-.3,0),(.45,1.,-.2,.3),(1.,1.,-.2,.7),(0,.05,-.3,0),(0,1.,-1.,0),(.5,1.,-1.,.4))];print(time.time()-t0,flush=True)
        o['wide']=[scene(0,cam=CW,aon=a)];pickle.dump(o,open(HERE+'a/shop.pkl','wb'));L=o['wide']+o['med'][:3]+o['med'][4:]
    cv2.imwrite(HERE+'t/shop.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));print(time.time()-t0)
