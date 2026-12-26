import json,re,base64,io
from PIL import Image,ImageDraw,ImageFont
o=json.load(open('tbcs_payload_backup.json'));S=o['seasons']['2'];meta=o['meta']
H={'15','27'};s=lambda c:str(c)
cur=open('old_dashboard.html').read()
tt=json.loads('{'+re.search(r'const TRACK_TYPE = \{(.*?)\};',cur,re.S).group(1)+'}')
tracks=S['tracks'];races=[];totals=[];cum={};reg={}
seeds={x['car']:x['seed'] for x in S['chaseLock']['field']};LOCK=S['chaseLock']['race']
for i in range(36):
    order=[s(c) for c in S['fullOrders'][s(i+1)]];pts={};sp={}
    for p,c in enumerate(order): pts[c]=(40 if c in H else 55) if p==0 else 40-p
    stg=[[s(c) for c in S['stages'][i][k]] for k in ('s1','s2','s3') if k in (S['stages'][i] or {})]
    for a in stg:
        for j,c in enumerate(a[:3]):
            if c not in H: sp[c]=sp.get(c,0)+[10,9,8][j];pts[c]=pts.get(c,0)+[10,9,8][j]
    m=s(S['mll'][i]) if S['mll'][i] else None
    if m: pts[m]=pts.get(m,0)+5
    races.append({'n':i+1,'track':tracks[i],'field':len(order),'fin':{c:p+1 for p,c in enumerate(order)},'stages':stg,'mll':m,'pts':pts,'sp':sp})
    for c,v in pts.items(): cum[c]=cum.get(c,0)+v
    if i+1==LOCK: reg=dict(cum)
    t=dict(cum)
    if i+1>LOCK:
        for c,sd in seeds.items(): t[c]=sd+cum.get(c,0)-reg.get(c,0)
    totals.append(t)
# must match the live dashboard before anything is built
assert all(cum.get(d['car'],0)==d['pts'] for d in S['drivers'])
short={'Trips B Racing':'TBR','Hendrick Motorsports':'HMS','Joe Gibbs Racing':'JGR','Team Penske':'PEN','Trackhouse Racing':'THR','Richard Childress Racing':'RCR','RFK Racing':'RFK','Spire Motorsports':'SPIRE','23XI Racing':'23XI','Front Row Motorsports':'FRM','Kaulig Racing':'KAUL','Legacy Motor Club':'LMC','JR Motorsports':'JRM','Wood Brothers Racing':'WBR','Rick Ware Racing':'RWR','Haas Factory Team':'HAAS','Hyak Motorsports':'HYAK','Live Fast Motorsports':'LFM','NY Racing Team':'NYR','Garage 66':'G66'}
def sname(n):
    p=n.split()
    if p[:2]==['John','Hunter']: return 'J.H. '+' '.join(p[2:])
    return p[0][0]+'. '+' '.join(p[1:])
drivers=[];paint={};tm={};mf={}
for d in S['drivers']:
    full=meta['teams'].get(d['car']) or d.get('team') or ''
    code=short.get(full,'') 
    if code: tm[code]=full; mf[code]={'CHEVY':'Chevy','FORD':'Ford','TOYOTA':'Toyota'}[d['manufacturer']]
    col=d['primary'];paint[d['car']]=col
    drivers.append({'car':d['car'],'tag':full,'name':sname(d['name']),'team':code,'c1':col,'c2':d.get('secondary') or '#111','plate':'dark'})
tpl=json.loads(re.search(r'<script[^>]*id="pace-data"[^>]*>(.*?)</script>',open('pace/index.html').read(),re.S).group(1))
D={'league':'Trips B Cup Series','season':2,'fieldSize':40,'scoring':{'win':55,'second':39,'step':1,'stage':[10,9,8],'fastestLap':0,'cutline':16},
 'form':tpl['form'],'schedule':tracks,'drivers':drivers,'races':races,'totals':totals,'trackTypes':{t:tt.get(t,'Intermediate') for t in tracks},
 'scheduleDates':[],'scheduleBlocks':[{'name':'Regular Season','from':1,'to':26},{'name':'Chase','from':27,'to':36}],
 'teamNames':tm,'teamMfr':mf,'paintWinners':{},'paintImg':{},'meta':{'updated':'2026-12-23','changelog':[]},'platImg':{},'mfrImg':tpl['mfrImg'],'nextNotes':{},'power':tpl['power']}

h=open('pace/index.html').read()
def sub(old,new,count=1,label=None):
    global h
    assert old in h,(label or old[:60]);h=h.replace(old,new,count)
def block(pat,new):
    global h
    h,n=re.subn(pat,lambda m:new,h,count=1,flags=re.S);assert n==1,pat
block(r'(?<=id="pace-data" type="application/json">).*?(?=</script>)',json.dumps(D,separators=(',',':')).replace('</','<\\/'))
block(r'(?<=id="pace-chips" type="application/json">).*?(?=</script>)','{}')
block(r'var PAINT=\{.*?\};','var PAINT=%s;'%json.dumps(paint))
import os
ART={}
for d in S['drivers']:
    c=d['car']
    if c in('7','87','88','99','27','15','13') and not os.path.exists('cards/mine/%s.jpg'%c): continue
    for folder in ('cards/mine','cards/roof','cards/img'):
        f=folder+'/'+c+'.jpg'
        if os.path.exists(f):
            bb=io.BytesIO();Image.open(f).convert('RGB').resize((200,200),Image.LANCZOS).save(bb,'JPEG',quality=92,subsampling=0,icc_profile=Image.open(f).info.get('icc_profile'))
            ART[c]='data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode();break
