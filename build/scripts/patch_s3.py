# Season 3 runs on the normal app screens. Season 2 data stays embedded; the season picker swaps datasets.
import base64,json,re,os
def uri(c): return 'data:image/jpeg;base64,'+base64.b64encode(open('cards/s3/%s.jpg'%c,'rb').read()).decode()
old=open('scripts/patch_s3.bak').read()
sched=eval(old[old.index('sched=')+6:old.index('\n',old.index('sched='))])
assert len(sched)==36
exec(open('scripts/s3_entries.py').read())
for a,b in [('Ky. Busch','K. Busch'),('A.J. Allmendinger','A. Allmendinger'),('J.J. Yeley','J. Yeley'),('B.J. McLeod','B. McLeod'),('D. Su\u00e1rez','D. Suarez')]:
    E3=[(c,b if n==a else n,t) for c,n,t in E3]
E3+=[(c,'B. Ross','Trips B Racing') for c in ('13','15','27')]
E=[{'id':'78M' if n=='B. McLeod' else c,'c':c,'n':n,'t':t} for c,n,t in sorted(E3,key=lambda e:int(e[0])) if n!='J. Love']
assert len(E)==50==len({x['id'] for x in E})
exec(open('scripts/s3_score.py').read())
_,done=score(E,sched)
R=json.load(open(os.environ.get('S3_FILE','s3_results.json')))['races']
D2=json.loads(re.search(r'id="pace-data" type="application/json">(.*?)</script>',h,re.S).group(1).replace('<\\/','</'))
PAINT2=json.loads(re.search(r'var PAINT=(\{.*?\});',h).group(1))
nk=lambda n:n.replace('\u00e1','a')
# career id for every Season 3 entry
byname={nk(n):p for p,n in HIST['names'].items() if p not in ('13','15','27')}
pid={}
for e in E: pid[e['id']]=e['c'] if e['n']=='B. Ross' else byname.get(nk(e['n']),'n'+e['id'])
ids3={e['id'] for e in E}
mapping={p:e for e,p in pid.items()}
for p in set(HIST['names'])|set(HIST['drivers']):
    if p not in mapping: mapping[p]='p'+p if p in ids3 else p
assert len(set(mapping.values()))==len(mapping)
# drivers, art and paint for Season 3
S2d={d['car']:d for d in D2['drivers']}
codes={v:k for k,v in D2['teamNames'].items()}
drivers=[];art={};paint={}
entered={c for r in done for c,*_ in r['res']}
for e in E:
    old_car=pid[e['id']] if pid[e['id']] in S2d else None
    o=S2d.get(old_car or e['c'],{})
    if os.path.exists('cards/s3/%s.jpg'%e['id']): art[e['id']]=uri(e['id'])
    elif e['c'] in ART and e['id']==e['c']: art[e['id']]='@'+e['c']
    if old_car==e['id'] and e['id'] in PAINT2: paint[e['id']]=PAINT2[e['id']]
    else: paint[e['id']]=S2d.get(old_car,{}).get('c1') or o.get('c1') or '#2A2F35'
    drivers.append({'car':e['id'],'tag':e['t'],'name':e['n'],'team':codes.get(e['t'],''),'c1':paint[e['id']],'c2':o.get('c2') or '#111','plate':'dark'})
races=[];totals=[];cum={}
for r,raw in zip(done,R):
    pts={c:p for c,p,sp,m in r['res']}
    for c,v in pts.items(): cum[c]=cum.get(c,0)+v
    races.append({'n':r['n'],'track':r['track'],'field':len(r['res']),'fin':{c:i+1 for i,(c,*_) in enumerate(r['res'])},'stages':[raw['s1'],raw['s2']],'mll':raw.get('mll'),'ledN':raw.get('ledN'),'ledLaps':raw.get('ledLaps'),'pts':pts,'sp':{c:sp for c,p,sp,m in r['res'] if sp}})
    totals.append(dict(cum))
assert races, 'Season 3 needs at least one race'
drivers=[d for d in drivers if d['car'] in entered]
tt=dict(D2['trackTypes']);TT={'Homestead':'Intermediate','Iowa':'Short Intermediate','San Diego':'Road Course','Chicagoland':'Intermediate','Gateway':'Short Intermediate','COTA':'Road Course','Sonoma':'Road Course','Indianapolis':'Speedway'}
for t in sched: tt.setdefault(t,TT.get(t,'Intermediate'))
D3=dict(D2,season=3,schedule=sched,drivers=drivers,races=races,totals=totals,trackTypes=tt,
  scoring={'win':55,'second':39,'step':1,'stage':[10,9,8,7,6,5,4,3,2,1],'fastestLap':0,'cutline':16})
D3['meta']={'updated':'2026-12-25','changelog':[]}
# Season 3 numbers in history
for e in E:
    c=e['id'];f=[r['fin'][c] for r in races if c in r['fin']]
    if not f: continue
    p=pid[c]; HIST['names'].setdefault(p,e['n'])
    v=HIST['drivers'].setdefault(p,{'awards':[],'career':{'st':0,'w':0,'t5':0,'t10':0,'mll':0,'avg':0,'rtg':None}})
    s={'st':len(f),'w':sum(x==1 for x in f),'t5':sum(x<=5 for x in f),'t10':sum(x<=10 for x in f),'avg':sum(f)/len(f),'mll':sum(r.get('mll')==c for r in races),'car':c,'rtg':None}
    v['s3']=s;k=v['career']
    k['avg']=round((k['avg']*k['st']+sum(f))/(k['st']+len(f)),2)
    for q in ('st','w','t5','t10','mll'): k[q]+=s[q]
