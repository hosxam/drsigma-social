from bake_sec import *
for nn,m in organ._load(BV):
    if re.search('ascending_aorta|aortic_arch',nn):
        q=m.section(n,rc);print(nn,q is None)
        if q is not None:print([ (len(P),pj(P,V_['mid'][1],.168)[::max(1,len(P)//6)].round().tolist()) for P in q.discrete][:4])
m=rootopen();q=m.section(n,rc);print('root',[ (len(P),pj(P,V_['mid'][1],.168)[::max(1,len(P)//4)].round().tolist()) for P in q.discrete][:9])
m=ROOT;q=m.section(n,rc);print('ROOT',[ (len(P),pj(P,V_['mid'][1],.168)[::max(1,len(P)//4)].round().tolist()) for P in q.discrete][:9])
