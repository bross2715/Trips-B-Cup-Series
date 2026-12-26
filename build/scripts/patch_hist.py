exec(open('scripts/history.py').read())
js=r'''
var HIST=__HIST__;
function hF(v){return v==null?'--':v.toFixed(1);}
function hName(p){return esc(HIST.names[p]||p);}
function hAwards(p){var g={};(HIST.drivers[p].awards||[]).forEach(function(a){(g[a.t]=g[a.t]||[]).push(a.s);});
  return Object.keys(g).map(function(t){return '<span class="tag'+(t==='Series Champion'?' gold':'')+'">'+(t==='Series Champion'?'&#127942; ':'')+esc(t)+' <small>Season '+g[t].sort().join(', ')+'</small></span>';}).join('');}
function careerHTML(p){var h=HIST.drivers[p];if(!h)return '';
  function row(l,s){return '<tr><td>'+l+'</td><td class="r">'+(s?hF(s.rtg):'--')+'</td><td class="r">'+(s?s.st:'--')+'</td><td class="r">'+(s?s.w:'--')+'</td><td class="r">'+(s?s.t5:'--')+'</td><td class="r">'+(s?s.t10:'--')+'</td><td class="r">'+(s?s.avg.toFixed(1):'--')+'</td></tr>';}
  var a=hAwards(p);
  return '<div class="sec">Career</div><table class="hist"><tr><th>Season</th><th class="r">Rtg</th><th class="r">Starts</th><th class="r">Wins</th><th class="r">T5</th><th class="r">T10</th><th class="r">Avg</th></tr>'+row('Season 1'+(h.s1&&h.s1.car!==p?' <small>#'+h.s1.car+'</small>':''),h.s1)+row('Season 2',h.s2)+row('<b>Career</b>',h.career)+'</table>'+(a?'<div class="sec">Awards</div><div class="haw">'+a+'</div>':'');}
function histTab(){var v=st.hv||'career',h='<div class="vb">'+[['career','All-time'],['s1','Season 1'],['awards','Awards']].map(function(b){return '<button data-hv="'+b[0]+'" class="'+(v===b[0]?'on':'')+'">'+b[1]+'</button>';}).join('')+'</div>';
  function rr(rk,p,sub,val){return '<div class="rr" data-car="'+esc(p)+'"><div class="rk">'+rk+'</div>'+chip(p)+'<div><div class="n1">'+hName(p)+'</div><div class="n2">'+sub+'</div></div><div class="rt"><div class="rating">'+val+'</div></div></div>';}
  if(v==='career'){var a=Object.keys(HIST.drivers).sort(function(x,y){var p=HIST.drivers[x].career,q=HIST.drivers[y].career;return ((q.rtg==null?-1:q.rtg)-(p.rtg==null?-1:p.rtg))||(q.st-p.st);});
    h+='<div class="sec">Career Driver Rating</div>';a.forEach(function(p,i){var c=HIST.drivers[p].career;h+=rr(i+1,p,c.w+' wins &middot; '+c.t5+' top 5 &middot; avg '+c.avg.toFixed(1)+' &middot; '+c.st+' starts',hF(c.rtg));});}
  else if(v==='s1'){h+='<div class="sec">Season 1 final standings</div>';HIST.s1Stand.forEach(function(x){h+=rr(x.rank,x.pid,(x.drove!==x.pid?'drove #'+x.drove+' &middot; ':'')+x.wins+' wins'+(x.type==='chase'?' &middot; Chase':''),x.pts);});
    h+='<div class="sec">Season 1 race winners</div><table><tr><th>Race</th><th>Track</th><th>Winner</th></tr>'+HIST.s1Races.map(function(r){return '<tr data-car="'+esc(r.win)+'"><td>'+r.n+'</td><td>'+esc(r.track)+'</td><td>'+esc(r.name)+'</td></tr>';}).join('')+'</table>';}
  else ['2','1'].forEach(function(s){var by={},ord=[];Object.keys(HIST.drivers).forEach(function(p){HIST.drivers[p].awards.forEach(function(a){if(a.s!==s)return;if(!by[a.t]){by[a.t]=[];ord.push(a.t);}by[a.t].push(p);});});
    var top=['Series Champion','Regular-Season Champion','Rookie of the Year','MVP','Best Overall','Best AI','Underdog',"People's Award"];ord.sort(function(x,y){var i=top.indexOf(x),j=top.indexOf(y);return ((i<0?99:i)-(j<0?99:j))||(x<y?-1:1);});
    h+='<div class="sec">Season '+s+' awards</div><table>'+ord.map(function(t){return '<tr><td>'+esc(t)+'</td><td>'+by[t].map(function(p){return '<span data-car="'+esc(p)+'">'+hName(p)+'</span>';}).join(', ')+'</td></tr>';}).join('')+'</table>';});
  return h;}
'''.replace('__HIST__',json.dumps(HIST,separators=(',',':')).replace('</','<\\/'))
sub('function render(){',js+'function render(){')
sub("m.innerHTML=st.tab==='tower'?tower(L):","m.innerHTML=st.tab==='hist'?histTab():st.tab==='tower'?tower(L):")
sub("Array.prototype.forEach.call(document.querySelectorAll('[data-car]'),","Array.prototype.forEach.call(document.querySelectorAll('[data-hv]'),function(el){el.addEventListener('click',function(){st.hv=el.getAttribute('data-hv');render();});});\n  Array.prototype.forEach.call(document.querySelectorAll('[data-car]'),")
m=re.search(r'<button data-t="chase">[^<]*</button>',h);assert m
h=h[:m.end()]+'<button data-t="hist">History</button>'+h[m.end():]
h=h.replace('>Pace Ratings<','>Driver Ratings<')

