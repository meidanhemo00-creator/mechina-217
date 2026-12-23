import json,html,re
F=json.load(open('/Users/meidis/Developer/mechinat-217-site/assets/fallen.json',encoding='utf-8'))
J='https://www.jgive.com/new/he/ils/donation-targets/180637'
MAP=open('img/map-dark.svg').read().replace('font-family="Arial"','font-family="B,sans-serif"')
MAP=re.sub(r'<svg ([^>]*?)width="1080" height="1350"',r'<svg \1class="mapsvg"',MAP,1)
import os
IZ=json.load(open('izkor.json',encoding='utf-8')) if os.path.exists('izkor.json') else {}
def nm(x):
    u=IZ.get(x['name']) or x.get('link')
    t=html.escape(x['name'])
    return f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{t}</a>' if u else f'<span>{t}</span>'
names=''.join(nm(x) for k in ('G_UNIT','G_WARS','G_TERROR') for x in F[k])
I={
'home':'<path d="M10 46 L50 12 L90 46"/><path d="M20 38 V88 H80 V38"/><path d="M42 88 V62 H58 V88"/>',
'rank':'<path d="M14 30 L50 12 L86 30"/><path d="M14 52 L50 34 L86 52"/><path d="M14 74 L50 56 L86 74"/>',
'flame':'<path d="M50 10 C62 28 70 36 70 52 A20 20 0 0 1 30 52 C30 40 40 34 44 24 C48 34 54 36 50 10Z"/><path d="M28 88 H72"/><path d="M36 78 H64"/>',
'comp':'<circle cx="50" cy="50" r="38"/><path d="M50 22 L60 50 L50 78 L40 50Z"/><path d="M50 6 V14 M50 86 V94 M6 50 H14 M86 50 H94"/>',
'link':'<rect x="10" y="36" width="46" height="28" rx="14"/><rect x="44" y="36" width="46" height="28" rx="14"/>',
}
def ic(k): return f'<svg class="ic" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg>'
pillars=[('home','חיים בלב הקהילה','החניכים גרים בקיבוץ, עם משפחות מאמצות, ומשתלבים בחיי הקהילה המתחדשת.'),
('rank','זהות ומנהיגות','מפגשים עם מפקדים בכירים בעבר ובהווה ועם דמויות מפתח בחברה הישראלית.'),
('flame','עשייה ומורשת','החניכים שומרים על אתרי ההנצחה והמורשת, מהמצפה ועד סינגל האופניים.'),
('comp','הכנה לשירות','כושר קרבי, ניווטים ומפגשים אישיים עם לוחמי היחידה.'),
('link','קשר לכל החיים','הבוגרים חוזרים לפגוש את החניכים, וסגל המכינה מלווה אותם לאורך כל הדרך.')]
CI=['f-group-clean','u-I40q_057','f-mitzpe-flag','u-I40q_079','f-teens-walk']
PIL=''.join(f'<article class="card"><div class="cimg"><img src="img/{CI[i]}.jpg" alt="" loading="lazy"></div><div class="ch"><span class="meta">0{i+1} / 05</span>{ic(k)}</div><h3>{h}</h3><p>{p}</p></article>' for i,(k,h,p) in enumerate(pillars))
vals=[('u-I40q_081','דבקות במשימה','50% 50%'),('u-6EPw_064','יצירתיות','50% 35%'),('u-I40q_141','שאיפה למצוינות','50% 40%'),('u-I40q_142','ענווה','50% 45%')]
VAL=''.join(f'<img class="vimg{" on" if n==0 else ""}" data-v="{n}" src="img/{f}.jpg" alt="" loading="lazy" style="object-position:{pos}">' for n,(f,v,pos) in enumerate(vals))
VALW=''.join(f'<li class="vw{" on" if n==0 else ""}" data-v="{n}"><span class="meta">0{n+1}</span>{v}</li>' for n,(f,v,pos) in enumerate(vals))

def seg_clock(text):
    W,H,T,G=56,100,11,1.5
    def hz(x1,x2,y):
        h=T/2;return [(x1,y),(x1+h,y-h),(x2-h,y-h),(x2,y),(x2-h,y+h),(x1+h,y+h)]
    def vt(x,y1,y2):
        h=T/2;return [(x,y1),(x+h,y1+h),(x+h,y2-h),(x,y2),(x-h,y2-h),(x-h,y1+h)]
    S={'a':hz(T/2+G,W-T/2-G,T/2),'g':hz(T/2+G,W-T/2-G,H/2),'d':hz(T/2+G,W-T/2-G,H-T/2),
       'f':vt(T/2,T/2+G,H/2-G),'b':vt(W-T/2,T/2+G,H/2-G),'e':vt(T/2,H/2+G,H-T/2-G),'c':vt(W-T/2,H/2+G,H-T/2-G)}
    D={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
    out=[];x=0
    for ch in text:
        if ch.isdigit():
            for k,p in S.items():
                on=k in D[ch]
                out.append(f'<polygon class="{"on" if on else "off"}" points="{" ".join(f"{px+x:.1f},{py:.1f}" for px,py in p)}"/>')
            x+=W+14
        elif ch=='.':
            out.append(f'<rect class="on" x="{x-4:.1f}" y="{H-T:.1f}" width="{T}" height="{T}"/>');x+=T+10
        elif ch==':':
            out.append(f'<g class="colon"><rect class="on" x="{x:.1f}" y="{H*0.28:.1f}" width="{T}" height="{T}"/><rect class="on" x="{x:.1f}" y="{H*0.66:.1f}" width="{T}" height="{T}"/></g>');x+=T+18
        elif ch==' ':
            x+=46
    return f'<svg class="clock" viewBox="-8 -2 {x+2:.0f} {H+4}" role="img" aria-label="{text}"><g transform="skewX(-6) translate(6 0)">{"".join(out)}</g></svg>'
CLOCK='<div class="clockwrap">'+seg_clock('07.10')+seg_clock('06:29')+'</div>'
import sys
SRC=sys.argv[1] if len(sys.argv)>1 else 'src.html'
S=open(SRC,encoding='utf-8').read()
for k,v in {'{{J}}':J,'{{MAP}}':MAP,'{{NAMES}}':names,'{{PIL}}':PIL,'{{VAL}}':VAL,'{{VALW}}':VALW,'{{CLOCK}}':CLOCK}.items(): S=S.replace(k,v)
open('index.html','w',encoding='utf-8').write(S)
print('built',len(S))
