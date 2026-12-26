# Trophy Room (four crown jewels plus the championship) and the same hardware on each winner's driver card
import base64,json
def _rep(a,b):
    global h
    assert a in h,a
    h=h.replace(a,b,1)
_t={k:'data:image/webp;base64,'+base64.b64encode(open('trophies/%s.webp'%k,'rb').read()).decode() for k in ('daytona500','coke600','brickyard400','southern500')}
_js='var TIMG='+json.dumps(_t)+''';
// Crown jewel = the first race of the season at that track, except the Southern 500, which is the second Darlington race
var JEWELS=[{k:'daytona500',n:'Daytona 500',t:'Daytona'},{k:'coke600',n:'Coca-Cola 600',t:'Charlotte'},{k:'brickyard400',n:'Brickyard 400',t:'Indianapolis'},{k:'southern500',n:'Southern 500',t:'Darlington',nth:2}];
function jewelRace(j,s){var t=s==='3'?XD.sched:XD.hx[s].t,i=j.nth===2?t.indexOf(j.t,t.indexOf(j.t)+1):t.indexOf(j.t);if(i<0)return null;var w=null,f=XD.hx[s].f;if(i<XD.hx[s].t.length)Object.keys(f).forEach(function(p){if(f[p][i]===1)w=p;});return {s:s,n:i+1,w:w};}
function champOf(s){if(s==='3')return null;var f=XD.fin[s];return Object.keys(f).filter(function(p){return f[p][0]===1;})[0]||null;}
function jewelsOf(car,k){var out=[];(k==='c'?['3','2','1']:[k]).forEach(function(s){if(champOf(s)===car)out.push({s:s,champ:1});JEWELS.forEach(function(j){var r=jewelRace(j,s);if(r&&r.w===car)out.push({s:s,j:j});});});return out;}
function trWho(s,p){return '<div class="trw" data-car="'+esc(p)+'"><small>S'+s+'</small>'+withSeason(s,function(){return chip(p,'sm');})+'<b>'+hName(p).replace(/ #\\d+$/,'')+'</b></div>';}
var CUP='<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M18 8h28v10c0 10-6 18-14 18S18 28 18 18zM18 12H9c0 9 4 14 11 15M46 12h9c0 9-4 14-11 15M32 36v10M22 56h20M25 46h14v10H25z" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></svg>';
function trophyPage(){
  var h='<div class="sec">TBCS Championship</div><div class="trc champ"><div class="tri">'+CUP+'<small>Trophy on the way</small></div><div class="trl">'+['3','2','1'].map(function(s){var p=champOf(s);return p?trWho(s,p):'<div class="trw open"><small>S'+s+'</small><em>Still being decided</em></div>';}).join('')+'</div></div>';
  h+='<div class="sec">Crown jewels</div>';
  JEWELS.forEach(function(j){h+='<div class="trc"><div class="tri" data-golink="t" data-to="'+j.t+'"><img src="'+TIMG[j.k]+'" alt="'+j.n+' trophy"></div><div class="trl"><h4 data-golink="t" data-to="'+j.t+'">'+j.n+'</h4>'+['3','2','1'].map(function(s){var r=jewelRace(j,s);if(!r)return '';return r.w?trWho(s,r.w):'<div class="trw open"><small>S'+s+'</small><em>Race '+r.n+', not run yet</em></div>';}).join('')+'</div></div>';});
  var by={};['1','2','3'].forEach(function(s){JEWELS.forEach(function(j){var r=jewelRace(j,s);if(r&&r.w)by[r.w]=(by[r.w]||0)+1;});});
  h+='<div class="sec">Crown jewel count</div><table>'+Object.keys(by).sort(function(a,b){return by[b]-by[a];}).map(function(p){return '<tr data-car="'+esc(p)+'"><td>'+hName(p)+'</td><td class="r">'+by[p]+'</td></tr>';}).join('')+'</table>';
  return h;}
function trophyShelf(car,k){var l=jewelsOf(car,k),d=document.createElement('div');if(!l.length)return d;d.className='trsh';
  d.innerHTML=l.map(function(x){return '<button type="button" data-gotab="tro">'+(x.champ?CUP:'<img src="'+TIMG[x.j.k]+'" alt="">')+'<b>'+(x.champ?'Champion':x.j.n)+'</b><small>Season '+x.s+'</small></button>';}).join('');return d;}
'''
_rep('function trackPage(){',_js+'function trackPage(){')
_rep('data-t="trk">Track History','data-t="tro">Trophy Room</button><button data-t="trk">Track History')
_rep("st.tab==='trk'?trackPage()","st.tab==='tro'?trophyPage():st.tab==='trk'?trackPage()")
_rep("seasonBar()+rvLink()+","seasonBar()+rvLink()+'<button type=\"button\" class=\"more rvgo\" data-gotab=\"tro\">Trophy Room &rsaquo;</button>'+")
_rep("sh.appendChild(bar);sh.appendChild(bars);","sh.appendChild(bar);sh.appendChild(trophyShelf(car,k));sh.appendChild(bars);")
_rep('</head>','<style>.trc{display:flex;gap:10px;align-items:center;margin:0 0 12px;padding:10px;border:1px solid rgba(255,201,51,.35);border-radius:14px;background:#101418}.tri{flex:0 0 42%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;align-self:stretch;border-radius:10px;background:radial-gradient(ellipse at 50% 45%,#4a545f 0,#232a31 55%,#101418 80%);min-height:170px;cursor:pointer}.tri img{width:100%;max-width:220px}.tri svg{width:72px;color:#ffc933}.tri small{color:var(--mut);font-size:11px}.champ .tri{cursor:default}.trl{flex:1;min-width:0}.trl h4{margin:0 0 8px;font:italic 800 17px var(--hd);text-transform:uppercase;color:#ffc933;cursor:pointer}.trw{display:flex;align-items:center;gap:7px;margin:6px 0;cursor:pointer}.trw>small{flex:0 0 18px;font:700 10px var(--hd);color:var(--mut)}.trw b{font:italic 800 14px var(--hd);text-transform:uppercase;white-space:nowrap}.trw.open{cursor:default}.trw em{font-size:11px;color:var(--mut);font-style:normal}.trsh{display:flex;flex-wrap:wrap;gap:8px;margin:8px 14px 0}.trsh button{flex:0 0 calc(33.333% - 6px);min-width:0;display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 4px 8px;border:1px solid rgba(255,201,51,.4);border-radius:12px;background:radial-gradient(ellipse at 50% 30%,#3d464f 0,#1a2026 60%,#101418 90%);color:#fff;cursor:pointer}.trsh img,.trsh svg{width:74px;height:74px;color:#ffc933}.trsh b{font:italic 800 11px var(--hd);text-transform:uppercase;color:#ffc933}.trsh small{font-size:10px;color:var(--mut)}</style></head>')