# new driver rating: finishes and laps-led awards only
m=re.search(r'function ratingOf\(D, o\) \{.*?return 100 \* t / w;\s*\}',h,re.S);assert m
h=h[:m.start()]+'''function ratingOf(D, o) {
    var f = [], mll = 0; o.fin.forEach(function (p, i) { if (p > 0) { f.push(p); if (D.races[i].mll === o.car) mll++; } });
    var n = f.length; if (n < 5) return null;
    var c = function (v) { return Math.max(0, Math.min(1, v)); }, k = function (m) { return f.filter(function (p) { return p <= m; }).length / n; };
    var av = f.reduce(function (s, v) { return s + v; }, 0) / n;
    return 100 * (.45 * c(1 - (av - 1) / (D.fieldSize - 1)) + .20 * c(k(5) / .5) + .15 * c(k(1) / .2) + .10 * c(k(10) / .65) + .10 * c(mll / n / .15));
  }'''+h[m.end():]
RT="0 to 100 from finishes only. 45% average finish, 20% top 5 rate (half your starts is full marks), 15% win rate (1 in 5 is full marks), 10% top 10 rate, 10% most laps led awards. Stage points are left out because #15 and #27 cannot earn them. Needs 5 starts."
h,n=re.subn(r"rating:\['Driver Rating','[^']*'\]",lambda m:"rating:['Driver Rating','%s']"%RT,h);assert n==1
sub("[['rating','Driver Rating'],['pace','Speed'],['power','Power']]","[['rating','Driver Rating'],['power','Power']]")
sub("(x.avgPaceRank==null?'No lap data':'Speed '+(paceOf(x)==null?'N/A':paceOf(x).toFixed(0))+' &middot; lap rank '+x.avgPaceRank.toFixed(1))","x.wins+' wins &middot; '+x.t5+' top 5 &middot; avg '+x.avg.toFixed(1)")
D2=json.loads(re.search(r'id="pace-data" type="application/json">(.*?)</script>',h,re.S).group(1).replace('<\\/','</'))
W={'rating':.5,'pps':0,'t5':.15,'cons':.15,'form':.2}
sub('"weights":'+json.dumps(D2['power']['weights'],separators=(',',':')),'"weights":'+json.dumps(W,separators=(',',':')))
sub("pc('pps')+' points per start, '+","")
sub("' &middot; Pts/start '+Math.round(c.pps)+","")

