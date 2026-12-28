import asyncio
from playwright.async_api import async_playwright
K='#1d1a24';O='#ff9a3d';C='#fff1dd';T='#2fc4b8';P='#ff8fa3'
def g(x,y,s,b):return f'<g transform="translate({x} {y}) scale({s})" stroke-linecap="round" stroke-linejoin="round">{b}</g>'
def eyes(m,dx,y,r=11):
    if m=='calm':return ''.join(f'<ellipse cx="{q}" cy="{y}" rx="{r}" ry="{r*1.35}" fill="{K}"/><circle cx="{q+3}" cy="{y-6}" r="{r*.32}" fill="#fff"/>' for q in(-dx,dx))
    if m=='shock':return ''.join(f'<circle cx="{q}" cy="{y}" r="{r*2.1}" fill="#fff" stroke="{K}" stroke-width="6"/><circle cx="{q}" cy="{y}" r="{r*.55}" fill="{K}"/>' for q in(-dx,dx))
    return ''.join(f'<path d="M{q-r*1.6} {y} H{q+r*1.6}" stroke="{K}" stroke-width="8"/><path d="M{q-r*.9} {y+3} a{r*.9} {r*.9} 0 0 0 {r*1.8} 0z" fill="{K}"/>' for q in(-dx,dx))
def mouth(m,y,cat=True):
    if m=='calm':return f'<path d="M-16 {y} q8 12 16 0 q8 12 16 0" fill="none" stroke="{K}" stroke-width="6"/>' if cat else f'<path d="M-14 {y} q14 12 28 0" fill="none" stroke="{K}" stroke-width="7"/>'
    if m=='shock':return f'<ellipse cx="0" cy="{y+12}" rx="12" ry="17" fill="{K}"/>'
    return f'<path d="M-14 {y+8} h28" stroke="{K}" stroke-width="7"/>'
def mimi(m):   # A: soft, big head, few details
    up=m=='shock'
    arm=(f'<path d="M-50 128 Q-98 100 -100 62 M50 128 Q98 100 100 62"' if up else f'<path d="M-50 128 Q-82 150 -78 184 M50 128 Q82 150 78 184"')
    return f'''<path d="M52 205 Q130 210 118 140 Q114 118 128 104" fill="none" stroke="{K}" stroke-width="34"/><path d="M52 205 Q130 210 118 140 Q114 118 128 104" fill="none" stroke="{O}" stroke-width="21"/>
{arm} fill="none" stroke="{K}" stroke-width="38"/>{arm} fill="none" stroke="#fff" stroke-width="25"/>
<path d="M-52 100 Q-72 215 -56 228 H56 Q72 215 52 100z" fill="#fff" stroke="{K}" stroke-width="7"/><path d="M-20 100 L0 142 L20 100z" fill="{O}" stroke="{K}" stroke-width="6"/><path d="M0 142 V226" stroke="{K}" stroke-width="5"/><circle cx="14" cy="168" r="5" fill="{T}"/><circle cx="14" cy="194" r="5" fill="{T}"/>
<path d="M-104 -30 L-98 -122 Q-94 -132 -84 -124 L-34 -84 Q0 -92 34 -84 L84 -124 Q94 -132 98 -122 L104 -30 Q124 20 96 66 Q62 108 0 108 Q-62 108 -96 66 Q-124 20 -104 -30z" fill="{O}" stroke="{K}" stroke-width="7"/>
<path d="M-86 -66 L-84 -102 L-54 -80z M86 -66 L84 -102 L54 -80z" fill="{P}"/>
<ellipse cx="0" cy="56" rx="46" ry="34" fill="{C}"/><path d="M-9 36 h18 l-9 10z" fill="{P}" stroke="{P}" stroke-width="5"/>
<circle cx="-74" cy="44" r="13" fill="{P}" opacity=".55"/><circle cx="74" cy="44" r="13" fill="{P}" opacity=".55"/>
{eyes(m,48,14,13)}{mouth(m,52)}
<path d="M-108 -34 Q0 -66 108 -34" fill="none" stroke="{K}" stroke-width="14"/>
<circle cx="-34" cy="-54" r="27" fill="{T}" stroke="{K}" stroke-width="7"/><circle cx="34" cy="-54" r="27" fill="{T}" stroke="{K}" stroke-width="7"/><path d="M-46 -60 q6 -10 16 -10 M22 -60 q6 -10 16 -10" stroke="#fff" stroke-width="6" fill="none"/>'''
def doodle(m):  # B: loose doodle cat, stick limbs
    up=m=='shock'
    a='M0 128 L-62 88 M0 128 L62 88' if up else 'M0 128 L-46 176 M0 128 L46 176'
    return f'''<path d="M0 90 V178 M0 178 L-34 236 h-14 M0 178 L34 236 h14 {a}" stroke="{K}" stroke-width="13" fill="none"/><path d="M4 172 Q70 190 74 130 q2 -18 16 -22" stroke="{K}" stroke-width="12" fill="none"/>
<path d="M-92 -20 L-82 -104 L-34 -70 Q0 -78 34 -70 L82 -104 L92 -20 Q104 88 0 92 Q-104 88 -92 -20z" fill="#fff" stroke="{K}" stroke-width="11"/>
<path d="M0 -72 v26 M-20 -70 v16 M20 -70 v16" stroke="{O}" stroke-width="10"/>{eyes(m,38,12,11)}{mouth(m,42)}
<path d="M-94 8 h-34 M-92 30 l-32 10 M94 8 h34 M92 30 l32 10" stroke="{K}" stroke-width="6"/>'''
def you(m,hood='#6f7bf7'):
    up=m=='shock'
    a='M-34 128 L-88 84 M34 128 L88 84' if up else 'M-36 128 L-54 186 M36 128 L54 186'
    return f'''<path d="M-18 200 V246 h-16 M18 200 V246 h16" stroke="{K}" stroke-width="14" fill="none"/><path d="{a}" stroke="{K}" stroke-width="34" fill="none"/><path d="{a}" stroke="{hood}" stroke-width="20" fill="none"/>
<path d="M-42 104 Q-54 210 -42 212 H42 Q54 210 42 104z" fill="{hood}" stroke="{K}" stroke-width="9"/><path d="M-22 160 h44 v24 h-44z" fill="none" stroke="{K}" stroke-width="5" opacity=".5"/>
<circle cx="0" cy="8" r="96" fill="#fff" stroke="{K}" stroke-width="10"/><path d="M-26 -86 q8 -34 24 -30 M0 -88 q10 -30 30 -20" stroke="{K}" stroke-width="9" fill="none"/>{eyes(m,34,8,12)}{mouth(m,42,False)}'''
def row(y,n,t,sub,f,col,extra=''):
    b=f'<rect x="40" y="{y}" width="1000" height="560" rx="44" fill="{col}"/><circle cx="102" cy="{y+68}" r="36" fill="{K}"/><text x="102" y="{y+83}" font-size="44" fill="#fff" text-anchor="middle" font-weight="700">{n}</text><text x="156" y="{y+66}" font-size="42" fill="{K}" font-weight="700">{t}</text><text x="156" y="{y+104}" font-size="29" fill="{K}" opacity=".75">{sub}</text>'
    for i,m in enumerate(['calm','shock','tired']):b+=g(210+330*i,y+296,1.0,f(m))
    return b+extra
