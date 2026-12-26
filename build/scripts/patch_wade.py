# Wade Tanner: the old recaps (dumped from the previous dashboard) plus Season 3
W=json.load(open('wade.json'))
def slim(a,season):
    o=a.get('odds')
    return {'id':'s%s-%s'%(season,a.get('race') or 'recap'),'season':str(season),'race':a.get('race'),'track':a.get('track'),'headline':a['headline'],'teaser':a['teaser'],'paras':a['paras'],'hot':a.get('hot'),'gossip':a.get('gossip') or [],
      'odds':None if not o else {'track':o.get('track'),'rows':[dict({'car':r['car'],'odds':r['odds']},**({'name':r['name']} if r.get('name') else {})) for r in o['rows']]}}
names2={d['car']:d['name'] for d in D2['drivers']}
arts=[slim(a,3) for a in json.load(open('s3_wade.json'))]
arts+=[slim(a,a['season']) for a in W['s']]
arts+=[slim(a,2) for a in reversed(W['a'])]
for a in arts:
    if a['odds']:
        for r in a['odds']['rows']: r['name']=r.pop('name',None) or (('B. Ross #'+r['car']) if r['car'] in ('13','15','27') else (r['car'] if a['season']=='3' else names2.get(r['car'],r['car'])))
assert len(arts)==1+2+36
jsW='var WADE='+json.dumps(arts,separators=(',',':')).replace('</','<\\/')+''';
function wadeLatest(){return WADE.filter(function(a){return a.season===window.SN&&a.race;}).sort(function(a,b){return b.race-a.race;})[0];}
function wadeLabel(a){return 'Season '+a.season+(a.race?' &middot; Race '+a.race+' &middot; '+esc(a.track):' Recap');}
function wadeCard(){var a=wadeLatest();if(!a)return '';return '<div class="call wade" data-wade="'+a.id+'" style="cursor:pointer;text-align:left"><b>Wade Tanner &middot; Race '+a.race+' recap</b><div class="wh">'+esc(a.headline)+'</div><div>'+esc(a.teaser)+'</div><div class="wl">Read the full story &rsaquo;</div></div>';}
function wadeTab(){var a=WADE.filter(function(x){return x.id===st.wid;})[0];
  if(a){var h='<div class="vb"><button data-wade="">&lsaquo; All articles</button></div><div class="sec">'+wadeLabel(a)+'</div><div class="wade art-body"><div class="wh">'+esc(a.headline)+'</div>'+a.paras.map(function(p){return '<p>'+esc(p)+'</p>';}).join('');
    if(a.hot){var t=a.hot.replace(/^Hot take: /,'');h+='<div class="call"><b>Wade\\'s Hot Take</b><br>'+esc(t.charAt(0).toUpperCase()+t.slice(1))+'</div>';}
    if(a.gossip.length)h+='<div class="call"><b>Paddock Whispers</b><br>'+a.gossip.map(function(g){return '&bull; '+esc(g);}).join('<br>')+'<br><small>Wade makes the paddock talk up for fun. Results and stats are real.</small></div>';
    if(a.odds)h+='<div class="sec">Winner odds &middot; '+esc(a.odds.track)+'</div><table>'+a.odds.rows.map(function(r){return '<tr><td>'+esc(r.name)+'</td><td class="r">'+esc(r.odds)+'</td></tr>';}).join('')+'</table>';
    return h+'</div>';}
  return '<div class="sec">Wade Tanner &middot; '+WADE.length+' articles</div>'+WADE.map(function(x){return '<div class="call wade" data-wade="'+x.id+'" style="cursor:pointer;text-align:left"><b>'+wadeLabel(x)+'</b><div class="wh">'+esc(x.headline)+'</div></div>';}).join('');}
function wadeBind(){Array.prototype.forEach.call(document.querySelectorAll('[data-wade]'),function(el){el.addEventListener('click',function(){st.wid=el.getAttribute('data-wade')||null;st.tab='wade';render();window.scrollTo(0,0);});});}
'''
sub('function histTab(){',jsW+'function histTab(){')
sub("m.innerHTML=st.tab==='hist'?histTab():","m.innerHTML=st.tab==='wade'?wadeTab():st.tab==='hist'?histTab():")
m=re.search(r'<button data-t="hist">History</button>',h);assert m
h=h[:m.end()]+'<button data-t="wade">Wade Tanner</button>'+h[m.end():]
sub('</head>','<style>.wade .wh{font:italic 800 17px/1.2 inherit;font-size:17px;font-weight:800;font-style:italic;margin:4px 0 6px}.wade .wl{text-decoration:underline;font-weight:700;margin-top:6px}div.call.wade{margin-bottom:8px}.art-body{margin:0 4px}.art-body p{font-size:14px;line-height:1.6;margin:0 0 10px}</style></head>')
