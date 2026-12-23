from sit import *
pickle.dump([front(.6,0,s) for s in np.linspace(18,21,7)],open('a/grow.pkl','wb'))
