# Each season shows the number card the driver actually ran that year (Haley, Busch and old numbers included)
import os,io,base64,json
from PIL import Image
def _rep(a,b,n=1):
    global h
    assert h.count(a)>=1,a
    h=h.replace(a,b,n)
_cards={}
_nums={str(v[s]['car']) for v in HIST['drivers'].values() for s in ('s1','s2') if v.get(s)}
for c in sorted(_nums):
    for folder in ('cards/mine','cards/roof','cards/img'):
        f=folder+'/'+c+'.jpg'
        if os.path.exists(f):
            im=Image.open(f);bb=io.BytesIO();im.convert('RGB').resize((200,200),Image.LANCZOS).save(bb,'JPEG',quality=92,subsampling=0,icc_profile=im.info.get('icc_profile'))
            _cards[c]='data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode();break
print('history cards',len(_cards),'missing',sorted(_nums-set(_cards)))
assert not _nums-set(_cards)
_js='var HCARD='+json.dumps(_cards)+''';var ASN=null;
function histCard(car,s){var hd=HIST.drivers[car]&&HIST.drivers[car]['s'+s];return hd?HCARD[String(hd.car).replace(/^[pn]/,'')]:null;}
function artFor(car){
  if(ASN&&ASN!==window.SN){if(ASN==='3'){var v=M3.art[M3.map[car]||car];if(v)return v.charAt(0)==='@'?ART[v.slice(1)]:v;}else{var u=histCard(car,ASN);if(u)return u;}}
  return ART[car]||histCard(car,'2')||histCard(car,'1');}
function withSeason(s,fn){var was=ASN;ASN=s==='c'?null:s;try{return fn();}finally{ASN=was;}}
'''
_rep('function chip(car,size){\n  if(ART[car]) return',_js+'function chip(car,size){\n  var art_=artFor(car);if(art_) return')
_rep("style=\"background-image:url('+ART[car]+')\"></di","style=\"background-image:url('+art_+')\"></di")
# driver card: header follows the season tab, with that season's team where it was recorded
_rep("function cardRestore(){","function cardRestore(){ASN=null;")
_rep("function cardTab(car,k){cardRestore();CARDK=k;","function cardTab(car,k){cardRestore();CARDK=k;ASN=k==='c'?null:k;")
_rep("d.drivers.forEach(function(x){if(!by[x.car])by[x.car]=x;});","d.drivers.forEach(function(x){if(k==='2'||k==='3'||!by[x.car])by[x.car]=x;else if(k==='1'&&FAM.indexOf(x.car)<0)by[x.car]=Object.assign({},by[x.car],{tag:'',team:''});});")
# leader boards, rivalry, Season 1 table, Daytona 500 strip
_rep("d.innerHTML='<h5>'+l+' leader board</h5>'","withSeason(XLB.k,function(){d.innerHTML='<h5>'+l+' leader board</h5>'")
_rep("""<td class="r">'+q.txt+'</td></tr>';}).join('')+'</table></div>';""","""<td class="r">'+q.txt+'</td></tr>';}).join('')+'</table></div>';});""")
_rep("function rivalPage(){","function rivalPage(){return withSeason(st.rv||window.SN,rivalBody);}\nfunction rivalBody(){")
_rep("function s1View(){","function s1View(){return withSeason('1',s1Body);}\nfunction s1Body(){")
_rep("""return '<div data-car="'+esc(x[1])+'"><small>Season '+x[0]+'</small>'+chip(x[1])""","""return '<div data-car="'+esc(x[1])+'"><small>Season '+x[0]+'</small>'+withSeason(x[0],function(){return chip(x[1]);})""")
