from bk_room import *
b=np.tile(B8+.5,(100,60))[:700,:420];X,Yy=np.meshgrid(np.arange(420)/420.*.62,np.arange(700)/700.*1.03);im=np.zeros((700,420,3),np.uint8);n=vn(np.stack([X,Yy,0*X],-1),120,3);sadu(im,np.ones_like(X,bool),X,Yy,np.clip(.72+.06*n+.10*(Yy%.012<.006),0,1),b,True);pickle.dump(im,open(A_+'sadu.pkl','wb'));cv2.imwrite(HERE+'t/sadu.png',im[...,::-1])
