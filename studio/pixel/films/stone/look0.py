from kit import *
import sets as S
print(S.BK.keys());print({k:(v if not hasattr(v,'shape') else v.shape) for k,v in KD.items()}); 
a=[KC,AB,CH,BED]
x=S.BK['ks'];print(type(x),len(x),[getattr(q,'shape',q) for q in x])
o=np.zeros((520,300,3),np.uint8);h,w=x[1].shape;o[:min(520,h),:min(300,w)]=x[0][:520,:300];a.append(o)
cv2.imwrite('/home/claude/px/vid/stone/l0.png',np.concatenate(a,1)[...,::-1])
