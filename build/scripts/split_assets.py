# Move embedded images out of index.html into assets/, so the page itself downloads fast and images are cached
import re,base64,hashlib,os,shutil
h=open('out/index.html').read()
# Season 1 and 2 Chicago races were on the Street Course; Chicagoland (Season 3) is a different track
h,_n=re.subn(r'\bChicago\b(?! Street Course)','Chicago Street Course',h)
print('Chicago renamed',_n)
shutil.rmtree('out/assets',ignore_errors=True);os.makedirs('out/assets')
def cut(m):
    if len(m.group(0))<1500: return m.group(0)
    b=base64.b64decode(m.group(2));ext={'jpeg':'jpg','svg+xml':'svg'}.get(m.group(1),m.group(1))
    n=hashlib.sha1(b).hexdigest()[:12]+'.'+ext
    open('out/assets/'+n,'wb').write(b);return 'assets/'+n
h=re.sub(r'data:image/([a-z+]+);base64,([A-Za-z0-9+/]+=*)',cut,h)
open('out/index.html','w').write(h)
print('index.html',len(h),'assets',len(os.listdir('out/assets')),sum(os.path.getsize('out/assets/'+f) for f in os.listdir('out/assets')))
