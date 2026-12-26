# live-site prep: real title, own browser storage (same web address family as PACE), own URL on share images
f='out/trips-b-preview.html'; s=open(f).read()
s=s.replace('<title>Trips B Race Hub Preview</title>','<title>Trips B Race Hub</title>',1)
s=s.replace('content="Preview of the Trips B Cup Series','content="Trips B Cup Series',1)
s=s.replace("'bross2715.github.io/pace-point-standings'","'bross2715.github.io/Trips-B-Cup-Series'")
shim="<script>(function(){try{var P=Storage.prototype;['getItem','setItem','removeItem'].forEach(function(n){var f=P[n];P[n]=function(k){var a=[].slice.call(arguments);a[0]='tbcs:'+k;return f.apply(this,a);};});}catch(e){}})();</script>"
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+shim,1)
open(f,'w').write(s)
