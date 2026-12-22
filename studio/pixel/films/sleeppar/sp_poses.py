from sp_room import *
SIT_=dict(A0,rroot=(-62,0,0),hipL=(-40,0,-5),hipR=(-36,0,5),knL=(24,0,0),knR=(16,0,0),waist=(56,0,0),neck=(2,0,0),shL=(-20,0,-11),shR=(-20,0,11),elL=(-60,0,0),elR=(-60,0,0))
S1=dict(A0,rroot=(-74,0,0),hipL=(-16,0,0),hipR=(-16,0,0),waist=(34,0,0),neck=(26,0,2),shL=(16,0,-16),shR=(16,0,16),elL=(-46,0,0),elR=(-46,0,0))
Y0=.80
CR=dict(root=(0,.42,-.10),rroot=(16,30,0),waist=(20,0,0),neck=(0,0,0),hipL=(-92,0,-6),hipR=(-88,0,6),knL=(104,0,0),knR=(104,0,0),anL=(-20,0,0),anR=(-20,0,0),shL=(-30,0,-20),shR=(-30,0,20),elL=(-40,0,0),elR=(-40,0,0))
ST=dict(root=(0,Y0,.05),rroot=(0,40,0),waist=(6,0,0),neck=(6,0,0),hipL=(-6,0,0),hipR=(-6,0,0),knL=(12,0,0),knR=(12,0,0),shL=(-34,0,-12),shR=(-34,0,12),elL=(-76,0,0),elR=(-76,0,0))
WU=dict(ST,rroot=(0,48,-3),waist=(4,-10,0),hipL=(-8,0,0),knL=(16,0,0),hipR=(34,0,0),knR=(74,0,0),shR=(-60,0,14),shL=(24,0,-26),elL=(-40,0,0),elR=(-60,0,0))
KK=dict(ST,rroot=(-10,38,4),waist=(14,16,0),hipL=(4,0,0),knL=(10,0,0),hipR=(-96,0,0),knR=(14,0,0),anR=(24,0,0),shR=(36,0,34),shL=(-58,0,-34),elL=(-30,0,0),elR=(-30,0,0))
WUD=WIDE+[('b_crump','.',PL['duv'],'bone')]
if __name__=='__main__':
    W_=sys.argv[1]
    if W_=='t':
        L=[shoot(WIDE+DUV+MAN,LY,CW,open=0,aon=6)['night']]+[shoot(WUD+MAN,p,CW,open=0,aon=6)['night'] for p in(S1,SIT_,CR,ST,WU,KK)];pv(L,'/tmp/sp/p.png',1)
        b=shoot(POV+COAT,None,CP,modes=('night','lamp'),aon=8);pv([b['night'],b['lamp']],'/tmp/sp/q.png',2)
G['b_duvu']=duvet(-.95);O._C['b_duvu']=[('b_duvu',G['b_duvu'])]
POVU=[l for l in POV if l[0] not in('b_duv','b_fold')]+[('b_duvu','.',PL['duv'],'bone')]
if __name__=='__main__' and W_=='t2':
    L=[shoot(WIDE+DUV+MAN,LY,CW,open=0,aon=6)['night']]+[shoot(WUD+MAN,p,CW,open=0,aon=6)['night'] for p in(SIT_,KK)]
    b=shoot(POVU+COAT,None,CP,modes=('night','lamp'),aon=8);pv(L+[b['night'],b['lamp']],'/tmp/sp/p.png',1)
