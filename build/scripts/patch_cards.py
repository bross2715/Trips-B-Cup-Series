# Career / Season 3 / 2 / 1 on every driver card, Track History + Daytona 500, unused PACE pieces removed
import json,re
_od=json.load(open('olddata.json'))['seasons']
_nt=lambda t:'Atlanta' if t=='EchoPark' else t
HX={}
# Season 1: profiles are keyed by the car driven that season; standings map car -> career id
_c2p={x['car']:x['pid'] for x in _od['1']['standings']}
_ix=_od['1']['index']; _f={}
for c,pr in _od['1']['profiles'].items():
    a=[0]*len(_ix)
    for rn,fin in pr['fins']: a[rn-1]=fin
    _f[_c2p.get(c,c)]=a
HX['1']={'t':[_nt(x['track']) for x in _ix],'f':_f}
_s2=_od['2']; _f={}
for k,order in _s2['fullOrders'].items():
    for i,c in enumerate(order): _f.setdefault(c,[0]*36)[int(k)-1]=i+1
HX['2']={'t':[_nt(t) for t in _s2['tracks']],'f':_f}
_f={}
for i,r in enumerate(done):
    for p_,(c,*_x) in enumerate(r['res']): _f.setdefault(pid[c],[0]*len(done))[i]=p_+1
HX['3']={'t':[r['track'] for r in done],'f':_f}
# stage wins and most-laps-led awards per season, for the driver cards
_X={'1':{},'2':{},'3':{}}
def _bump(s_,p_,i):
    _X[s_].setdefault(p_,[0,0])[i]+=1
for c,pr in _od['1']['profiles'].items():
    _X['1'][_c2p.get(c,c)]=[None,pr['mll']]
_b2=json.load(open('tbcs_payload_backup.json'))['seasons']['2']
for st_ in _b2['stages']:
    for k_ in ('s1','s2','s3'):
        if (st_ or {}).get(k_): _bump('2',str(st_[k_][0]),0)
for m_ in _b2['mll']:
    if m_: _bump('2',str(m_),1)
for r_ in json.load(open('s3_results.json'))['races']:
    for k_ in ('s1','s2'):
        if r_.get(k_): _bump('3',pid[r_[k_][0]],0)
    if r_.get('mll'): _bump('3',pid[r_['mll']],1)
# final points and places
_final={'1':{x['pid']:[x['rank'],x['pts']] for x in _od['1']['standings']},
        '2':{c:[rk,pts[0]] for c,rk,pts in json.load(open('s2_final.json')) if pts}}
_tot={}
for r in done:
    for c,v,sp,m in r['res']: _tot[pid[c]]=_tot.get(pid[c],0)+v
_ord=sorted(_tot,key=lambda p:-_tot[p])
_final['3']={p:[1+sum(_tot[q]>_tot[p] for q in _ord),_tot[p]] for p in _ord}
# same tiebreak as the tower: points, wins, stage wins, average finish, latest finish
def _key(p):
    f=HX['3']['f'].get(p,[]); g=[x for x in f if x]
    return (-_tot[p],-sum(x==1 for x in g),-_X['3'].get(p,[0,0])[0],sum(g)/len(g) if g else 99,[x or 99 for x in f][::-1])
for n_,p in enumerate(sorted(_ord,key=_key)): _final['3'][p]=[n_+1,_tot[p]]
# drivers who only appear by career id need a name
# check the race lists against the career table
_bad=[]
for s_ in ('1','2'):
    for p_,a in HX[s_]['f'].items():
        v=HIST['drivers'].get(p_,{}).get('s'+s_)
        if not v: continue
        f=[x for x in a if x]
        if len(f)!=v['st'] or sum(x==1 for x in f)!=v['w']: _bad.append((s_,p_,len(f),v['st'],sum(x==1 for x in f),v['w']))
print('HISTORY CHECK mismatches',len(_bad),_bad[:6])
_d500=[[s_,next(p_ for p_,a in HX[s_]['f'].items() if a[0]==1)] for s_ in ('1','2','3')]
assert all(HX[s_]['t'][0]=='Daytona' for s_ in '123')
print('DAYTONA 500',_d500)
_mll={}
for c_,pr_ in _od['1']['profiles'].items(): _mll[c_]=_c2p.get(c_,c_)
_s1r=[]
for i_,x_ in enumerate(_ix):
    fin_={p_:a[i_] for p_,a in HX['1']['f'].items() if a[i_]}
    m_=str(x_.get('mll',''))
    _s1r.append({'n':i_+1,'track':_nt(x_['track']),'field':len(fin_),'fin':fin_,'stages':[],'mll':_mll.get(m_,''),'pts':{},'sp':{}})
for r_ in json.load(open('s3_results.json'))['races']:
    for c_,n_ in (r_.get('ledN') or {}).items():
        v_=_X['3'].setdefault(pid[c_],[0,0])
        if len(v_)<3: v_.append(0)
        v_[2]+=n_
