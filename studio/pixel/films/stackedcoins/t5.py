from scen import *
g=LD('glass');a=glasslay(glassbg(),g['leg']);b=glasslay(glassbg(),g['ank']);fl=lightbox([(56,60,film_im(.96,188,312))]);f2=lightbox([(18,104,film_im(.62,128,214,tag='L')),(154,104,film_im(.62,128,214,True,tag='R'))])
cv2.imwrite(D_+'p.png',np.concatenate([garden(),room_heels(),a,b,fl,f2,doorway(),clinic()],1)[...,::-1])
