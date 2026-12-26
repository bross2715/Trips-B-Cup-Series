# Video-game OVR: the live dashboard's own numbers (computed from S1+S2 results), power rankings + card badge
import json,re
RT=json.load(open('ratings.json'))
def sn(n):
    if n=='John Hunter Nemechek': return 'J.H. Nemechek'
    a,b=n.split(' ',1); return a[0]+'. '+b
allo=RT['r']['all']['overall']; s1o=RT['r']['1']['overall']; s2o=RT['r']['2']['overall']; ref=RT['h'][-1]
# Season 3 power rating: starts at the league rating (S1+S2), then drifts toward the average of
# Season 3 form and the NASCAR 26 overall, weight n/(n+12) by Season 3 starts. History is never changed.
exec(open('scripts/n26.py').read())
def _last(n): return n.replace(' Jr.','').split()[-1].replace('\u00e1','a')
GM={}
for e in E:
    hit=[v for k,v in R.items() if _last(k)==_last(e['n']) and k[0]==e['n'][0]]
    if e['n']!='B. Ross' and len(hit)==1: GM[pid[e['id']]]=hit[0]
print('game ratings matched',len(GM))
hist=dict(allo)
def _blend(k):
    pts={}
    for r in done[:k]:
        for c,v,sp,m in r['res']: pts.setdefault(pid[c],[]).append(v)
    out=dict(hist)
    if not pts: return out
    av={p:sum(v)/len(v) for p,v in pts.items()}; xs=list(av.values()); n=len(xs)
    for p,a in av.items():
        form=30+69*(sum(x<a for x in xs)+(sum(x==a for x in xs)-1)/2)/(n-1)
        g=GM.get(p,{}).get('ovr')
        target=form if g is None else (form+g)/2
        base=hist.get(p)
        if base is None:
            if g is None: continue
            base=g
        w=len(pts[p])/(len(pts[p])+12)
        out[p]=round(base+(target-base)*w)
    return out
ref={'all':_blend(len(done)-1),'label':done[-1]['track']}
allo=_blend(len(done))
O=json.dumps({'hist':hist,'game':{p:v for p,v in GM.items()},'all':allo,'s1':s1o,'s2':s2o,'ref':ref['all'],'label':ref['label']},separators=(',',':'))
css='<style>.dh.dc .who h2{font-size:21px!important;line-height:1.05!important;white-space:normal!important;overflow:visible!important;max-width:150px}.ovr-b{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:46px;height:40px;border-radius:10px;font:italic 800 22px/1 "Barlow Condensed",sans-serif;box-shadow:0 1px 3px rgba(0,0,0,.35)}.ovr-b small{font:700 8px/1 "Barlow",sans-serif;font-style:normal;letter-spacing:.08em;margin-top:2px}.rt .mv{font:700 11px "Barlow",sans-serif;text-align:center;margin-top:3px}</style>'
h=h.replace('</head>',css+'<script>window.OVR='+O+';</script></head>',1)
sub('var n = f.length; if (n < 12) return null;','if(window.OVR) return OVR.all[o.car]==null?null:OVR.all[o.car];\n    var n = f.length; if (n < 12) return null;')
jsO='''function tier(o){return o==null?['#2A2F35','#8A9099']:o>=95?['#7FE3E0','#062B2A']:o>=85?['#FFC933','#111']:o>=75?['#C7CDD6','#111']:o>=65?['#C8813C','#fff']:['#2A2F35','#c3c9d1'];}
function ovrBadge(o){var t=tier(o);return '<div class="ovr-b" style="background:'+t[0]+';color:'+t[1]+'">'+(o==null?'NR':o)+'<small>OVR</small></div>';}
function ovrRank(){var ids=Object.keys(OVR.all).filter(function(p){return byCar[p]&&byCar[p].tag;}).sort(function(a,b){return OVR.all[b]-OVR.all[a];});
  var mv=function(p){return OVR.ref[p]==null?0:OVR.all[p]-OVR.ref[p];};
  var up=ids.slice().sort(function(a,b){return mv(b)-mv(a);})[0],dn=ids.slice().sort(function(a,b){return mv(a)-mv(b);})[0];
  var h='<div class="call"><b>Power Rankings</b><br>'+hName(ids[0])+' tops the league at '+OVR.all[ids[0]]+' OVR. Biggest riser: '+hName(up)+' (+'+mv(up)+'). Sliding: '+hName(dn)+' ('+mv(dn)+'). Arrows show the change from the last race ('+OVR.label+'). Ratings start from your league history. Season 3 results and NASCAR 26 overalls move them more after every race.</div>';
  ids.forEach(function(p,i){var d=mv(p);h+='<div class="rr" data-car="'+esc(p)+'"><div class="rk">'+(i+1)+'</div>'+chip(p)+'<div><div class="n1">'+hName(p)+'</div></div><div class="rt">'+ovrBadge(OVR.all[p])+'<div class="mv" style="color:'+(d>0?'#2fd373':d<0?'#ff4d4d':'#7d848d')+'">'+(d>0?'&#9650;'+d:d<0?'&#9660;'+(-d):'&ndash;')+'</div></div></div>';});
  return h;}
'''
sub('function histTab(){',jsO+'function histTab(){')
sub("st.tab==='pace'?paceTab()","st.tab==='pace'?ovrRank()")
# driver card: OVR badge replaces the points-rank tab
a=h.index('<div class="rtab" style="background:\'+(RAINBOW'); b=h.index("<div class=\"who\">'+chip(car,'lg')",a)
h=h[:a]+'<div class="rtab" style="background:\'+tier(OVR.all[car])[0]+\';color:\'+tier(OVR.all[car])[1]+\'"><b>\'+(OVR.all[car]==null?\'NR\':OVR.all[car])+\'</b><span>OVR</span></div>'+h[b:]
# career table and all-time list use the same numbers
sub('hF(s.rtg)','(s.rtg!=null?s.rtg:"--")'); sub('hF(c.rtg)','c.rtg')
sub('function careerHTML(p){','for(var _p in HIST.drivers){var _d=HIST.drivers[_p];if(_d.s1)_d.s1.rtg=OVR.s1[_p];if(_d.s2)_d.s2.rtg=OVR.s2[_p];if(_d.career)_d.career.rtg=OVR.hist[_p];}\nfunction careerHTML(p){')
sub(">Driver Ratings<",">Power Rankings<")
new='is a 30 to 99 overall built from your Season 1 and Season 2 results, the same numbers as before.'
h=re.sub(r'"rating": "<b>Driver rating</b> is [^"]*"','"rating": "<b>Driver rating</b> '+new+'"',h)