def both(m):return g(-30,0,1,you(m))+g(98,150,.42,mimi(m))
S=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1840" font-family="Poppins"><rect width="1080" height="1840" fill="#f7f3ee"/>'+row(40,'A','Simple Mimi','same cat, softer, fewer details',mimi,'#cfeeea')+row(640,'B','Doodle Mimi','super simple, hand-drawn feel',doodle,'#ffe3c2')+row(1240,'C','"You" + tiny Mimi','you are the star, Mimi rides along',both,'#dcdcff')+'</svg>'
# sample scene: falling asleep jerk
st=''.join(f'<circle cx="{(i*397)%1080}" cy="{(i*233)%760}" r="{2+i%4}" fill="#fff" opacity="{.25+.1*(i%5)}"/>' for i in range(46))
def stair(x,y):return ''.join(f'<path d="M{x+i*120} {y+i*78} h120 v78" fill="none" stroke="#8f86e8" stroke-width="16"/>' for i in range(4))
S2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" font-family="Poppins"><defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241d52"/><stop offset="1" stop-color="#4a3c93"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#n)"/>{st}
{stair(90,470)}<g stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".55"><path d="M610 520 v110 M700 460 v140 M860 480 v120 M960 560 v90"/></g>
<g transform="rotate(16 780 860)">{g(780,860,1.45,you('shock'))}</g>
<g transform="translate(0 40)"><rect x="90" y="1530" width="900" height="110" rx="30" fill="#8a5a3c" stroke="{K}" stroke-width="10"/><rect x="110" y="1430" width="860" height="125" rx="50" fill="#f4efff" stroke="{K}" stroke-width="10"/><rect x="60" y="1330" width="50" height="350" rx="20" fill="#8a5a3c" stroke="{K}" stroke-width="10"/><rect x="970" y="1430" width="50" height="250" rx="20" fill="#8a5a3c" stroke="{K}" stroke-width="10"/><rect x="140" y="1370" width="230" height="100" rx="46" fill="#fff" stroke="{K}" stroke-width="10"/></g>
{g(255,1375,.62,mimi('tired'))}
<text x="540" y="330" font-size="92" font-weight="700" fill="#ffd84d" stroke="{K}" stroke-width="18" paint-order="stroke" text-anchor="middle">you miss a step</text></svg>'''
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch();
        for n,s,h in(('mimi-looks',S,1840),('sample-scene',S2,1920)):
            q=await b.new_page(viewport=dict(width=1080,height=h));await q.set_content('<body style="margin:0">'+s);await q.wait_for_timeout(300);await q.screenshot(path=n+'.png')
        await b.close()
asyncio.run(go())
