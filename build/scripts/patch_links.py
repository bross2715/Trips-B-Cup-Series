# Every driver name, track name and stat on screen opens what it describes
import json,re
_full={d['name']:d['car'] for d in json.load(open('tbcs_payload_backup.json'))['seasons']['2']['drivers']}
_m=re.search(r'id="pace-data3" type="application/json">(.*?)</script>',h,re.S)
_new={d['name']:d['car'] for d in json.loads(_m.group(1).replace('<\\/','</'))['drivers']}
jsL=r'''var LKF='''+json.dumps(_full)+''',LKN='''+json.dumps(_new)+r''';
var LKIDX=null;
function lkIndex(){var names={},last={},m=window.SN==='3'?M3.map:{};
  function add(n,k){if(!n||!byCar[k])return;n=String(n).replace(/ #\d+$/,'');if(/^B\. Ross$/.test(n))return;names[n]=k;}
  Object.keys(byCar).forEach(function(k){add(byCar[k].name,k);add(HIST.names[k],k);});
  Object.keys(LKF).forEach(function(n){var k=m[LKF[n]]||LKF[n];add(n,k);var p=n.split(' ');if(p.length>1)add(p[0].charAt(0)+'. '+p.slice(1).join(' '),k);});
  if(window.SN==='3')Object.keys(LKN).forEach(function(n){add(n,LKN[n]);});
  Object.keys(names).forEach(function(n){var l=n.split(' ').slice(-1)[0];if(l.length<3||/^(Jr\.|Sr\.)$/.test(l))return;(last[l]=last[l]||{})[names[n]]=1;});
  var one={};Object.keys(last).forEach(function(l){var k=Object.keys(last[l]);if(k.length===1)one[l]=k[0];});
  var trk={};XD.sched.forEach(function(t){trk[t]=1;});['1','2','3'].forEach(function(s){XD.hx[s].t.forEach(function(t){trk[t]=1;});});
  var q=function(a){return a.sort(function(x,y){return y.length-x.length;}).map(function(x){return x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}).join('|');};
  var base='B\\. Ross #(?:13|15|27)|#(?:13|15|27)(?![0-9])|'+q(Object.keys(names).concat(Object.keys(trk)));
  return {names:names,one:one,trk:trk,re:new RegExp('(^|[^A-Za-z0-9])('+base+')(?![A-Za-z0-9])','g'),
    art:new RegExp('(^|[^A-Za-z0-9])('+base+'|'+q(Object.keys(one))+')(?![A-Za-z0-9])','g')};}
function lkKey(s){var x=s.match(/#(13|15|27)$/);if(x){var m=window.SN==='3'?M3.map:{},k=m[x[1]]||x[1];return byCar[k]?k:null;}return LKIDX.names[s]||LKIDX.one[s]||null;}
function linkify(root){if(!LKIDX)LKIDX=lkIndex();
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),list=[],n;
  while((n=w.nextNode())){var p=n.parentElement;if(!p||!n.nodeValue.trim()||p.closest('[data-golink],script,style,svg,button,summary,select,option,a,textarea,input,nav,header,#tabs,.dh,[data-wade]:not(.art-body)'))continue;list.push(n);}
  list.forEach(function(n){var p=n.parentElement,art=!!p.closest('.art-body,.wade,.call'),re=art?LKIDX.art:LKIDX.re,s=n.nodeValue,m,last=0,f=null;re.lastIndex=0;
    while((m=re.exec(s))){var hit=m[2],at=m.index+m[1].length,isT=LKIDX.trk[hit],k=isT?null:lkKey(hit);
      if(!isT&&(!k||p.closest('[data-car],[data-car2]')))continue;
      if(isT&&p.closest('[data-trkpick]'))continue;
      f=f||document.createDocumentFragment();f.appendChild(document.createTextNode(s.slice(last,at)));
      var a=document.createElement('span');a.className='lk';a.setAttribute('data-golink',isT?'t':'d');a.setAttribute('data-to',isT?hit:k);a.textContent=hit;f.appendChild(a);last=at+hit.length;}
    if(f){f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);}});}
function lkLeave(el){var o=el.closest('#ov');if(o){closeSheet();return;}var top=el;while(top.parentElement&&top.parentElement!==document.body)top=top.parentElement;
  if(top.id!=='main'&&!top.querySelector('#main')&&getComputedStyle(top).position==='fixed')top.remove();if(document.getElementById('ov').classList.contains('on'))closeSheet();}
function lkTab(t){st.tab=t;st.view='all';st.vopen=false;render();window.scrollTo(0,0);}
function xRaces(car,sn,kind){var out=[];(sn==='c'?['1','2','3']:[sn]).forEach(function(s){(XD.hx[s].f[car]||[]).forEach(function(v,i){if(!v)return;var t=XD.hx[s].t[i];
    var ok=kind==='st'||(kind==='w'&&v===1)||(kind==='t5'&&v<=5)||(kind==='t10'&&v<=10)||(kind.charAt(0)==='y'&&ttyOf(t)===kind.slice(1));if(ok)out.push({s:s,r:i+1,t:t,v:v});});});return out;}
document.addEventListener('click',function(e){if(!e.target.closest)return;
  var a=e.target.closest('[data-golink]');
  if(a){e.preventDefault();e.stopPropagation();var to=a.getAttribute('data-to');lkLeave(a);
    if(a.getAttribute('data-golink')==='t'){if(st.sn==='1'){st.sn=window.SN;}st.trk=to;lkTab('trk');var w=[].filter.call(document.querySelectorAll('#main .sec'),function(e){return /winners$/i.test(e.textContent.trim())&&!/daytona 500/i.test(e.textContent);})[0];if(w)window.scrollTo(0,w.getBoundingClientRect().top+window.scrollY-70);}else detail(to);return;}
  var g=e.target.closest('[data-gotab]');if(g){e.preventDefault();e.stopPropagation();lkLeave(g);lkTab(g.getAttribute('data-gotab'));return;}
  var x=e.target.closest('[data-xl]');if(x){e.preventDefault();e.stopPropagation();var p=x.getAttribute('data-xl').split('|'),host=x.closest('.xg,.xb,table'),old=host.parentNode.querySelector('.xlist'),same=old&&old.getAttribute('data-for')===x.getAttribute('data-xl');
    if(old)old.remove();if(same)return;var l=xRaces(p[0],p[1],p[2]),d=document.createElement('div');d.className='xlist';d.setAttribute('data-for',x.getAttribute('data-xl'));
    d.innerHTML=l.length?'<table><tr><th>Season</th><th>Race</th><th>Track</th><th class="r">Finish</th></tr>'+l.map(function(q){return '<tr><td>'+q.s+'</td><td>'+q.r+'</td><td>'+esc(q.t)+'</td><td class="r">P'+q.v+'</td></tr>';}).join('')+'</table>':'<div class="call">None yet.</div>';
    host.parentNode.insertBefore(d,host.nextSibling);}
},true);
(function(){var t=null,mo=new MutationObserver(function(){if(t)return;t=setTimeout(function(){t=null;mo.disconnect();try{linkify(document.body);}finally{mo.observe(document.body,{childList:true,subtree:true});}},30);});
  mo.observe(document.body,{childList:true,subtree:true});setTimeout(function(){linkify(document.body);},300);})();
'''
h=h.replace('function render(){',jsL+'function render(){',1)
h=h.replace('</head>','<style>.lk{cursor:pointer;text-decoration:underline;text-decoration-color:rgba(25,184,178,.75);text-underline-offset:3px}[data-xl],[data-gotab]{cursor:pointer}.xt[data-xl]:after,.xt[data-gotab]:after{content:"\\203A";float:right;color:#19b8b2;font:800 18px var(--hd)}.xlist{margin:8px 0}.xlist table{width:100%;font-size:13px}.xlist td{padding:4px 2px}</style></head>',1)
# stat tiles open the races behind the number
def rep(a,b):
    global h
    assert a in h,a
    h=h.replace(a,b,1)
