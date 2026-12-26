# dark gray + teal theme. Leaves number cards, team/paint colors, stickers and the red "down/DNF" markers alone.
import re
f='out/trips-b-preview.html'; s=open(f).read()
def sub(a,b):
    global s; s=re.sub(re.escape(a),b,s,flags=re.I)
for a,b in [('#b5223a','#0f8f8c'),('rgba(181,34,58,','rgba(25,184,178,'),('rgba(225,29,46,','rgba(25,184,178,'),
  ('#07080a','#14171a'),('#0e1013','#1c2024'),('#14171b','#24292e'),('#22262c','#333a41'),
  ('rgba(14,16,19,','rgba(28,32,36,'),('rgba(22,25,30,','rgba(36,41,46,'),('#1a0d10','#0d1f20'),('#1a0d12','#0d1f20'),('#210d14','#0d2426'),
  ('border-left:3px solid #e0222b','border-left:3px solid #19b8b2'),('height:100%;background:#e0222b','height:100%;background:#19b8b2'),
  ('height:100%;background:#e0222b','height:100%;background:#19b8b2'),('var(--pc,#d6232b)','var(--pc,#19b8b2)'),
  ('background:linear-gradient(90deg,#d6232b,','background:linear-gradient(90deg,#0f8f8c,'),
  ('background:#d6232b;color:#fff','background:#0f8f8c;color:#fff'),('border:2px solid #d6232b','border:2px solid #0f8f8c'),
  ('border-color:#5a1c28','border-color:#14514f'),('.tb.chb .go{color:#ff4a56}','.tb.chb .go{color:#2dd4cc}'),('.apppill b{color:#ff5a66','.apppill b{color:#2dd4cc'),
  ('background:#ff5a66;color:#12080a','background:#2dd4cc;color:#06201f'),('color:#ff5a66}','color:#2dd4cc}'),
  ('stroke="#e0222b"','stroke="#19b8b2"'),('stroke="#ff2a35"','stroke="#2dd4cc"'),("line[stroke=\"#ff2a35\"]","line[stroke=\"#2dd4cc\"]"),
  ("(i>=17?'#e0222b'","(i>=17?'#19b8b2'"),("(i>=17?'#ff5a66'","(i>=17?'#2dd4cc'"),
  ('fill="#e0222b"/><text','fill="#19b8b2"/><text'),("%;background:#e0222b\"></i>","%;background:#19b8b2\"></i>")]:
    sub(a,b)
open(f,'w').write(s)
