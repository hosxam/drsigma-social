import sys;sys.path.insert(0,'/home/claude/px/vid/oldscar')
A=sys.argv[1]
if A=='hand':
    from hands import *
    import hands as HN
    HN.SLV[:]=hx('02201c 06342e 0c4c42 146658 1e8270 36a08a 5cbaa2 8ad0ba b4e4d2 daf4ea ffffff');HN.BRN[:]=np.array(hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff'))[:len(HN.BRN)];o={}
    PT=({2:(2,6,4),3:(58,70,40),4:(64,74,42),5:(66,72,40),1:(18,34,30)},{2:2,3:1,4:-1,5:-4,1:0})
    o['point']=[shot(*PT,mir=m,yaw=180,pitch=p,roll=r,w=340,h=460,ext=3.7,cen=(0,.0,0),aon=16) for m,p,r in((1,24,0),(-1,24,0))]
    o['grip']=[shot(*CL(q),mir=-1,yaw=180,pitch=30,roll=75,w=420,h=380,ext=2.85,cen=(.35,.0,0),aon=14) for q in(0.,.6)]
    pickle.dump(o,open(HERE+'a/hands.pkl','wb'));show(o['point']+o['grip'],HERE+'t/h.png',bg=(150,140,180),k=1)
if A=='face':
    import geope
    from geope import *
    from facepe import paint
    A_='/home/claude/px/vid/oldscar/a/';HJ_=hx('2a1030 44204a 623468 804a86 9c64a0 b482b6 c89eca dabadc ead4ec f6eaf6 ffffff');DR=hx('02201c 06342e 0c4c42 146658 1e8270 36a08a 5cbaa2 8ad0ba b4e4d2 daf4ea ffffff');geope.TUc=hx('140a2a 24143e 362054 4a306c 5e4484 765c9c 9078b4 ac98ca c8b8de e2d8ee f8f4fc')
    SKW=hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff')
    def jaw(v,o,n):
        if n!='VH_F_skin' or o==0:return v
        v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0150*o*w;v[:,2]-=.003*o*w;return v
    o=[]
    for q in(0,.5):
        d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ_,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.40,cen=(-.004,.680,0),yaw=6,pitch=0,aon=16,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),nose=[float(a) for a in d['pix']((-.013,.7225,.075))]))
    pickle.dump(o,open(A_+'face.pkl','wb'));I=[dict(im=paint(q['im'],q['P'],q['face'],a,b,g,1,0,c,0,0,p),m=q['m']) for q,a,b,g,c,p in((o[0],1,0,(0,0),.9,0),(o[0],.75,1.,(0,-.1),0,.4),(o[0],.35,1.3,(0,0),0,.5),(o[1],.06,1.4,(0,0),0,.6))];print(o[0]['nose']);show(I,A_+'../t/face.png',k=1,bg=(60,40,50))
