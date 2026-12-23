from ppl import *
A=sys.argv[1:]
BACK=((.80,.62,.50),(.80,.60,.44),(.50,.46,.62));BP=[((-3.4,2.2,-3.0),4.0,.25),((2.8,2.6,-3.6),4.0,.10)]
cam=camera(176,9,112,(0,.0,0));cf=camera(-12,7,150,(.0,.30,0))
if 'q' in A:
    o=[shot(W('H',walkp(.2),.2,.8)[0],cam,140,250,aon=5,pls=BP,L=BACK)];print(time.time()-t0)
    a=W('H',walkp(.2,x=-.27,lean=8),.2,.8)[0]+W('F',walkp(.7,x=.27,lean=-22),.7,.8)[0]
    b=shot(a,cf,240,340,(('fskinH',dict(brow=-.2,mouth=0)),('fskinF',dict(brow=.4))),aon=5);print(time.time()-t0);look(o+[b],'q.png')
if 'walk' in A:
    N=12;o={};o['back']=[shot(W('H',walkp(i/N),i/N,.9)[0],cam,140,250,aon=12,pls=BP,L=BACK) for i in range(N)]
    o['backF']=[shot(W('F',walkp(i/N,lean=16),i/N,.9)[0],cam,140,250,aon=12,pls=BP,L=BACK) for i in range(N)]
    WHO['D']=dict(sk=SKB,hj=TEALH,dr=COAT,sc=.96,sx=.80);o['backD']=[shot(W('D',walkp(i/N,lean=-16),i/N,.9)[0],cam,140,250,aon=12,pls=BP,L=BACK) for i in range(N)]
    c2=camera(176,9,46,(0,.0,0));o['tiny']=[shot(W('H',walkp(i/N),i/N,.9)[0],c2,60,104,aon=12,pls=BP,L=BACK) for i in range(N)];print(time.time()-t0)
    c3=camera(-12,7,176,(.0,.12,0))
    for k in('solo','duo'):
        o[k]=[]
        for i in range(N):
            p=i/N;a=W('H',walkp(p,x=-.27,lean=8 if k=='duo' else 0),p,.8)[0]
            if k=='duo':a+=W('F',walkp((p+.45)%1,x=.27,lean=-24),(p+.45)%1,.8)[0]
            o[k].append(shot(a,c3,240,380,(('fskinH',dict(brow=-.4)),)+((('fskinF',dict(brow=.4)),) if k=='duo' else ()),aon=12))
        print(k,time.time()-t0,flush=True)
    for L_ in o.values():
        for q in L_:b=np.nonzero(q['m'].any(1))[0].max()+1;q['im']=q['im'][:b];q['m']=q['m'][:b]
    sv('walk',o);look([o['back'][0],o['back'][3],o['backF'][5],o['tiny'][2],o['solo'][3],o['duo'][0],o['duo'][4]],'walk.png',1.2)