rep("function xTile(l,v){return '<div class=\"xt\">","function xTile(l,v,at){return '<div class=\"xt\" '+(at||'')+'>")
rep("function xGrid(s,extra){","function xGrid(s,extra,car,sn){var L=function(k){return car?'data-xl=\"'+esc(car)+'|'+sn+'|'+k+'\"':'';};")
rep("xTile('Starts',s.st)+xTile('Wins',s.w)+xTile('Top 5',s.t5)+xTile('Top 10',s.t10)","xTile('Starts',s.st,L('st'))+xTile('Wins',s.w,L('w'))+xTile('Top 5',s.t5,L('t5'))+xTile('Top 10',s.t10,L('t10'))")
rep("fin?xTile(s==='3'?'Points place':'Final place',fin[0])+xTile(s==='1'?'Chase points':'Points',fin[1])","fin?xTile(s==='3'?'Points place':'Final place',fin[0],s===window.SN?'data-gotab=\"tower\"':'')+xTile(s==='1'?'Chase points':'Points',fin[1])")
rep("OVR['s'+s][car]:'--'):'');","OVR['s'+s][car]:'--'):'',car,s);")
rep("'<div class=\"sec\">Career</div>'+xGrid(c).replace","'<div class=\"sec\">Career</div>'+xGrid(c,'',car,'c').replace")
rep("xTile('Place',fin[0])+xTile('Points',fin[1])","xTile('Place',fin[0],'data-gotab=\"tower\"')+xTile('Points',fin[1],'data-gotab=\"tower\"')")
rep("OVR.hist[car]:'NR')+","OVR.hist[car]:'NR','data-gotab=\"pace\"')+")
rep("g?g.ovr:'--')+","g?g.ovr:'--','data-gotab=\"pace\"')+")
rep("OVR.all[car]:'NR')+'</div>';","OVR.all[car]:'NR','data-gotab=\"pace\"')+'</div>';")
rep("return '<tr><td>'+k+'</td><td class=\"r\">'+(g?g[GCOL[k]]:'--')","return '<tr data-xl=\"'+esc(car)+'|c|y'+k+'\"><td>'+k+' &rsaquo;</td><td class=\"r\">'+(g?g[GCOL[k]]:'--')")
