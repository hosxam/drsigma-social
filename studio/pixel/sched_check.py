import json,sys
R='/home/claude/drsigma-social/lessons/';d=json.load(open(sys.argv[1]))['data'];ok=0
for q in json.load(open(R+'queue.json')):
    if q.get('done'): continue
    p=json.load(open(R+q['folder']+'/post.json'))
    for net,t in(('instagram',p['caption']),('youtube',p['youtube_text'])):
        m=[x for x in d if x['providers'][0]['network']==net and x['publicationDate']['dateTime']==q['at'][:19] and x['text']==t and not x['draft'] and x['providers'][0]['status']=='PENDING' and (net=='instagram' or x['youtubeData']['title']==p['youtube_title'])]
        if len(m)==1: ok+=1
        else: print('MISSING',net,q['at'],q['folder'],len(m),[(x['id'],x['text'][:40]) for x in d if x['providers'][0]['network']==net and x['publicationDate']['dateTime']==q['at'][:19]])
print('exact matches',ok)
for x in d:
    if not any(x['text'] in(json.load(open(R+q['folder']+'/post.json'))[k]) for q in json.load(open(R+'queue.json')) for k in('caption','youtube_text')): print('old',x['publicationDate']['dateTime'],x['providers'][0]['network'],x['draft'],x['text'][:50])
