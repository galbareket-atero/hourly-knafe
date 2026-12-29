# Base knafeh drawing. Usage: python3 generate.py SEED OUT.svg ; then rsvg-convert OUT.svg -o OUT.png
# Change the toppings section for each new flavor.
import random, math, sys
random.seed(int(sys.argv[1]))
W,H=1200,900
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<radialGradient id="bg" cx="40%" cy="30%" r="85%"><stop offset="0" stop-color="#5a3b28"/><stop offset="1" stop-color="#1c110b"/></radialGradient>
<radialGradient id="plate" cx="42%" cy="35%" r="70%"><stop offset="0" stop-color="#fffdf8"/><stop offset=".8" stop-color="#e9e2d6"/><stop offset="1" stop-color="#c9bfae"/></radialGradient>
<radialGradient id="crust" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#f7a62a"/><stop offset=".65" stop-color="#e07c12"/><stop offset="1" stop-color="#9c4a08"/></radialGradient>
<linearGradient id="cheese" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset="1" stop-color="#e8c988"/></linearGradient>
<filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .15  0 0 0 0 0  1.6 0 0 0 -.65"/><feComposite in2="SourceAlpha" operator="in"/></filter>
</defs>''')
o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
o.append('<ellipse cx="620" cy="540" rx="520" ry="320" fill="#000" opacity=".55" filter="url(#blur)"/>')
o.append('<ellipse cx="600" cy="500" rx="520" ry="330" fill="url(#plate)"/><ellipse cx="600" cy="500" rx="440" ry="272" fill="none" stroke="#c6a45c" stroke-width="5"/>')
cx,cy,rx,ry,d=600,450,360,210,70
# syrup pool
o.append(f'<ellipse cx="{cx+10}" cy="{cy+d+20}" rx="{rx+45}" ry="{ry+12}" fill="#d98a10" opacity=".45" filter="url(#soft)"/>')
# side: cheese + bottom crust
o.append(f'<path d="M{cx-rx},{cy} L{cx-rx},{cy+d} A{rx},{ry} 0 0 0 {cx+rx},{cy+d} L{cx+rx},{cy} Z" fill="url(#cheese)"/>')
def edge(a,off): return cx+rx*math.cos(a), cy+ry*math.sin(a)+off
def strand(x,y,l,ang,c,w,op=1):
    mx=x+math.cos(ang)*l/2+random.uniform(-5,5); my=y+math.sin(ang)*l/2+random.uniform(-5,5)
    o.append(f'<path d="M{x:.0f},{y:.0f} Q{mx:.0f},{my:.0f} {x+math.cos(ang)*l:.0f},{y+math.sin(ang)*l:.0f}" stroke="{c}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round" opacity="{op}"/>')
for _ in range(900):
    a=random.uniform(0.02,math.pi-.02); x,y=edge(a,random.choice([random.uniform(d-16,d),random.uniform(0,12)]))
    strand(x,y,random.uniform(8,26),random.uniform(-.4,.4),random.choice(['#c9690c','#e8901c','#a9520a','#f2ac3a']),random.uniform(1.5,3))
for _ in range(14):
    a=random.uniform(.15,math.pi-.15); x,y=edge(a,14)
    o.append(f'<path d="M{x:.0f},{y:.0f} q{random.uniform(-8,8):.0f},30 {random.uniform(-4,4):.0f},{random.uniform(30,48):.0f}" stroke="#fff3cc" stroke-width="{random.uniform(5,13):.0f}" stroke-linecap="round" fill="none" opacity=".9"/>')
# top
o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#crust)"/>')
def pt(s=1):
    r=math.sqrt(random.random())*s; a=random.uniform(0,6.283); return cx+rx*r*math.cos(a), cy+ry*r*math.sin(a)
for _ in range(6500):
    x,y=pt(1.0); strand(x,y,random.uniform(7,24),random.uniform(0,6.28),random.choice(['#f9b73c','#ee9220','#d9730d','#ffc95a','#b85a08','#f4a02a']),random.uniform(1,2.8),.9)
o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" filter="url(#grain)" opacity=".75"/>')
# syrup gloss
for _ in range(70):
    x,y=pt(.92); strand(x,y,random.uniform(10,45),random.uniform(-.3,.3),'#fff1c4',random.uniform(2,6),.45)
# pistachio
def crumb(x,y,s):
    p=[(x+math.cos(i*1.05+random.random())*s*random.uniform(.6,1.3), y+math.sin(i*1.05+random.random())*s*.7*random.uniform(.6,1.3)) for i in range(6)]
    P=' '.join(f'{a:.0f},{b:.0f}' for a,b in p)
    o.append(f'<polygon points="{P}" transform="translate(3,4)" fill="#4a2400" opacity=".4"/><polygon points="{P}" fill="{random.choice(["#8fae2e","#a9c43c","#6f8f1f","#c3d45a","#7d9a2a","#8a5a4a"])}"/>')
for _ in range(520):
    crumb(cx+random.gauss(0,75), cy+random.gauss(0,42), random.uniform(3,10))
for _ in range(220):
    x,y=pt(.95); crumb(x,y,random.uniform(2,4))
# rose petals
for _ in range(11):
    x,y=pt(.75); r=random.uniform(18,30); g=random.uniform(0,360)
    o.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate({g:.0f}) scale(1,.72)"><path d="M0,{r} C{-r*1.4},{r*.2} {-r*.8},{-r} 0,{-r*.55} C{r*.8},{-r} {r*1.4},{r*.2} 0,{r}Z" fill="{random.choice(["#b81e4e","#d23d68","#8f1238"])}"/><path d="M0,{r*.8} Q{r*.1},0 0,{-r*.4}" stroke="#f08aa8" stroke-width="2" fill="none" opacity=".7"/></g>')
# cut lines
for a in (0.5,1.65,2.7):
    o.append(f'<line x1="{cx+rx*.97*math.cos(a):.0f}" y1="{cy+ry*.97*math.sin(a):.0f}" x2="{cx-rx*.97*math.cos(a):.0f}" y2="{cy-ry*.97*math.sin(a):.0f}" stroke="#7a3604" stroke-width="3" opacity=".5"/>')
o.append('</svg>')
open(sys.argv[2],'w').write(''.join(o))
