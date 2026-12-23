import os;os.chdir("/home/claude/px")
import sys;sys.path[:0]=['/home/claude/px/vid/movedstart','/home/claude/px/mesh','/home/claude/px'];import art
import bake2 as B,bake as BB,pickle,cv2,numpy as np
from organ import hx
A='/home/claude/px/vid/wetwallpaper/a/'
GRN=hx('0a1a14 102a20 1a3e2e 28563e 3a7052 528a68 70a482 94bea0 bcd8c2 deeee0 ffffff');B.GREY=hx('24242c 3a3a44 54545e 70707a 8c8c96 a8a8b0 c0c0c8 d6d6dc e8e8ec f6f6f8 ffffff')
B.layers=lambda k:[('h_skinc','.',BB.SK,'skin'),('h_hair','.',B.GREY,'skin'),('h_trou','.',BB.NAVY,'bone'),('h_shirt','.',GRN,'bone')]
import inspect
q=inspect.getsource(B.bust);q=q.replace("[.757,.757,.763,.788,.814])-y)/.007","[.7575,.7575,.760,.781,.806])-y)/.016").replace("((ax/.030)**2+((y-.729)/.0125)**2)<1","((ax/.027)**2+((y-.7285)/.0088)**2)<1").replace("hn*.24+.42","hn*.27+.40");assert 'y)/.016' in q and '.0088' in q;exec(q,B.__dict__)
pickle.dump(B.bust(2),open(A+'man.pkl','wb'))
# wife: the shared woman, own scarf colour
d=pickle.load(open('/home/claude/px/vid/stucktraveller/a/face.pkl','rb'))[0];im=d['im'].copy();x=~d['face']&d['m'];g=(im@np.array([.3,.59,.11]))/255;b=(np.tile(__import__('art').B8,(66,38))[:520,:300]);sc=im[...,1].astype(int)>im[...,0]+4;P1=hx('140a24 22123a 341c56 4a2a74 643e92 805aac 9e7cc4 bca2d8 d8c8ea f0e8f8');P2=hx('2a2010 443418 64501e 88702c aa9040 c8b05e e0cc88 f0e4b8 fbf6e0');q=x&sc;im[q]=P1[np.clip((g*1.25*len(P1)+b*.6),0,len(P1)-1).astype(int)][q]
yy=np.arange(520)[:,None]+0*np.arange(300)[None];q=d['m']&~d['face']&(yy>330)&~((im[...,2].astype(int)>im[...,1]+12));DR=hx('3a1a10 5c2c16 82421c a85c24 c87830 de9440 eeb058 f8ca7c');q=d['m']&~d['face']&(yy>330)&(~sc);im[q]=DR[np.clip((np.clip(g,0,.86)*7+b*.6),0,7).astype(int)][q]
d['im']=im;pickle.dump(d,open(A+'wife.pkl','wb'))
