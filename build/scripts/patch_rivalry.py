# Family Rivalry page: #27 vs #15 vs #13
def _rep(a,b):
    global h
    assert a in h,a
    h=h.replace(a,b,1)
_js=r'''var FAM=['27','15','13'];
function rvScopes(k){return k==='c'?['1','2','3']:[k];}
function rvRaces(k){var out=[];rvScopes(k).forEach(function(s){var x=XD.hx[s];x.t.forEach(function(t,i){var f={};FAM.forEach(function(c){var v=(x.f[c]||[])[i];if(v)f[c]=v;});out.push({s:s,n:i+1,t:t,f:f});});});return out;}
function rvStat(k,c,R){var f=R.map(function(r){return r.f[c];}).filter(Boolean);if(!f.length)return null;var sw=null,ml=0;rvScopes(k).forEach(function(s){var v=XD.x[s][c];if(s!=='1')sw=(sw||0)+(v&&v[0]||0);ml+=v?v[1]:0;});var q=xStats(f);q.sw=sw;q.ml=ml;q.ll=null;if(k==='3'||k==='c'){var v3=XD.x['3'][c];q.ll=v3&&v3[2]||0;}return q;}
function rivalPage(){var k=st.rv||window.SN,R=rvRaces(k),S={};FAM.forEach(function(c){S[c]=rvStat(k,c,R);});
  var who=FAM.filter(function(c){return S[c];});
  var h='<div class="vb">'+[['3','Season 3'],['2','Season 2'],['1','Season 1'],['c','All time']].map(function(x){return '<button data-rv="'+x[0]+'" class="'+(k===x[0]?'on':'')+'">'+x[1]+'</button>';}).join('')+'</div>';
  function row(l,get,low,fmt){var v=who.map(function(c){return get(c);}),n=v.filter(function(x){return x!=null;});if(!n.length)return '';var best=low?Math.min.apply(null,n):Math.max.apply(null,n);
    return '<tr><td>'+l+'</td>'+v.map(function(x){return '<td class="r'+(x===best&&n.length>1&&n.some(function(y){return y!==best;})?' rvb':'')+'">'+(x==null?'&ndash;':(fmt?fmt(x):x))+'</td>';}).join('')+'</tr>';}
  var fin=function(c,i){var v=k!=='c'&&XD.fin[k][c];return v?v[i]:null;};
  h+='<div class="sec">Tale of the tape</div><table class="rvt"><tr><th></th>'+who.map(function(c){return '<th class="r" data-car="'+c+'">'+chip(c,'sm')+'</th>';}).join('')+'</tr>'+
    (k==='c'?'':row('Points place',function(c){return fin(c,0);},true)+row(k==='1'?'Chase points':'Points',function(c){return fin(c,1);}))+
    row('Starts',function(c){return S[c].st;})+row('Wins',function(c){return S[c].w;})+row('Top 5',function(c){return S[c].t5;})+row('Top 10',function(c){return S[c].t10;})+
    row('Avg finish',function(c){return S[c].avg;},true,function(x){return x.toFixed(1);})+row('Best finish',function(c){return S[c].best;},true,function(x){return 'P'+x;})+
    row('Stage wins',function(c){return S[c].sw;})+row('Most laps led',function(c){return S[c].ml;})+row(k==='c'?'Laps led (S3 on)':'Laps led',function(c){return S[c].ll;})+'</table>';
  var pairs=[['27','15'],['27','13'],['15','13']],hh='';
  pairs.forEach(function(p){var a=0,b=0;R.forEach(function(r){if(r.f[p[0]]&&r.f[p[1]]){if(r.f[p[0]]<r.f[p[1]])a++;else b++;}});if(!a&&!b)return;
    hh+='<div class="rvh"><span data-car="'+p[0]+'">'+chip(p[0],'sm')+'</span><b class="'+(a>b?'rvb':'')+'">'+a+'</b><i><u style="width:'+Math.round(100*a/(a+b))+'%"></u></i><b class="'+(b>a?'rvb':'')+'">'+b+'</b><span data-car="'+p[1]+'">'+chip(p[1],'sm')+'</span></div>';});
  h+='<div class="sec">Head to head &middot; who finished ahead</div>'+(hh||'<div class="call">No races together yet.</div>');
  var both=R.filter(function(r){return r.f['27']&&r.f['15'];});
  if(both.length>1){var d=0,pts=both.map(function(r){d+=r.f['27']<r.f['15']?1:-1;return d;}),m=Math.max(1,Math.max.apply(null,pts.map(Math.abs))),W=320,H=110;
    var X=function(i){return 8+(W-16)*i/(pts.length-1);},Y=function(v){return H/2-(H/2-12)*v/m;};
    h+='<div class="sec">The swing &middot; #27 vs #15</div><div class="g" style="padding:8px 6px"><svg viewBox="0 0 '+W+' '+H+'" width="100%" role="img" aria-label="Head to head lead by race"><line x1="8" x2="'+(W-8)+'" y1="'+H/2+'" y2="'+H/2+'" stroke="#4a525b"/><path d="'+pts.map(function(v,i){return (i?'L':'M')+X(i)+','+Y(v);}).join('')+'" fill="none" stroke="#19b8b2" stroke-width="2.5"/><text x="8" y="11" fill="#8b929c" font-size="10">#27 ahead</text><text x="8" y="'+(H-3)+'" fill="#8b929c" font-size="10">#15 ahead</text></svg></div>';}
  h+='<div class="sec">Best tracks</div>';
  who.forEach(function(c){var by={};R.forEach(function(r){if(r.f[c])(by[r.t]=by[r.t]||[]).push(r.f[c]);});
    var l=Object.keys(by).map(function(t){return {t:t,q:xStats(by[t])};}).filter(function(x){return x.q.st>=(k==='c'?2:1);}).sort(function(a,b){return a.q.avg-b.q.avg||b.q.w-a.q.w;}).slice(0,3);
    if(l.length)h+='<div class="rvk"><span data-car="'+c+'">'+chip(c,'sm')+'</span><div>'+l.map(function(x){return '<p><span>'+esc(x.t)+'</span><b>'+x.q.avg.toFixed(1)+' avg'+(x.q.w?' &middot; '+x.q.w+(x.q.w>1?' wins':' win'):'')+'</b></p>';}).join('')+'</div></div>';});
  var last=R.filter(function(r){return Object.keys(r.f).length>1;}).slice(-5).reverse();
  if(last.length)h+='<div class="sec">'+(last.length>1?'Last '+last.length+' meetings':'Last meeting')+'</div><table><tr><th>Race</th><th>Track</th>'+who.map(function(c){return '<th class="r">#'+c+'</th>';}).join('')+'</tr>'+last.map(function(r){var m=Math.min.apply(null,Object.keys(r.f).map(function(c){return r.f[c];}));return '<tr><td style="white-space:nowrap">S'+r.s+' R'+r.n+'</td><td>'+esc(r.t)+'</td>'+who.map(function(c){return '<td class="r'+(r.f[c]===m?' rvb':'')+'">'+(r.f[c]?'P'+r.f[c]:'&ndash;')+'</td>';}).join('')+'</tr>';}).join('')+'</table>';
  return h;}
function rvLink(){return '<button type="button" class="more rvgo" data-gotab="riv">Family rivalry: #27 vs #15 vs #13 &rsaquo;</button>';}
'''
_rep('function trackPage(){',_js+'function trackPage(){')
_rep('data-t="trk">Track History','data-t="riv">Family Rivalry</button><button data-t="trk">Track History')
_rep("st.tab==='trk'?trackPage()","st.tab==='riv'?rivalPage():st.tab==='trk'?trackPage()")
_rep("seasonBar()+(st.sn==='1'?s1View():","seasonBar()+rvLink()+(st.sn==='1'?s1View():")
_rep("Array.prototype.forEach.call(document.querySelectorAll('[data-trkpick]'),","Array.prototype.forEach.call(document.querySelectorAll('[data-rv]'),function(el){el.addEventListener('click',function(){st.rv=el.getAttribute('data-rv');render();});});\n  Array.prototype.forEach.call(document.querySelectorAll('[data-trkpick]'),")
_rep('</head>','<style>.rvgo{width:100%;margin:0 0 10px}table.rvt th .pl,table.rvt td{vertical-align:middle}table.rvt td{padding:7px 4px}.rvb{color:#2ee6a0!important;font-weight:800}.rvh{display:flex;align-items:center;gap:8px;margin:0 0 10px}.rvh i{flex:1;height:10px;border-radius:6px;background:#3a4049;overflow:hidden}.rvh u{display:block;height:100%;background:#19b8b2}.rvh b{font:800 18px var(--hd);min-width:26px;text-align:center}.rvk{display:flex;gap:10px;align-items:flex-start;margin:0 0 10px;padding:10px;border:1px solid rgba(255,255,255,.1);border-radius:12px}.rvk>div{flex:1}.rvk p{display:flex;justify-content:space-between;margin:2px 0;font-size:13px}</style></head>')
# one big rating on the card: the badge up top follows the season tab
_rep("return '<div class=\"xb\"><div class=\"ovr\"><div class=\"big\"><small>'+(k==='c'?'CAREER':'SEASON '+k)+' OVR</small>'+(o_==null?'NR':o_)+'</div><div class=\"atts\">'","return '<div class=\"xb\"><div class=\"ovr\"><div class=\"atts\">'")
_rep("var bar=document.createElement('div');bar.className='sbar';var bars=","var tb=dh.querySelector('.rtab');if(tb){var ov_=OVR[{c:'all','1':'s1','2':'s2','3':'all'}[k]][car],tc=tier(ov_);tb.style.background=tc[0];tb.style.color=tc[1];tb.querySelector('b').textContent=ov_==null?'NR':ov_;tb.querySelector('span').textContent=k==='1'||k==='2'?'S'+k+' OVR':'OVR';}\n  var bar=document.createElement('div');bar.className='sbar';var bars=")
_a="function xGame(car){";_i=h.index(_a);_j=h.index("return h;}",_i)
h=h[:_j]+"return xFold('More ratings',h);}"+h[_j+len("return h;}"):]
exec(open('scripts/patch_numbers.py').read())
exec(open('scripts/patch_trophy.py').read())
