# Season 3 scoring. s3_results.json: {"races":[{"order":[ids in finishing order],"s1":[10 ids],"s2":[10 ids],"mll":id}]}
# ids are car numbers; #78 is '78' (Dye) or '78M' (McLeod); #33 is always the A. Hill entry
import json,os
def score(entries,sched):
    R=json.load(open(os.environ.get('S3_FILE','s3_results.json')))['races']
    ids={e['id'] for e in entries}; tot={}; races=[]
    for i,r in enumerate(R):
        o=r['order']; assert len(set(o))==len(o) and set(o)<=ids, ('bad order, race %d'%(i+1), set(o)-ids)
        pts={c:(55 if p==0 else 40-p) for p,c in enumerate(o)}; sp={}
        for k in ('s1','s2'):
            a=r.get(k,[]); assert len(a)==10==len(set(a)) and set(a)<=set(o), 'stage %s race %d'%(k,i+1)
            for j,c in enumerate(a):  # top 10 pays 10 down to 1
                sp[c]=sp.get(c,0)+10-j; pts[c]+=10-j
        for c in r.get('led',[]):  # +1 for leading a lap
            assert c in o; pts[c]+=1
        m=r.get('mll')
        if m: assert m in o; pts[m]+=4  # most led: 1 + 4 = 5 total
        for p,c in enumerate(o):
            t=tot.setdefault(c,{'id':c,'p':0,'w':0,'t5':0,'t10':0,'sp':0,'best':99})
            t['p']+=pts[c]; t['w']+=p==0; t['t5']+=p<5; t['t10']+=p<10; t['sp']+=sp.get(c,0); t['best']=min(t['best'],p+1)
        races.append({'info':r.get('info',''),'vod':r.get('vod',''),'n':i+1,'track':sched[i],'res':[[c,pts[c],sp.get(c,0),int(c==m)] for c in o]})
    st=sorted(tot.values(),key=lambda t:(-t['p'],-t['w'],t['best']))
    return st,races