# driver card: drop stats this league cannot record, add career and awards
a=h.index("h+='<div class=\"sec\">Speed</div>");b=h.index("h+='<div class=\"sec\">Consistency</div>");h=h[:a]+h[b:]
a=h.index("h+='<div class=\"sec\">Finish time</div>");b=h.index("// trend",a);h=h[:a]+h[b:]
sub("att('Speed','pace')+att('Stage','stg')","att('Top 5','t5r')+att('Consistency','cons')")
sub("hero(x.avgQ==null?'N/A':x.avgQ.toFixed(1),'Avg start','avgQ')","hero(x.wins,'Wins','wins')")
sub("+chipS(x.poles,'Poles','poles')+chipS(x.sw,'Stage wins','sw')+chipS(x.fl,'Fast laps','fl')","+chipS(x.sw,'Stage wins','sw')+chipS(D.races.slice(0,N).filter(function(r){return r.mll===car;}).length,'Most led','ledm')")
sub("<span data-k=\"free\"><b>'+x.free+'</b> freebies</span>","")
sub("h+=rng;","h+=rng;\n  h+=careerHTML(car);")
css2=('.ovr{display:flex!important}[data-t=pace]{display:block!important}'
 '#sheet th:nth-child(3):nth-last-child(7),#sheet th:nth-child(6),#sheet th:nth-child(7):not(:last-child),#sheet th:nth-child(8){}'
 '.haw{display:flex;flex-wrap:wrap;gap:6px;margin:0 2px}.haw .tag.gold{color:#ffc933;border-color:#ffc933}table.hist td,table.hist th{padding:6px 4px}')
sub('</head>','<style>'+css2+'</style></head>')
# race log: no start, lap, laps or time data
sub('<th class="r">Start</th><th class="r">Stg</th><th class="r">Fin</th><th class="r">Lap</th><th class="r">Laps</th><th class="r">Time</th>','<th class="r">Stg</th><th class="r">Fin</th>')
a=h.index("'</td><td class=\"r\">'+((D.races[k].dnq||[])");b=h.index("'</td><td class=\"r\">'+(x.stp[k][0]",a);h=h[:a]+h[b:]
a=h.index("'</td><td class=\"r\">'+lapCell(k)");b=h.index("'</td><td class=\"r\">'+x.r[k]",a);h=h[:a]+h[b:]
sub("Yellow P1 with the flag is a win, green is a top 5, a yellow lap with the bolt is the fastest lap of the race. Time with * is estimated. Laps is laps run, race laps minus laps down. The AS row is the All-Star Race in an ARCA car, not part of points or the league stats.","Yellow P1 with the flag is a win, green is a top 5.")

# wording and leftovers for stats this league does not record
call="0 to 100 from finishes only: 45% average finish, 20% top 5 rate, 15% win rate, 10% top 10 rate, 10% most laps led awards. Stage points are left out because #15 and #27 cannot earn them. A season rating needs 12 starts, a career rating needs 18."
h,n=re.subn(r"var h='<div class=\"call\"><b>Driver Rating</b> runs 0 to 100.*?</div>';",lambda m:"var h='<div class=\"call\"><b>Driver Rating</b> is "+call+" The green or red number is the change since the previous race.</div>';",h,count=1,flags=re.S);assert n==1
h,n=re.subn(r'"rating": "<b>Driver rating</b>[^"]*"',lambda m:'"rating": "<b>Driver rating</b> is '+call+'"',h);assert n>=1
sub("rec('Wins / Poles / Fastest laps',x.wins+' / '+x.poles+' / '+x.fl,null)","rec('Wins',x.wins,null)")
sub("var LED_ON=!/[?&]led=0/.test(location.search);","var LED_ON=D.races.some(function(r){return !!r.ledN;})&&!/[?&]led=0/.test(location.search);")
sub("if (n < 5) return null;","if (n < 12) return null;")
sub('</body>',r'''<script>(function(){var s=document.getElementById('sheet'),re=/^\s*(Start\b|Avg start|Qualifying|Best race lap|Speed rank|Vs speed|Laps? |Time|Spots gained|Off fastest|Fastest lap)/i;
function clean(){Array.prototype.forEach.call(s.querySelectorAll('.st>div,.mini>span,.r4>div'),function(e){var l=e.querySelector('span')&&!e.matches('span')?e.querySelector('span'):e;if(re.test(l.textContent))e.style.display='none';});}
if(s){new MutationObserver(clean).observe(s,{childList:true,subtree:true});}})();</script></body>''') if h.count('</body>')==1 else None
assert 'MutationObserver(clean)' in h
sub("""raced+' of '+list.length+' raced · '""", """raced+' races · '""")

# three B. Rosses: add the number wherever a list has no number chip
sub("function hName(p){return esc(HIST.names[p]||p);}","function hName(p){return esc(HIST.names[p]||p)+(p==='27'||p==='15'||p==='13'?' #'+p:'');}")
sub("esc(r.name)+'</td></tr>';}).join('')","hName(r.win)+'</td></tr>';}).join('')")
h=h.replace('Powered by Claude and Grokbot. Laps led carefully calculated by Grokbot. Mistakes are possible, but it is very accurate.','Powered by Claude.')
exec(open('scripts/patch_s3.py').read())
