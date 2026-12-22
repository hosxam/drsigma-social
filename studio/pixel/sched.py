# sched.py <getScheduledPosts file> : for every queue entry not yet in Metricool, take the earliest OLD post and write the exact update payload
import json,sys,os,glob
R='/home/claude/drsigma-social/lessons/';d=json.load(open(sys.argv[1]))['data'];Q=[q for q in json.load(open(R+'queue.json')) if not q.get('done')]
P={q['folder']:json.load(open(R+q['folder']+'/post.json')) for q in Q}
out='/home/claude/px/sched/';os.makedirs(out,exist_ok=True);[os.remove(f) for f in glob.glob(out+'*')]
for net in('instagram','youtube'):
    new={p['caption'] if net=='instagram' else p['youtube_text']:f for f,p in P.items()}
    X=sorted([x for x in d if x['providers'][0]['network']==net and not x['draft'] and x['providers'][0]['status']=='PENDING' and (net=='youtube' or x['instagramData']['type']=='REEL')],key=lambda x:x['publicationDate']['dateTime'])
    there={new[x['text']] for x in X if x['text'] in new};old=[x for x in X if x['text'] not in new];todo=[q for q in Q if q['folder'] not in there]
    print(net,'in schedule',len(there),'old left',len(old),'to place',len(todo))
    for i,q in enumerate(todo[:len(old)]):
        x=old[i];p=P[q['folder']]
        info=dict(autoPublish=True,draft=False,text=p['caption'] if net=='instagram' else p['youtube_text'],firstCommentText='',providers=[dict(network=net)],media=[p['video']],publicationDate=dict(dateTime=q['at'][:19],timezone='Asia/Dubai'),shortener=False,hasNotReadNotes=False)
        if net=='instagram': info.update(mediaAltText=['Pixel-art medical animation for EMREE students: '+p['youtube_title'].replace(' #EMREE','')],instagramData=dict(type='REEL',showReelOnFeed=True,isAiGenerated=True))
        else: info['youtubeData']=dict(title=p['youtube_title'],type='short',privacy='public',tags=p['youtube_tags'],category='EDUCATION',madeForKids=False,isAiGeneratedContent=False)
        json.dump(dict(id=str(x['id']),uuid=x['uuid'],blogId='7807769',info=json.dumps(info,ensure_ascii=False)),open(f'{out}{net}_{i+1:02d}.json','w'),ensure_ascii=False,indent=1)
