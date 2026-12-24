"""kitchen with a smoke alarm, the magnifying scope on its stand, hands"""
import sys;sys.path.insert(0,'/home/claude/px/vid/seenflames')
A=sys.argv[1:]
if 'hands' in A:
    from bk_hands import *
    PT=({2:(4,6,4),3:(62,78,40),4:(66,80,42),5:(68,80,42),1:(30,36,34)},{2:3,3:1,4:-3,5:-8,1:4});GR=({2:(48,52,26),3:(56,58,30),4:(60,60,30),5:(62,60,30),1:(24,20,18)},{2:4,3:1,4:-3,5:-8,1:4})
    import hands as HH;HH.BRN[:]=P_['skin'];q='q' in A
    W_=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff')
    HH.SLV=hx('03181e 062a34 0b404c 125a66 1e7680 32929a 56aeb2 82c8c8 aedede d6f0ee f4fcfb');a=shot(*PT,mir=1,yaw=180,w=200,h=380,ext=3.5,cen=(0,.1,0),aon=5 if q else 16)
    HH.SLV=W_;b=[shot(*GR,mir=m,yaw=y,pitch=p,roll=r,w=300,h=300,ext=3.6,cen=(0,.2,0),aon=5 if q else 14) for m,y,p,r in((1,180,20,-50),(-1,180,20,50))]
    pickle.dump(dict(pt=a,gr=b),open(HERE+'a/hands.pkl','wb'));show([a]+b,HERE+'t/h.png',bg=(20,60,70),k=1.4);print(a['J'][2],[x['J'][2] for x in b])
if 'kit' in A or 'scope' in A:
    import bk_clin as B
    from bk_clin import *
    q_=9 if 'q' not in A else 4
    WHT=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff');SEA=hx('03181e 062a34 0b404c 125a66 1e7680 32929a 56aeb2 82c8c8 aedede d6f0ee f4fcfb');DK=hx('05060e 0a0d18 121624 1a2032 242c42 303a54 404c68 546280 6e7c98 94a0b8 c4ccda')
    CUP=hx('0c1424 14223a 1e3352 2a466c 385c88 4a74a2 6490ba 86aed0 aacae2 d0e4f0 f2f8fc');TL=hx('2c3450 424c6c 5a6688 7480a0 8f9ab6 a9b3ca c0c8da d4dae6 e6eaf0 f4f6f8 ffffff');EM=hx('300a10 5a1418 8a2420 b43c26 d85a2c f07c38 fca050 ffc074 ffdc9e fff0cc fffbea');STL=hx('10141e 1c2230 2a3244 3c465a 525e74 6c788e 8892a6 a6aebe c4cad4 e0e4ea ffffff')
    def dark(d,amb):
        e=d['e'];o={}
        for i,L in enumerate(d['PL']):
            a=pal_(d,.16+.62*d['v']+.22*np.minimum(L*1.3,1))*(np.array(amb[i][0])+q8(np.minimum(L*1.4,1.3))*np.array(amb[i][1]));a[e]=a[e]*.1+np.array([4,4,10])*(i==0);o[i]=np.clip(a,0,255).astype(np.uint8)
        return o
