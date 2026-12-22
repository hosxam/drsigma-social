import sys
W=sys.argv[1]
if W=='boy':
    import tbody as T;from tbody import *
    MU=hx('2a1408 4a260c 744010 9c5c16 c07c22 dc9c34 f0ba54 fad27c fde6ac fff4d6 ffffff');GR=hx('0a1a1e 10282e 183a42 224e58 2e646e 3e7c86 5698a0 78b4b8 a0ced0 cce6e6 f0fafa');ST_=hx('3a0c10 5a141a 7e2026 a03034 bc4844 d2665a e48a76 f0ae98 f8cebc ffe8dc ffffff')
    CL=[(a,b,{'h_trou':GR,'h_shirt':MU,'h_trim':ST_}.get(a,c),d) for a,b,c,d in T.CLOTH]
    BEL=dict(shL=(24.8,0,-5.0),elL=(-102.6,-68.7,0),shR=(23.4,0,6.4),elR=(-108.7,70.6,0));LEG=dict(hipL=(-86,0,-2),hipR=(-86,0,2),knL=(84,0,0),knR=(84,0,0))
    K=dict(cen=(0,.12,.15),ext=1.75,w=300,h=420,pitch=8,aol=.1,aon=14)
    def shot(p,yaw=30,**k):d=face(sprite(CL,yaw=yaw,deform=poser(p),**dict(K,**k)),p);return {a:b for a,b in d.items() if a in('im','m')}
    o={}
    def scr(i,n=6,lk=0):s=np.sin(i/n*6.283);return dict(LEG,shL=(24.8,0,-5),elL=(-102.6,-68.7,0),shR=(23.4+2*s,0,6.4),elR=(-110-5*s,71+5*s,0),waist=(16+1.2*s,0,0),neck=(18-14*lk,-8+20*lk,0))
    o['scr']=[shot(scr(i)) for i in range(6)];o['up']=[shot(scr(i,6,1.)) for i in range(6)]
    o['stand']=shot(dict(shL=(0,0,-12),shR=(0,0,12)),yaw=0,cen=(0,.03,0),ext=2.08,w=260,h=470,pitch=2)
    pickle.dump(o,open(HERE+'a/boy.pkl','wb'));show([o['scr'][0],o['scr'][2],o['up'][0],o['stand']],HERE+'t/p.png',k=1,bg=(60,50,80))
else:
    import hbody as T;from hbody import *
    CL=[(a,b,{'h_shirt':hx('101a2c 182642 243860 324c7e 44629a 5a7cb4 7898ca 9cb6dc c0d2ec e0eaf8 ffffff'),'h_trou':hx('140f0c 241c16 382c22 4e3e30 665240 7e6852 988068 b29a82 ccb8a0 e2d4c0 f6eee0')}.get(a,c),d) for a,b,c,d in T.CLOTH if a not in('h_vest','h_strip','h_helm')]
    def go(p,yaw):d=face(sprite(CL,yaw=yaw,deform=poser(p),cen=(0,0,0),ext=1.95,pitch=4,w=200,h=400,aol=.1,aon=14),p);return dict(im=d['im'],m=d['m'])
    o=[go(dict(shL=(-10,0,-9),shR=(-34,0,10),elL=(-30,0,0),elR=(-62-6*i,30,0),neck=(6+3*i,10,0),waist=(3,0,0)),-24) for i in range(3)]
    pickle.dump(o,open(HERE+'a/dad.pkl','wb'));show(o,HERE+'t/p2.png',k=1,bg=(60,50,80))
