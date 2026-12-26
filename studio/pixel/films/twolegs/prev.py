from draw import *
r=[]
im=STG.copy();man(im,T['leg'],1,2,FT-334);man(im,T['leg'],2,148,FT-334,.9);r.append(im)
im=STG.copy();man(im,T['wrap'][5],1,2,FT-334);man(im,T['wrap'][-1],2,148,FT-334,.9);r.append(im)
im=INB.copy();see(im,MM['sil'],MM['inv'],True);r.append(im)
im=artery(1.,300);r.append(im);r.append(artery(1.,300,1.,band=1.));r.append(artery(1.,300,0,1,cuff=1.))
r+=[scales(1,1.)[0],scales(1,.4)[0],door(1,.0,60,0),door(1,.8,90,1)]
print(np.nonzero(T['leg']['m'].any(1))[0].max())
cv2.imwrite(ME+'a/p.png',np.concatenate([np.concatenate(r[:5],1),np.concatenate(r[5:],1)],0)[...,::-1])