if 'kit' in A:
    CEIL=1.10;WL=-.55
    P=[(BX(-2,2,CEIL,CEIL+.06,WL,3.),None,TL,'wall','ceil'),(BX(-2,2,-1.5,CEIL,WL-.05,WL),None,CUP,'wall','wall')]
    T_=[];t=.165
    for i in range(-6,7):
        for j in range(6):x=i*t+(t/2)*(j%2);T_.append(rbox(x+.005,x+t-.005,-.30+j*t*.62+.004,-.30+(j+1)*t*.62-.004,WL-.01,WL+.012,.006,1))
    P.append((cat(*T_),None,SEA,'gloss','tiles'))
    P.append((cat(BX(-2,2,CEIL-.05,CEIL,WL,WL+.05)),None,TL,'x','cove'))
    # counter, hob, cupboards
    P.append((rbox(-2,2,-.36,-.30,WL,.18,.012,2),None,STL,'gloss','top'));P.append((cat(*[rbox(x+.01,x+.44,-1.4,-.38,.08,.14,.014,2) for x in(-.91,-.45,.01,.47)]),None,CUP,'x','cup'));P.append((cat(*[cyl((x,-.52,.17),(x,-.72,.17),.010) for x in(-.52,-.40,.40,.52)]),None,STL,'gloss','han'))
    P.append((rbox(-.52,.52,-.30,-.27,-.42,.17,.006,2),None,DK,'gloss','hob'))
    pan=(-.27,.0);P.append((lathe([(.001,0),(.150,0),(.176,.075),(.183,.078),(.183,.070),(.158,.008),(.001,.008)],44,None,(pan[0],-.235,pan[1])),None,DK,'gloss','pan'));P.append((cyl((pan[0]-.17,-.175,pan[1]+.02),(pan[0]-.47,-.150,pan[1]+.10),.017),None,EM,'gloss','grip'))
    P.append((lathe([(.001,0),(.085,0),(.092,.15),(.098,.155),(.090,.150),(.082,.01),(.001,.01)],36,None,(.40,-.262,-.10)),None,EM,'gloss','pot'));P.append((lathe([(.001,.19),(.016,.19),(.018,.172),(.10,.158),(.10,.152),(.001,.152)],36,None,(.40,-.262,-.10)),None,STL,'gloss','lid'))
    # the alarm on the ceiling
    ax,az=.13,.08;R_=.235;L=lambda pr,pal,nm,st='x':P.append((trimesh.Trimesh(np.asarray(lathe(pr,56).vertices)*[1,-1,1]+np.array([ax,CEIL,az]),lathe(pr,56).faces[:,::-1],process=False),None,pal,st,nm))
    L([(.001,0),(R_,0),(R_,.030),(R_*.97,.040),(R_*.86,.046),(R_*.86,.060),(R_*.80,.078),(R_*.55,.094),(.001,.098)],WHT,'alarm','gloss')
    P.append((cat(*[BX(ax+(R_*.70)*math.cos(a)-.007,ax+(R_*.70)*math.cos(a)+.007,CEIL-.092,CEIL-.080,az+(R_*.70)*math.sin(a)-.022,az+(R_*.70)*math.sin(a)+.022) for a in np.arange(26)*2*np.pi/26]),None,DK,'x','slots'))
    L([(.001,.0),(.052,.0),(.052,.106),(.046,.112),(.001,.113)],SEA,'btn','gloss');P.append((ball((ax+.115,CEIL-.092,az+.075),(.011,.010,.011)),None,EM,'gloss','led'))
    cam=camera(0,-15,212,(0,.40,0));PL=[((-1.6,-.6,2.4),2.8,.35),((-.27,.06,.05),.75,.3)]
    d=render(P,cam,aon=q_,aol=.3,edge=.02,pls=PL);o=dark(d,[((.34,.40,.58),(.34,.36,.40)),((0,0,0),(1.15,.52,.16))]);j=lambda *p:tuple(float(a) for a in proj(cam,np.array([p]))[0,:2])
    nm=np.array(d['names']+['']);O=dict(n=o[0],f=o[1],btn=j(ax,CEIL-.113,az),led=j(ax+.115,CEIL-.092,az+.075),pan=j(pan[0],-.17,pan[1]),panl=j(pan[0]-.17,-.16,pan[1]),panr=j(pan[0]+.17,-.16,pan[1]),alarm=j(ax,CEIL-.06,az),front=(nm[d['pid']]=='pan')&(d['X'][...,2]>pan[1]-.02),pot=j(.27,-.09,-.18));pickle.dump(O,open(A_+'kit.pkl','wb'));print({k:v for k,v in O.items() if isinstance(v,tuple)})
    cv2.imwrite(HERE+'t/kit.png',cv2.resize(np.concatenate([O['n'],np.clip(O['n'].astype(int)+O['f'],0,255).astype(np.uint8)],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
if 'scope' in A:
    P=[(BX(-3,3,-1.2,3,-2.6,-2.5),None,SEA,'wall','wall'),(BX(-3,3,-1.3,-1.2,-1.6,3),None,DK,'floor','floor')]
    hy=.42;c=lambda *m:cat(*m)
    P.append((c(rbox(-.05,.05,-1.0,.10,-.52,-.44,.02,3)),None,STL,'gloss','pole'));P.append((c(rbox(-.34,.34,-1.10,-1.02,-.72,-.24,.03,3)),None,DK,'gloss','base'));P.append((c(cyl((0,.08,-.48),(0,hy-.12,-.40),.035),cyl((0,hy-.12,-.40),(0,hy-.02,-.16),.035),ball((0,hy-.12,-.40),(.055,)*3),ball((0,.09,-.48),(.06,)*3)),None,STL,'gloss','arm'))
    P.append((c(rbox(-.17,.17,hy-.10,hy+.13,-.22,.20,.045,4)),None,WHT,'gloss','head'));P.append((c(*[cyl((s*.075,hy+.10,-.10),(s*.075,hy+.24,-.36),.042,30) for s in(-1,1)]),None,WHT,'gloss','tubes'));P.append((c(*[cyl((s*.075,hy+.24,-.36),(s*.075,hy+.275,-.425),.056,30) for s in(-1,1)]),None,DK,'gloss','eyes'))
    tor=trimesh.creation.torus(.128,.024,major_sections=60,minor_sections=16);P.append((trimesh.Trimesh(tor.vertices+[0,hy+.01,.235],tor.faces,process=False),None,EM,'gloss','ring'))
    P.append((cyl((0,hy+.01,.18),(0,hy+.01,.245),.150,50),None,DK,'gloss','rim'));P.append((trimesh.Trimesh(np.asarray(trimesh.creation.icosphere(4).vertices)*[.105,.105,.03]+[0,hy+.01,.243],trimesh.creation.icosphere(4).faces,process=False),None,SEA,'gloss','lens'))
    P.append((c(*[cyl((s*.17,hy+.0,.03),(s*.225,hy+.0,.03),.045,26) for s in(-1,1)],cyl((.0,hy-.10,.12),(.0,hy-.20,.16),.022)),None,DK,'gloss','knob'))
    cam=camera(-34,12,330,(0,.30,0));PL=[((-1.6,2.0,1.8),2.2,.30),((.1,hy,1.3),1.2,.2)];d=render(P,cam,aon=q_,aol=.3,edge=.02,pls=PL);o=dark(d,[((.26,.32,.44),(.40,.44,.56)),((0,0,0),(1.0,.86,.60))]);nm=np.array(d['names']+['']);j=lambda *p:tuple(float(a) for a in proj(cam,np.array([p]))[0,:2])
    O=dict(n=o[0],f=o[1],ring=nm[d['pid']]=='ring',lens=nm[d['pid']]=='lens',c=j(0,hy+.01,.25));pickle.dump(O,open(A_+'scope.pkl','wb'));print(O['c']);cv2.imwrite(HERE+'t/scope.png',cv2.resize(np.concatenate([O['n'],np.clip(O['n'].astype(int)+O['f'],0,255).astype(np.uint8)],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
