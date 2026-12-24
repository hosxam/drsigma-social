"""the two ways through the door, cut open: neck of the womb thinned, opening round the head or round the bottom"""
import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from womb import *
import womb as WM
WM.TILT=0.
Z=1.15;AT=(150,330)
def sc(op,st,f):
    w=womb(Z,AT,st=st,low=False,op=op);o=np.zeros((H,W,4),np.uint8)
    cut=(np.abs(X-150)<op*Z)&(Y>AT[1]-34)&(Y<AT[1]+50*Z)&~w['ins']
    for a in(w['back'],w['wall']):k=a[...,3]>0;o[k]=a[k]
    q=cut&w['solid'];o[q,:3]=(52,12,26);so=w['solid']&~cut
    k=f['m']&~so&(w['ins']|w['can']|cut|((Y>AT[1]-4)&(np.abs(X-150)<op*Z+1)&(Y<AT[1]+50*Z)));o[k,:3]=f['im'][k];o[k,3]=255;return o
if __name__=='__main__':
    O=dict(head=[],bot=[]);n=9;SC=58.
    for i in range(n):
        q=i/(n-1);O['head'].append(sc(lp(2,40,q),1.,fetus(0,0,SC,150+4,lp(214,254,q),rz=352)))
        O['bot'].append(sc(lp(2,25,q),1.,fetus(0,0,SC,150-10,lp(222,256,q),rz=186)))
    pickle.dump(O,open(AD+'ring.pkl','wb'));T=[]
    for f in(O['head'][0],O['head'][8],O['bot'][0],O['bot'][8]):
        a=np.full((H,W,3),(60,24,30),np.uint8);lay(a,f);T.append(a)
    show(T,D+'t/ring.png',k=1)