h,n=re.subn(r'var HIST=.*?;\nfunction hF',lambda m:'var HIST='+json.dumps(HIST,separators=(',',':')).replace('</','<\\/')+';\nfunction hF',h,flags=re.S);assert n==1
sub("row('Season 2',h.s2)+","row('Season 2',h.s2)+(h.s3?row('Season 3',h.s3):'')+")
# boot: pick the dataset
M3=json.dumps({'art':art,'paint':paint,'map':mapping},separators=(',',':'))
boot=("<script>(function(){var v='3';try{v=sessionStorage.getItem('sn')||'3';}catch(e){}window.SN=v==='2'?'2':'3';})();</script>"
      '<script id="pace-data3" type="application/json">'+json.dumps(D3,separators=(',',':')).replace('</','<\\/')+'</script>')
sub('<script id="pace-data" type="application/json">',boot+'<script id="pace-data" type="application/json">')
sub("var D=JSON.parse(document.getElementById('pace-data').textContent);","var M3="+M3+";\nvar D=JSON.parse(document.getElementById(window.SN==='3'?'pace-data3':'pace-data').textContent);")
m=re.search(r'var PAINT=\{.*?\};',h);h=h[:m.end()]+"\nif(window.SN==='3'){PAINT=M3.paint;}"+h[m.end():]
m=re.search(r'var ART=\{.*?\};',h);h=h[:m.end()]+"\nif(window.SN==='3'){(function(){var o=ART,a={};for(var k in M3.art){var v=M3.art[k];a[k]=v.charAt(0)==='@'?o[v.slice(1)]:v;}ART=a;})();}"+h[m.end():]
sub("'<span class=\"fb\" style=\"color:'+fbc+'\">'+esc(car)+'</span>'","'<span class=\"fb\" style=\"color:'+fbc+'\">'+esc(String(car).replace(/^[pn]/,''))+'</span>'")
jsS='''if(window.SN==='3'){(function(){var m=M3.map,re=function(o){var r={};for(var k in o)r[m[k]||k]=o[k];return r;};
  HIST.names=re(HIST.names);HIST.drivers=re(HIST.drivers);
  HIST.s1Stand.forEach(function(x){x.pid=m[x.pid]||x.pid;x.drove=m[x.drove]||x.drove;});HIST.s1Races.forEach(function(r){r.win=m[r.win]||r.win;});
  ['all','s1','s2','ref','hist','game'].forEach(function(k){OVR[k]=re(OVR[k]);});})();}
function addGhosts(){Object.keys(HIST.names).forEach(function(p){if(!byCar[p])byCar[p]={car:p,name:HIST.names[p],tag:'',team:'',c1:'#2A2F35',c2:'#111',plate:'dark'};});}
addGhosts();
function curSeason(){return st.sn==='1'?'1':window.SN;}
function seasonBar(){return '<div class="vb">'+['1','2','3'].map(function(s){return '<button data-sn="'+s+'" class="'+(curSeason()===s?'on':'')+'">Season '+s+'</button>';}).join('')+'</div>';}
function pickSeason(s){if(s==='1'||s===window.SN){st.sn=s;render();return;}
  try{sessionStorage.setItem('sn',s);}catch(e){}
  try{history.replaceState(null,'',location.pathname+location.search);}catch(e){}
  location.reload();}
function s1View(){var h='<div class="sec">Season 1 final standings</div>';
  HIST.s1Stand.forEach(function(x){h+='<div class="rr" data-car="'+esc(x.pid)+'"><div class="rk">'+x.rank+'</div>'+chip(x.pid)+'<div><div class="n1">'+hName(x.pid)+'</div><div class="n2">'+(x.drove!==x.pid?'drove #'+String(x.drove).replace(/^p/,'')+' &middot; ':'')+x.wins+(x.wins===1?' win':' wins')+(x.type==='chase'?' &middot; Chase':'')+'</div></div><div class="rt"><div class="rating">'+x.pts+'</div></div></div>';});
  return h+'<div class="sec">Season 1 race winners</div><table><tr><th>Race</th><th>Track</th><th>Winner</th></tr>'+HIST.s1Races.map(function(r){return '<tr data-car="'+esc(r.win)+'"><td>'+r.n+'</td><td>'+esc(r.track)+'</td><td>'+hName(r.win)+'</td></tr>';}).join('')+'</table>';}
'''
sub('function render(){',jsS+'function render(){')
sub("st.tab==='tower'?tower(L):","st.tab==='tower'?seasonBar()+(st.sn==='1'?s1View():wadeCard()+tower(L)):")
sub("Array.prototype.forEach.call(document.querySelectorAll('[data-hv]'),","if(st.tab==='tower'&&st.sn==='1')document.getElementById('sub').innerHTML='Season 1 &middot; Final';var nl=document.getElementById('nxr');if(nl)nl.style.visibility=(st.tab==='tower'&&st.sn==='1')?'hidden':'';\n  Array.prototype.forEach.call(document.querySelectorAll('[data-sn]'),function(el){el.addEventListener('click',function(){pickSeason(el.getAttribute('data-sn'));});});\n  wadeBind();\n  Array.prototype.forEach.call(document.querySelectorAll('[data-hv]'),")
h=h.replace('Season 2 only recorded who led the most laps, not lap counts.','This league records who led the most laps, not lap counts.')
sub("function stars(x){return winSticker(x.wins,x.car);}","function stars(x){return winSticker(x.wins,x.car)+stgSticker(x.car)+mllSticker(x.car);}")
sub("var h=winSticker(wins,car)+chalSticker(car)","var h=winSticker(wins,car)+stgSticker(car)+mllSticker(car)+chalSticker(car)")
exec(open('scripts/patch_wade.py').read())
exec(open('scripts/patch_ovr.py').read())
exec(open('scripts/patch_cards.py').read())
