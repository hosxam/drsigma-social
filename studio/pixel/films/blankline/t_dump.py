import pickle,numpy as np
from PIL import Image
V='/home/claude/px/vid/blankline/'
P=pickle.load(open(V+'a/pick.pkl','rb'));W=pickle.load(open(V+'a/watch.pkl','rb'));L=pickle.load(open(V+'a/lost.pkl','rb'));M=pickle.load(open(V+'a/mon.pkl','rb'));A=pickle.load(open(V+'a/ask.pkl','rb'))
o=W[0];print({k:(getattr(v,'shape',v),getattr(v,'dtype','')) for k,v in o.items()},len(P['w']),len(P['m']),len(L),len(W),len(M),len(A))
def row(l):return np.concatenate([np.clip(np.asarray(x['d'],float),0,255).astype(np.uint8)[60:420] for x in l],1)
Image.fromarray(row(P['w'])).resize((2400,720),0).save(V+'t/L0.png');Image.fromarray(row(P['m'])).resize((2400,720),0).save(V+'t/L1.png');Image.fromarray(row(list(L)+list(W[:1]))).resize((2400,720),0).save(V+'t/L2.png');Image.fromarray(row(W)).resize((600*len(W),720),0).save(V+'t/L3.png')
Image.fromarray(row(M)).resize((600*len(M),720),0).save(V+'t/L4.png');Image.fromarray(row(A)).resize((600*len(A),720),0).save(V+'t/L5.png')