XD=json.dumps({'s1r':_s1r,'x':_X,'hx':HX,'fin':_final,'d500':_d500,'sched':sched},separators=(',',':'))
css='''<style>[data-rsub]{display:none!important}
.xb{margin:8px 14px 2px;padding:12px;border:1px solid rgba(255,255,255,.1);border-radius:12px;display:grid;gap:9px;background:rgba(255,255,255,.03)}.xb .ovr{display:flex;gap:12px;align-items:center;margin:0;padding:0;background:none;border:0}.xb .ovr .big{flex:0 0 76px;text-align:center}.xb .ovr .atts{flex:1;display:grid;gap:8px}.xb .att[data-lbk]{cursor:pointer}.xlbd{margin:8px 14px;padding:10px;border:1px solid rgba(25,184,178,.5);border-radius:12px}.xlbd h5{margin:0 0 4px;font:700 13px var(--hd);letter-spacing:1px;text-transform:uppercase}.xlbd small{color:var(--mut);font-size:11px}.xlbd .lbsc{max-height:320px;overflow-y:auto;position:relative}.xlbd table{display:table!important;width:100%!important;font-size:13px}.xlbd tbody{display:table-row-group!important;width:100%}.xlbd td{padding:4px;white-space:nowrap}.xlbd td:nth-child(3){width:100%!important}.xlbd td:last-child{text-align:right}.xlbd tr{cursor:pointer}.xlbd tr.me{background:rgba(25,184,178,.22);font-weight:700}.xb small{color:var(--mut);font-size:11px}.xb .att{grid-template-columns:78px 1fr 30px;gap:6px}.sbar{display:flex;gap:6px;padding:12px 14px 4px}.sbar button{flex:1;font:700 12px var(--hd);letter-spacing:1px;text-transform:uppercase;padding:10px 4px;border-radius:99px;border:1px solid rgba(255,255,255,.14);background:transparent;color:var(--mut)}.sbar button.on{color:#fff;border-color:#19b8b2;background:rgba(25,184,178,.16)}
.xp{padding:4px 14px 18px}.xg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.xt{border:1px solid rgba(255,255,255,.1);border-radius:10px;padding:10px;background:#12161a}.xt small{display:block;font:700 10px var(--hd);letter-spacing:1px;text-transform:uppercase;color:var(--mut)}.xt b{font:italic 800 24px var(--hd);color:#fff}
.xm{display:block;width:100%;text-align:left;border:1px solid rgba(255,255,255,.1);border-radius:10px;background:#12161a;color:#fff;margin-top:8px;overflow:hidden}.xm summary{padding:12px;font:700 13px var(--hd);letter-spacing:1px;text-transform:uppercase;cursor:pointer}.xm .in{padding:0 12px 12px}.xm table{width:100%;font-size:13px}
.prv{margin:10px 0}.xm td{padding:4px 2px}.d5{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 12px}.d5>div{border:1px solid rgba(255,201,51,.45);border-radius:12px;padding:10px 4px;text-align:center;background:rgba(255,201,51,.07);display:flex;flex-direction:column;align-items:center;gap:6px}.d5 small{font:700 10px var(--hd);letter-spacing:1px;color:#ffc933;text-transform:uppercase}.d5 b{font:italic 800 14px var(--hd);text-transform:uppercase}</style>'''
h=h.replace('</head>',css+'<script>window.XD='+XD+';</script></head>',1)
sub('data-t="wade">Wade Tanner','data-t="trk">Track History</button><button data-t="wade">Wade Tanner')
jsX=r'''if(window.SN==='3'){(function(){var m=M3.map,re=function(o){var r={};for(var k in o)r[m[k]||k]=o[k];return r;};
  ['1','2','3'].forEach(function(s){XD.hx[s].f=re(XD.hx[s].f);XD.x[s]=re(XD.x[s]);XD.fin[s]=re(XD.fin[s]);});XD.s1r.forEach(function(r){r.fin=re(r.fin);r.mll=m[r.mll]||r.mll;});XD.d500.forEach(function(x){x[1]=m[x[1]]||x[1];});})();}
function xStats(f){var a=f.filter(Boolean);return a.length?{st:a.length,w:a.filter(function(v){return v===1;}).length,t5:a.filter(function(v){return v<=5;}).length,t10:a.filter(function(v){return v<=10;}).length,avg:a.reduce(function(p,v){return p+v;},0)/a.length,best:Math.min.apply(null,a)}:null;}
function xExtra(car,list){var sw=null,ml=0;list.forEach(function(s){var v=XD.x[s][car];if(v){if(v[0]!=null)sw=(sw||0)+v[0];ml+=v[1];}else if(s!=='1')sw=sw||0;});var ll=null;if(list.indexOf('3')>=0){ll=0;var v3=XD.x['3'][car];if(v3)ll=v3[2]||0;}return (ll!=null?xTile('Laps led',ll):'')+(sw!=null?xTile('Stage wins',sw):'')+xTile('Most laps led',ml);}
function xTile(l,v){return '<div class="xt"><small>'+l+'</small><b>'+v+'</b></div>';}
function xGrid(s,extra){return '<div class="xg">'+(extra||'')+xTile('Starts',s.st)+xTile('Wins',s.w)+xTile('Top 5',s.t5)+xTile('Top 10',s.t10)+xTile('Avg finish',s.avg.toFixed(1))+xTile('Best','P'+s.best)+'</div>';}
function xFold(t,body,open){return '<details class="xm"'+(open?' open':'')+'><summary>'+t+'</summary><div class="in">'+body+'</div></details>';}
function xByTrack(car){var by={};['1','2','3'].forEach(function(s){var a=XD.hx[s].f[car];if(!a)return;a.forEach(function(v,i){if(!v)return;var t=XD.hx[s].t[i];(by[t]=by[t]||[]).push({s:s,v:v});});});return by;}
function xSeason(s,car){var a=XD.hx[s].f[car],st_=a&&xStats(a);if(!st_)return '<div class="call" style="margin-top:12px">Did not race in Season '+s+'.</div>';
  var fin=XD.fin[s][car],hd=HIST.drivers[car]&&HIST.drivers[car]['s'+s];
  var h='<div class="sec">Season '+s+(hd&&String(hd.car)!==String(car).replace(/^[pn]/,'')?' &middot; drove #'+String(hd.car).replace(/^[pn]/,''):'')+'</div>'+xGrid(st_,fin?xTile(s==='3'?'Points place':'Final place',fin[0])+xTile(s==='1'?'Chase points':'Points',fin[1])+xTile('OVR',OVR['s'+s]&&OVR['s'+s][car]!=null?OVR['s'+s][car]:'--'):'');h=h.replace(/<\/div>$/,xExtra(car,[s])+'</div>');
  var wins=[];a.forEach(function(v,i){if(v===1)wins.push('R'+(i+1)+' '+XD.hx[s].t[i]);});
  if(wins.length)h+=xFold('Wins &middot; '+wins.length,wins.join('<br>'));
  h+=xFold('Every race','<table><tr><th>Race</th><th>Track</th><th class="r">Finish</th></tr>'+a.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+esc(XD.hx[s].t[i])+'</td><td class="r">'+(v?'P'+v:'DNS')+'</td></tr>';}).join('')+'</table>');
  return h;}
function xCareer(car){var all=[];['1','2','3'].forEach(function(s){all=all.concat(XD.hx[s].f[car]||[]);});var c=xStats(all);if(!c)return xGame(car)+'<div class="call" style="margin-top:12px">No starts yet. New to the series.</div>';
  var h=xGame(car)+'<div class="sec">Career</div>'+xGrid(c).replace(/<\/div>$/,xExtra(car,['1','2','3'])+'</div>');
  var now=xStats(XD.hx['3'].f[car]||[]),fin=XD.fin['3'][car];
  if(now&&fin)h+='<div class="sec">Season 3 right now</div><div class="xg">'+xTile('Place',fin[0])+xTile('Points',fin[1])+xTile('Avg finish',now.avg.toFixed(1))+'</div>';
  var d5=['1','2','3'].map(function(s){var v=(XD.hx[s].f[car]||[])[0];return xTile('Season '+s,v?(v===1?'WON':'P'+v):'--');}).join('');
  h+='<div class="sec">Daytona 500</div><div class="xg">'+d5+'</div>';
  var by=xByTrack(car),tr=Object.keys(by).map(function(t){var f=by[t].map(function(x){return x.v;}),q=xStats(f);return {t:t,q:q};}).filter(function(x){return x.q.st>1;}).sort(function(x,y){return x.q.avg-y.q.avg;});
  var tb=function(l){return '<table><tr><th>Track</th><th class="r">Starts</th><th class="r">Wins</th><th class="r">Avg</th></tr>'+l.map(function(x){return '<tr><td>'+esc(x.t)+'</td><td class="r">'+x.q.st+'</td><td class="r">'+x.q.w+'</td><td class="r">'+x.q.avg.toFixed(1)+'</td></tr>';}).join('')+'</table>';};
  if(tr.length){h+=xFold('Best tracks',tb(tr.slice(0,5)),true)+xFold('Worst tracks',tb(tr.slice(-5).reverse()))+xFold('Every track',tb(tr));}
  var hd=HIST.drivers[car];if(hd){var aw=hAwards(car);if(aw)h+=xFold('Awards','<div class="haw">'+aw+'</div>');}
  return h;}
var GCOL={'Superspeedway':'ss','Speedway':'spd','Intermediate':'int','Short Track':'short','Short Intermediate':'short','Concrete':'con','Road Course':'road','Martinsville':'mart'};
var TTY={'Daytona':'Superspeedway','Talladega':'Superspeedway','Atlanta':'Superspeedway','Indianapolis':'Speedway','Pocono':'Speedway','Michigan':'Speedway','Bristol':'Concrete','Dover':'Concrete','Nashville':'Concrete','Iowa':'Short Intermediate','New Hampshire':'Short Track','North Wilkesboro':'Short Track','Phoenix':'Short Intermediate','Richmond':'Short Track','Gateway':'Short Intermediate','Martinsville':'Martinsville','COTA':'Road Course','San Diego':'Road Course','Sonoma':'Road Course','Watkins Glen':'Road Course','Chicago':'Road Course','Chicago Street Course':'Road Course'};
function ttyOf(t){return TTY[t]||'Intermediate';}
function xGame(car){var g=OVR.game[car],by=xByTrack(car),ty={};Object.keys(by).forEach(function(t){var k=ttyOf(t);ty[k]=(ty[k]||[]).concat(by[t].map(function(x){return x.v;}));});
  var h='<div class="sec">Rating now</div><div class="xg">'+xTile('League history',OVR.hist[car]!=null?OVR.hist[car]:'NR')+xTile('NASCAR 26',g?g.ovr:'--')+xTile('Season 3 power',OVR.all[car]!=null?OVR.all[car]:'NR')+'</div>';
  h+=xFold('Track types: game vs your league','<table><tr><th>Type</th><th class="r">Game</th><th class="r">Avg finish</th><th class="r">Starts</th></tr>'+Object.keys(GCOL).map(function(k){var q=xStats(ty[k]||[]);return '<tr><td>'+k+'</td><td class="r">'+(g?g[GCOL[k]]:'--')+'</td><td class="r">'+(q?q.avg.toFixed(1):'--')+'</td><td class="r">'+(q?q.st:0)+'</td></tr>';}).join('')+'</table>');
  return h;}
function gameTop(t,n){var k=GCOL[ttyOf(t)];return Object.keys(OVR.game).filter(function(p){return byCar[p]&&byCar[p].tag;}).sort(function(a,b){return OVR.game[b][k]-OVR.game[a][k];}).slice(0,n).map(function(p){return {p:p,v:OVR.game[p][k]};});}
function histTop(t,n){var by={};['1','2','3'].forEach(function(s){var x=XD.hx[s];x.t.forEach(function(tr,i){if(tr!==t)return;Object.keys(x.f).forEach(function(p){if(x.f[p][i])(by[p]=by[p]||[]).push(x.f[p][i]);});});});
  return Object.keys(by).filter(function(p){return byCar[p]&&byCar[p].tag&&by[p].length>1;}).map(function(p){return {p:p,q:xStats(by[p])};}).sort(function(a,b){return a.q.avg-b.q.avg;}).slice(0,n);}
function miniList(l,val){return '<table>'+l.map(function(x){return '<tr data-car="'+esc(x.p)+'"><td>'+chip(x.p,'sm')+'</td><td>'+hName(x.p)+'</td><td class="r">'+val(x)+'</td></tr>';}).join('')+'</table>';}
function racePreview(){var t=XD.sched[XD.hx['3'].t.length];if(window.SN!=='3'||!t)return '';var hb=histTop(t,5);
  return '<details class="xm prv"><summary>Next up: '+esc(t)+' &middot; who to watch</summary><div class="in">'+(hb.length?'<div class="sec">Best in your league here</div>'+miniList(hb,function(x){return x.q.avg.toFixed(1)+' avg';}):'<div class="call">No league history here yet.</div>')+'<div class="sec">Game favorites &middot; '+ttyOf(t)+'</div>'+miniList(gameTop(t,5),function(x){return x.v;})+'</div></details>';}
function homeLayout(){if(st.tab!=='tower'||st.sn==='1')return;var m=document.getElementById('main'),end=[m.querySelector('.wade'),null,null];
  var ch=m.querySelector('[aria-label^="Open the"]');if(ch)m.appendChild(ch.parentNode===m?ch:ch.closest('#main > *'));
  var w=m.querySelector('.wade');if(w)m.appendChild(w);
  var d=m.querySelector('.d5');if(d){if(d.previousElementSibling)m.appendChild(d.previousElementSibling);m.appendChild(d);}
  if(window.SN==='3'&&XD.hx['3'].t.length<2){var c=m.querySelectorAll('.cards > .card');if(c.length===4){c[2].remove();c[3].remove();}}}
function xBars(car,k){var list=k==='c'?['1','2','3']:[k],all={},ran=0;
  list.forEach(function(s){ran+=XD.hx[s].t.length;Object.keys(XD.hx[s].f).forEach(function(c){var o=all[c]||(all[c]={f:[],sw:0,ml:0,ll:0}),v=XD.x[s][c];o.f=o.f.concat(XD.hx[s].f[c].filter(Boolean));if(v){o.sw+=v[0]||0;o.ml+=v[1];o.ll+=v[2]||0;}});});
  var me=all[car];if(!me||!me.f.length)return '';
  var min=Math.min(5,ran);if(me.f.length<min)return '<div class="xb"><small>Rating bars show after '+min+' starts.</small></div>';
  var ids=Object.keys(all).filter(function(c){return all[c].f.length>=min;});
  function share(o,m){return o.f.filter(function(v){return v<=m;}).length/o.f.length;}
  function mean(o){return o.f.reduce(function(a,v){return a+v;},0)/o.f.length;}
  XLB={car:car,k:k,n:ids.length,rows:{}};
  function row(l,fn,open,show){var mine=fn(me),r=1+ids.filter(function(c){return fn(all[c])>mine+1e-9;}).length,p=ids.length>1?(ids.length-r)/(ids.length-1):1,col=ptColor(p);
    var list=ids.map(function(c){var v=fn(all[c]);return {c:c,v:v,txt:show?show(all[c]):v};}).sort(function(a,b){return b.v-a.v;});
    list.forEach(function(q){q.r=1+list.filter(function(z){return z.v>q.v+1e-9;}).length;});XLB.rows[l]=list;
    var zero=mine===0&&l!=='Finish'&&l!=='Consistency';
    return '<div class="att" data-lbk="'+l+'"><span>'+l+'</span><i>'+(zero?'':'<u style="width:'+Math.round(40+p*59)+'%;background:'+col+'"></u>')+'</i><b style="color:'+(zero?'var(--mut)':col)+'">'+(zero?'0':ordS(r))+'</b></div>';}
  function pct(m){return function(o){var n=o.f.filter(function(v){return v<=m;}).length;return n+' &middot; '+Math.round(100*n/o.f.length)+'%';};}
  var src={c:'all','1':'s1','2':'s2','3':'all'}[k],o_=OVR[src]&&OVR[src][car];
  var rows=row('Finish',function(o){return -mean(o);},'st',function(o){return mean(o).toFixed(1)+' avg';})+row('Wins',function(o){return o.f.filter(function(v){return v===1;}).length;},'w')+row('Top 5',function(o){return share(o,5);},'t5',pct(5))+row('Top 10',function(o){return share(o,10);},'t10',pct(10))+row('Consistency',function(o){var m=mean(o);return -(m+Math.sqrt(o.f.reduce(function(a,v){return a+(v-m)*(v-m);},0)/o.f.length));},null,function(o){var m=mean(o);return (m+Math.sqrt(o.f.reduce(function(a,v){return a+(v-m)*(v-m);},0)/o.f.length)).toFixed(1);})+(k==='1'?'':row('Stages',function(o){return o.sw;}))+row('Most led',function(o){return o.ml;})+(k==='3'||k==='c'?row('Laps led',function(o){return o.ll;}):'');
  var hd=HIST.drivers[car]&&HIST.drivers[car]['s'+k],drove=hd&&String(hd.car).replace(/^[pn]/,'')!==String(car).replace(/^[pn]/,'')?' &middot; drove #'+String(hd.car).replace(/^[pn]/,''):'';
  return '<div class="xb"><div class="ovr"><div class="big"><small>'+(k==='c'?'CAREER':'SEASON '+k)+' OVR</small>'+(o_==null?'NR':o_)+'</div><div class="atts">'+rows+'</div></div><small>Tap a bar for the leader board &middot; '+ids.length+' drivers'+drove+(k==='c'?' &middot; laps led counted from Season 3':'')+'</small></div>';}
var XLB=null;
function ordS(r){var t=r%100;return r+((t>10&&t<14)?'th':['th','st','nd','rd'][r%10]||'th');}
var LBNOTE={Finish:'Average finish, lower is better',Consistency:'Average finish plus the spread, lower is better'};
document.addEventListener('click',function(e){var x=e.target.closest&&e.target.closest('[data-lbk]');if(!x||!XLB)return;e.stopPropagation();
  var box=x.closest('.xb'),l=x.getAttribute('data-lbk'),old=box.parentNode.querySelector('.xlbd'),same=old&&old.getAttribute('data-for')===l;if(old)old.remove();if(same)return;
  var d=document.createElement('div');d.className='xlbd';d.setAttribute('data-for',l);
  d.innerHTML='<h5>'+l+' leader board</h5>'+(LBNOTE[l]?'<small>'+LBNOTE[l]+'</small>':'')+'<div class="lbsc"><table>'+XLB.rows[l].map(function(q){return '<tr class="'+(q.c===XLB.car?'me':'')+'" data-golink="d" data-to="'+esc(q.c)+'"><td>'+q.r+'</td><td>'+chip(q.c,'sm')+'</td><td>'+hName(q.c)+'</td><td class="r">'+q.txt+'</td></tr>';}).join('')+'</table></div>';
  box.parentNode.insertBefore(d,box.nextSibling);var m=d.querySelector('tr.me');if(m)d.querySelector('.lbsc').scrollTop=Math.max(0,m.offsetTop-90);},true);
var DSC={},CARDK=null,CBASE=null;
function remapSeason(src,m){var mk=function(c){return m[c]||c;},ko=function(o){if(!o)return o;var r={};for(var k in o)r[mk(k)]=o[k];return r;};
  src.drivers.forEach(function(d){d.car=mk(d.car);});
  src.races.forEach(function(r){['fin','pts','sp','qual','lap','down','qlap','led','ledN'].forEach(function(k){if(r[k]&&!Array.isArray(r[k]))r[k]=ko(r[k]);});if(r.mll)r.mll=mk(r.mll);if(r.stages)r.stages=r.stages.map(function(a){return (a||[]).map(mk);});});return src;}
function seasonData(k,base){if(k===window.SN)return base;if(DSC[k])return DSC[k];var d;
  if(k==='c'){var all=[],by={},tt={},sc=[];['1','2','3'].forEach(function(s){var q=seasonData(s,base);Object.assign(tt,q.trackTypes||{});q.drivers.forEach(function(x){by[x.car]=by[x.car]||x;});q.races.forEach(function(r,i){all.push(Object.assign({},r,{lbl:'S'+s+' R'+(i+1),n:all.length+1}));sc.push(r.track);});});
    base.drivers.forEach(function(x){by[x.car]=x;});d=Object.assign({},base,{races:all,schedule:sc,trackTypes:tt,scheduleDates:[],allStar:null,totals:null,drivers:Object.keys(by).map(function(c){return by[c];})});return DSC[k]=d;}
  if(k==='1'){var ids={},tt={},seen=base.trackTypes||{};XD.s1r.forEach(function(r){Object.keys(r.fin).forEach(function(c){ids[c]=1;});tt[r.track]=seen[r.track]||ttyOf(r.track);});
    d=Object.assign({},base,{races:XD.s1r,schedule:XD.hx['1'].t,trackTypes:tt,scheduleDates:[],allStar:null,totals:null,drivers:Object.keys(ids).map(function(c){return byCar[c]||{car:c,name:HIST.names[c]||c,tag:'',team:'',c1:'#2A2F35',c2:'#111',plate:'dark'};})});}
  else{d=JSON.parse(document.getElementById(k==='3'?'pace-data3':'pace-data').textContent);var m=M3.map;if(window.SN!=='3'){var inv={};for(var q in m)inv[m[q]]=q;m=inv;}remapSeason(d,m);}
  return DSC[k]=d;}
function cardRestore(){if(!CBASE)return;D=CBASE.D;byCar=CBASE.byCar;LED_ON=CBASE.L;R=CBASE.R;st.n=CBASE.n;CBASE=null;}
function cardTab(car,k){cardRestore();CARDK=k;if(k!==window.SN){var base=D,d=seasonData(k,base);CBASE={D:base,byCar:byCar,R:R,n:st.n,L:LED_ON};LED_ON=k!=='c'&&d.races.some(function(r){return !!r.ledN;});var by=Object.assign({},byCar);d.drivers.forEach(function(x){if(!by[x.car])by[x.car]=x;});D=d;byCar=by;R=d.races.length;st.n=R;}
  detail(car,true);document.getElementById('sheet').scrollTop=0;}
function cardExtras(car){var sh=document.getElementById('sheet'),dh=sh.querySelector('.dh');if(!dh)return;var k=CARDK||'c';
  var live=document.createElement('div');while(dh.nextSibling)live.appendChild(dh.nextSibling);
  var tabs=live.querySelector('#ctabs');while(tabs&&live.firstChild&&live.firstChild!==tabs)live.removeChild(live.firstChild);
  Array.prototype.forEach.call(live.querySelectorAll('.tpn[data-p="ov"] .sec'),function(s){var t=s.textContent.trim().toLowerCase();if(t==='career'||t==='consistency'||t==='awards'){var n=s.nextElementSibling;while(n&&!n.classList.contains('sec')){var z=n.nextElementSibling;n.remove();n=z;}s.remove();}});
  var bar=document.createElement('div');bar.className='sbar';var bars=document.createElement('div');bars.innerHTML=xBars(car,k);
  var pane=document.createElement('div');pane.className='xp';
  pane.style.display='none';if(k==='c'){var ov=live.querySelector('.tpn[data-p="ov"]');if(ov){var hr=ov.querySelector('.hrow');if(hr)hr.remove();ov.insertAdjacentHTML('afterbegin',xCareer(car));}}{var f=k!=='c'&&XD.fin[k][car],h0=live.querySelector('.hrow > div');
    if(f&&h0){var t=f[0]%100,o=f[0]+((t>10&&t<14)?'th':['th','st','nd','rd'][f[0]%10]||'th');h0.querySelector('b').textContent=f[1];var em=h0.querySelector('em');em.textContent=o+(k==='3'?' in points':' final');h0.querySelector('span').textContent=k==='1'&&f[1]<600?'Chase points':'Points';}
    if(k==='1'||k==='c'){live.classList.add('s1c');Array.prototype.forEach.call(live.querySelectorAll('table'),function(tb){var hs=Array.prototype.map.call(tb.querySelectorAll('tr:first-child th'),function(x){return x.textContent.trim();});['Stg','Pts'].forEach(function(n){var i=hs.indexOf(n);if(i>=0)Array.prototype.forEach.call(tb.rows,function(r){if(r.cells[i])r.cells[i].style.display='none';});});});
      Array.prototype.forEach.call(live.querySelectorAll('.cs,.mini span,.st > div,.g,.sr,.hg'),function(e){var x=e.textContent;if(/stage|pts|points per/i.test(x)&&e!==h0)e.style.display='none';});
      Array.prototype.forEach.call(live.querySelectorAll('.r4 > div,.rec'),function(e){var l=e.querySelector('span');if(l&&/points/i.test(l.textContent))e.style.display='none';});
      Array.prototype.forEach.call(live.querySelectorAll('.tyt em'),function(e){e.textContent=e.textContent.replace(/\s*·\s*-?\d+ pts/,'');});
      if(k==='c')Array.prototype.forEach.call(live.querySelectorAll('.rec em,.tyt span'),function(e){var w=document.createTreeWalker(e,4),n;while((n=w.nextNode()))n.nodeValue=n.nodeValue.replace(/\bR(\d+)\b/g,function(q,i){var r=D.races[i-1];return r&&r.lbl?r.lbl:q;});});}
    if(k!==window.SN){var av=live.querySelectorAll('.hrow > div em')[1];if(av)av.textContent='';}}
  if(k==='c'&&!CBASE){cardTab(car,'c');return;}
  [['c','Career'],['3','Season 3'],['2','Season 2'],['1','Season 1']].forEach(function(x){var b=document.createElement('button');b.type='button';b.setAttribute('data-k',x[0]);b.textContent=x[1];b.className=x[0]===k?'on':'';b.onclick=function(){cardTab(car,x[0]);};bar.appendChild(b);});
  sh.appendChild(bar);sh.appendChild(bars);sh.appendChild(pane);sh.appendChild(live);}
function d500Strip(){return '<div class="sec">Daytona 500 champions</div><div class="d5">'+XD.d500.map(function(x){return '<div data-car="'+esc(x[1])+'"><small>Season '+x[0]+'</small>'+chip(x[1])+'<b>'+hName(x[1]).replace(/ #\d+$/,'')+'</b></div>';}).join('')+'</div>';}
function trackPage(){var list=[],seen={};XD.sched.forEach(function(t){if(!seen[t]){seen[t]=1;list.push(t);}});
  ['1','2'].forEach(function(s){XD.hx[s].t.forEach(function(t){if(!seen[t]){seen[t]=1;list.push(t);}});});
  var nxt=XD.sched[XD.hx['3'].t.length];if(!st.trk)st.trk=nxt||'Daytona';var t=st.trk;
  var h=d500Strip()+'<div class="sec">Pick a track'+(nxt?' &middot; next up: '+esc(nxt):'')+'</div><div class="vb" style="flex-wrap:wrap">'+list.map(function(x){return '<button data-trkpick="'+esc(x)+'" class="'+(x===t?'on':'')+'">'+esc(x)+'</button>';}).join('')+'</div>';
  var wins=[],by={};['1','2','3'].forEach(function(s){var x=XD.hx[s];x.t.forEach(function(tr,i){if(tr!==t)return;Object.keys(x.f).forEach(function(p){var v=x.f[p][i];if(!v)return;(by[p]=by[p]||[]).push(v);if(v===1)wins.push([s,i+1,p]);});});});
  h+='<div class="sec">'+esc(t)+' winners</div>'+(wins.length?'<table><tr><th>Season</th><th>Race</th><th>Winner</th></tr>'+wins.map(function(w){return '<tr data-car="'+esc(w[2])+'"><td>'+w[0]+'</td><td>'+w[1]+'</td><td>'+hName(w[2])+'</td></tr>';}).join('')+'</table>':'<div class="call">No race here yet.</div>');
  var best=Object.keys(by).filter(function(p){return byCar[p]&&byCar[p].tag&&by[p].length>1;}).map(function(p){return {p:p,q:xStats(by[p])};}).sort(function(a,b){return (a.q.avg-b.q.avg)||(b.q.w-a.q.w);}).slice(0,10);
  h+='<div class="sec">Game favorites &middot; '+ttyOf(t)+'</div>'+miniList(gameTop(t,8),function(x){return x.v;});
  if(best.length)h+='<div class="sec">Who has run well here</div>'+best.map(function(x,i){return '<div class="rr" data-car="'+esc(x.p)+'"><div class="rk">'+(i+1)+'</div>'+chip(x.p)+'<div><div class="n1">'+hName(x.p)+'</div><div class="n2">'+x.q.st+' starts &middot; '+x.q.w+(x.q.w===1?' win':' wins')+' &middot; OVR '+(OVR.all[x.p]!=null?OVR.all[x.p]:'NR')+'</div></div><div class="rt"><div class="rating">'+x.q.avg.toFixed(1)+'</div></div></div>';}).join('')+'<div class="leg">Average finish across all seasons. Current drivers with 2 or more starts here.</div>';
  return h;}
'''
sub('function render(){',jsX+'function render(){')
sub("st.tab==='pace'?ovrRank()","st.tab==='trk'?trackPage():st.tab==='pace'?ovrRank()")
sub("seasonBar()+(st.sn==='1'?s1View():wadeCard()+tower(L))","seasonBar()+(st.sn==='1'?s1View():wadeCard()+d500Strip()+racePreview()+tower(L))")
sub('bindLB(car);bindTabs();\n  openSheet();','bindLB(car);bindTabs();\n  cardExtras(car);\n  openSheet();')
sub("No starts yet this season.</div></div>';\n    openSheet();return;","No starts yet this season.</div></div>';\n    cardExtras(car);openSheet();return;")
sub("wadeBind();\n","wadeBind();homeLayout();\n  Array.prototype.forEach.call(document.querySelectorAll('[data-trkpick]'),function(el){el.addEventListener('click',function(){st.trk=el.getAttribute('data-trkpick');render();});});\n")
h=h.replace("<span>Start <b>'+(q?'P'+q:'–')+'</b></span>","").replace("<span>Start <b>'+(dq?'DNQ':'P'+q)+'</b></span>","")

