from room import *
CW=camera(-24,17,160,(.15,.38,-.25));CM=camera(-18,10,330,(.02,.52,-.3))
PLS=[((-.62,1.16,-.45),1.15,.2),(tuple(LA),1.5,.12),(tuple(LPOS+np.array([-.05,.12,.12])),.75,.2),((-.35,1.45,.55),1.25,.12)]
def go(P,z0,cam,arms=False,al=True,**k):
    d=render(attic()+bed()+quilt(P,z0,arms=arms)+alarm(AC,SN)+him(P),cam,aon=6,aol=.35,edge=.03 if cam['ppm']<250 else .02,pls=PLS);paint(d,**k);d['PL'][1]=d['PL'][1]+.75*d['PL'].pop(3)
    return lights(d)
R=lambda L:np.clip(L['n']*.45+L['r'],0,255).astype(np.uint8)
if __name__=='__main__':
    a=go(LYP,-.33,CW,True,o=0);b=go(SIT,.02,CW);c=go(dict(SIT,twR=90),.02,CM,o=1.3,brow=1);c2=go(dict(SIT,twR=-90),.02,CM,o=1.3,mouth=.5,brow=1)
    show([(x,None) for x in(a['n'],R(a),b['n'],R(b),c['n'],R(c),c2['n'])],'/tmp/sm/a.png',1)
