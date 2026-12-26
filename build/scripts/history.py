import json
P=json.load(open('tbcs_payload_backup.json'));A=json.load(open('awards.json'))
S1=P['seasons']['1'];S2=P['seasons']['2'];pmap=P['meta']['s1PidMap']
names={d['car']:d['name'] for d in S2['drivers']}
def rating(st,avg,w,t5,t10,mll,need=12):
    if st<need: return None
    c=lambda v:max(0,min(1,v))
    return round(100*(.45*c(1-(avg-1)/39)+.20*c(t5/st/.5)+.15*c(w/st/.2)+.10*c(t10/st/.65)+.10*c(mll/st/.15)),1)
D={}
s1st={x['pid']:x for x in S1['standings']}
for car,v in S1['profiles'].items():
    pid=pmap.get(car,car); assert names[pid]==v['name'],(car,v['name'],names.get(pid))
    x=s1st.get(pid,{})
    D.setdefault(pid,{})['s1']={'st':v['starts'],'w':v['wins'],'t5':v['t5'],'t10':v['t10'],'avg':v['avg'],'mll':v['mll'],'rank':x.get('rank'),'pts':x.get('pts'),'car':car}
final=None
for d in S2['drivers']:
    c=d['car'];f=[o.index(c)+1 for o in ([str(z) for z in S2['fullOrders'][str(i)]] for i in range(1,37)) if c in o]
    D.setdefault(c,{})['s2']={'st':len(f),'w':sum(p==1 for p in f),'t5':sum(p<=5 for p in f),'t10':sum(p<=10 for p in f),'avg':round(sum(f)/len(f),2),'mll':sum(str(m)==c for m in S2['mll'] if m),'car':c}
    assert D[c]['s2']['w']==d['raceW'],(c,d['raceW'])
for pid,v in D.items():
    ss=[v[k] for k in ('s1','s2') if k in v]
    st=sum(s['st'] for s in ss)
    c={k:sum(s[k] for s in ss) for k in ('w','t5','t10','mll')};c['st']=st
    c['avg']=round(sum(s['avg']*s['st'] for s in ss)/st,2)
    for s in ss+[c]: s['rtg']=rating(s['st'],s['avg'],s['w'],s['t5'],s['t10'],s['mll'],18 if s is c else 12)
    v['career']=c
    v['awards']=[{'s':str(a.get('season') or a.get('sc') or ''),'t':a.get('title') or a.get('group')} for a in A['byPid'].get(pid,[])]
D['24']['awards'].append({'s':'2','t':'Rookie of the Year'})  # commissioner's call
assert all(a['s'] and a['t'] for v in D.values() for a in v['awards']),str(list(A['byPid'].items())[:1])[:400]
HIST={'drivers':D,'names':names,'s1Races':[{'n':r['race'],'track':r['track'],'win':pmap.get(r['winner'],r['winner']),'name':r['winnerName']} for r in S1['index']],
 's1Stand':[{'rank':x['rank'],'pid':x['pid'],'drove':x['car'],'pts':x['pts'],'wins':x['wins'],'type':x['ptsType']} for x in S1['standings']]}
HIST['names']={k:sname(v) for k,v in HIST['names'].items()}
for r in HIST['s1Races']: r['name']=sname(r['name']) if r['name']!='Unknown' else 'Winner not recorded'