# tower shows wins only; stage and laps-led items live on the driver card
_a='function stars(x){return winSticker(x.wins,x.car)+stgSticker(x.car)+mllSticker(x.car);}'
assert _a in h
h=h.replace(_a,'function stars(x){return winSticker(x.wins,x.car);}')
exec(open('scripts/patch_links.py').read())
_m='function render(){'
assert _m in h
h=h.replace(_m,_m+'cardRestore();',1)
_m='function detail(car){'
assert _m in h
h=h.replace(_m,'function detail(car,keep){if(!keep){cardRestore();CARDK="c";}',1)
_m="function closeSheet(){"
assert _m in h
h=h.replace(_m,_m+'cardRestore();',1)
# the back-button wrapper has to pass the tab-switch flag through
_m="detail=function(c){CURSH=['car',c];_detail(c);push();};"
assert _m in h
h=h.replace(_m,"detail=function(c,keep){CURSH=['car',c];_detail(c,keep);if(!keep)push();};",1)
# one laps-led box, and a plain note about when counting began
_a="+chipS(x.ledCounted?x.ledMost:'N/A','Most led','ledm')+'</div>'"
assert _a in h
h=h.replace(_a,"+'</div>'")
h=h.replace("grid-template-columns:repeat(2,1fr)\">'+chipS(x.ledCounted","grid-template-columns:1fr\">'+chipS(x.ledCounted")
h=h.replace("This league records who led the most laps, not lap counts.","Lap counts are recorded from Season 3 on.")
# Tracks tab: one tile per race, so a track visited twice shows both
_m="sched.forEach(function(t){\n    var ri=-1; for(var k=0;k<N;k++){ if(D.races[k]&&D.races[k].track===t){ri=k;break;} }\n"
assert _m in h,'tracks loop'
h=h.replace(_m,"var visits=[];sched.forEach(function(t){var n=0;for(var k=0;k<N;k++){if(D.races[k]&&D.races[k].track===t){visits.push([t,k]);n++;}}if(!n)visits.push([t,-1]);});\n  visits.forEach(function(v){var t=v[0],ri=v[1];\n",1)
for _a,_b in [("stroke=\"'+d.c1+'\" stroke-width=\"2.5\"","stroke=\"'+paintCol+'\" stroke-width=\"2.5\""),("r=\"4\" fill=\"'+d.c1+'\"","r=\"4\" fill=\"'+paintCol+'\""),("<span style=\"color:var(--mut);font-size:11px\">R'+(ri+1)+'</span>","<span style=\"color:var(--mut);font-size:11px\">'+(D.races[ri].lbl||'R'+(ri+1))+'</span>"),("h+='<tr><td>'+(k+1)+'</td>","h+='<tr><td style=\"white-space:nowrap\">'+(D.races[k].lbl||k+1)+'</td>"),("for(var j=0;j<N;j++) svg+=","for(var j=0;j<N;j+=Math.max(1,Math.ceil(N/8))) svg+=")]:
    assert _a in h,_a
    h=h.replace(_a,_b,1)
exec(open('scripts/patch_rivalry.py').read())