print('cards',len(ART))
block(r'var ART=\{.*?\};','var ART=%s;'%json.dumps(ART))
block(r'var BANNER=\{.*?\};','var BANNER={};')
# recorded points, so nothing is rescored
sub("o.r.push(fp + sp + fl + bn);","o.r.push(race.pts ? (race.pts[d.car] || 0) : fp + sp + fl + bn);")
sub("const sp = pos ? stagePtsFor(S, race, d.car) : 0;","const sp = race.sp ? (race.sp[d.car] || 0) : (pos ? stagePtsFor(S, race, d.car) : 0);")
sub("o.pts = o.r.reduce(function (s, v) { return s + v; }, 0);","o.pts = (D.totals && n) ? (D.totals[n - 1][o.car] || 0) : o.r.reduce(function (s, v) { return s + v; }, 0);")
sub("function mllCars(r){","function mllCars(r){if(r&&r.mll)return [r.mll];")
sub("function titleImg(label,H){","function titleImg(label,H){return esc(label);")
def png(text,sub_=None,w=900,hh=300):
    im=Image.new('RGBA',(w,hh),(0,0,0,0));d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-BoldOblique.ttf',150)
    a=d.textlength('TRIPS ',font=f);b=d.textlength('B',font=f);x=(w-a-b)/2
    d.text((x,20),'TRIPS ',font=f,fill='#f5f3ee');d.text((x+a,20),'B',font=f,fill='#2ec25a')
    f2=ImageFont.truetype(f.path,70);t=sub_ or text
    d.text(((w-d.textlength(t,font=f2))/2,200),t,font=f2,fill='#ffc933')
    bb=io.BytesIO();im.save(bb,'PNG');return 'data:image/png;base64,'+base64.b64encode(bb.getvalue()).decode()
wm=png('CUP SERIES');chase=png('THE CHASE')
block(r"var LOGOS=\{.*?\};","var LOGOS={wm:'%s',chal:'%s',chase:'%s',allstar:'%s'};"%(wm,wm,chase,wm))
h=re.sub(r'<img alt="PACE, Premier Auto Circuit of Esports" src="[^"]*">',lambda m:'<img alt="Trips B Cup Series" src="%s">'%wm,h)
h=re.sub(r'<img alt="PACE" src="[^"]*">',lambda m:'<img alt="Trips B" src="%s">'%wm,h)
h=h.replace('Chase for the PACE','The Chase').replace('The PACE Chase','The Trips B Chase').replace('Pace Point Standings','Trips B Cup Series').replace('PACE Race Hub','Trips B Race Hub')
# drop the install-app and auto-update scripts
for key in ["var ICON='icons/","auto-update: compares"]:
    for m in re.finditer(r'<script>(.*?)</script>',h,re.S):
        if key in m.group(1)[:600]: h=h[:m.start()]+h[m.end():];break
h=re.sub(r'<link[^>]+(manifest|apple-touch-icon|icons/)[^>]*>','',h)
sub('var PP_ON=true; window.PP_ON=true;','var PP_ON=false; window.PP_ON=false;')
# finished season: the Chase page shows the title fight instead of the cutline
sub('function chase(L){','''function chase(L){
  if(st.n>26){var f=L.slice(0,D.scoring.cutline),lead=f[0].pts;
    return scrub()+'<div style="text-align:center;margin:2px 0 12px"><img class="lg" src="'+LOGOS.chase+'" style="height:96px;width:auto;margin:0 auto" alt="The Chase"></div>'+f.map(function(x){return '<div class="crow" data-car="'+esc(x.car)+'"><div class="rk">'+x.rank+'</div>'+chip(x.car)+'<div><div class="n1">'+esc(dispName(x.d))+stars(x)+'</div><div class="n2">'+x.pts+' pts'+team(x.d)+'</div></div><span></span><div class="cg'+(x.rank>1?' neg':'')+'">'+(x.rank>1?x.pts-lead:(st.n===36?'CHAMP':'LEAD'))+'</div></div>';}).join('');}''')
# parts with no past data, or tied to features that were left out
css='#replay,.getapp,.foot,#rvtest,.bgb,.recapbtn,.ovr,[data-t=pace]{display:none!important}'
h=h.replace('Laps led was carefully calculated by Grokbot. Mistakes are possible, but it is very accurate.','Season 2 only recorded who led the most laps, not lap counts.')
h=h.replace('</head>','<style>'+css+'</style></head>')
meta='<meta name="claude:search" content="Preview of the Trips B Cup Series standings hub for a family NASCAR game league. Browse Season 2 standings, the Chase, race results, teams, leaders, stage points and driver cards on a dark racing layout.">'
h=re.sub(r'<title>.*?</title>',lambda m:'<title>Trips B Race Hub Preview</title>'+meta,h,count=1,flags=re.S)
exec(open('scripts/patch_hist.py').read())
open('out/trips-b-preview.html','w').write(h);print(len(h))
exec(open('scripts/patch_theme.py').read())
exec(open('scripts/patch_live.py').read())
