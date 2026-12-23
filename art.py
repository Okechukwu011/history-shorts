"""Drawing toolkit (cairo). Everything is drawn from code; no outside images."""
import math, random
import cairocffi as cairo
W,H=1080,1920
INK='#2b1d16'
def rgb(h,a=1.0):
    h=h.lstrip('#'); h=h if len(h)==6 else ''.join(q*2 for q in h); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))+(a,)
def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def pop(x):
    x=clamp(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
class P:
    """Save/restore with a move, scale and rotation."""
    def __init__(s,c,x=0,y=0,k=1,r=0,kx=1): s.c=c;s.a=(x,y,k,r,kx)
    def __enter__(s):
        x,y,k,r,kx=s.a; s.c.save(); s.c.translate(x,y); s.c.rotate(r); s.c.scale(k*kx,k)
    def __exit__(s,*a): s.c.restore()
def fill(c,col,a=1,line=0,lc=INK):
    c.set_source_rgba(*rgb(col,a))
    if line: c.fill_preserve(); c.set_source_rgba(*rgb(lc)); c.set_line_width(line); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.fill()
def circ(c,x,y,r,col,line=0,a=1): c.new_path(); c.arc(x,y,r,0,7); fill(c,col,a,line)
def oval(c,x,y,rx,ry,col,line=0,a=1):
    c.new_path(); c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a,line)
def rrect(c,x,y,w,h,r,col,line=0,a=1):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); fill(c,col,a,line)
def poly(c,pts,col,line=0,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); fill(c,col,a,line)
def stroke(c,pts,col,w,a=1):
    c.new_path(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(*rgb(col,a)); c.set_line_width(w); c.stroke()
def arcline(c,x,y,r,a0,a1,col,w):
    c.new_path(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.arc(x,y,r,a0,a1); c.set_source_rgba(*rgb(col)); c.set_line_width(w); c.stroke()
def text(c,s,x,y,size,col,font='Anton',outline=0,oc=INK,align='c'):
    c.select_font_face(font); c.set_font_size(size); e=c.text_extents(s)
    X=x-(e[4]/2 if align=='c' else 0); c.new_path(); c.move_to(X,y); c.text_path(s)
    if outline: c.set_source_rgba(*rgb(oc)); c.set_line_width(outline*2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*rgb(col)); c.fill(); return e[4]
def sky(c,top,bot,hz=1200):
    g=cairo.LinearGradient(0,0,0,hz); g.add_color_stop_rgba(0,*rgb(top)); g.add_color_stop_rgba(1,*rgb(bot))
    c.set_source(g); c.paint()
def rays(c,x,y,t,col,a=.35,n=14):
    for i in range(n):
        b=i*2*math.pi/n+t*.12; poly(c,[(x,y),(x+2400*math.cos(b),y+2400*math.sin(b)),(x+2400*math.cos(b+math.pi/n),y+2400*math.sin(b+math.pi/n))],col,a=a)
def hills(c,y,amp,off,col,wl=700):
    c.new_path(); c.move_to(0,H)
    for x in range(0,W+30,30): c.line_to(x,y+amp*math.sin((x+off)/wl*6.283)+amp*.4*math.sin((x+off)/wl*15.1+1))
    c.line_to(W,H); c.close_path(); fill(c,col)
def ground(c,y,off,col,edge,dash='#fff3d6'):
    c.rectangle(0,y,W,H-y); fill(c,col); c.rectangle(0,y,W,12); fill(c,edge)
    r=random.Random(3)
    for i in range(46):
        x=(r.uniform(0,1400)-off)%1400-150; yy=y+30+r.random()**1.4*650; oval(c,x,yy,r.uniform(8,34),r.uniform(3,7),edge,a=.45)
def cloud(c,x,y,k,col='#fff6e0'):
    with P(c,x,y,k):
        for a,b,r in((-90,10,48),(-30,-22,66),(45,-8,56),(100,14,40)): circ(c,a,b,r,col)
        rrect(c,-135,8,275,48,24,col)
def tree(c,x,y,k,leaf='#5d7d3a',fruit=None,sway=0):
    with P(c,x,y,k):
        poly(c,[(-26,0),(-16,-240),(16,-240),(26,0)],'#6b4327',7)
        with P(c,0,-240,1,sway):
            for a,b,r in((-90,-40,100),(80,-50,105),(0,-140,125)): circ(c,a,b,r,leaf,8)
            for a,b,r in((-90,-40,94),(80,-50,99),(0,-140,119)): circ(c,a,b,r,leaf)
            if fruit:
                for a,b in((-110,-60),(-50,-120),(20,-190),(70,-100),(110,-20),(-20,-30)): circ(c,a,b,19,fruit,5)
def dust(c,x,y,t,n=6,col='#fff0cf'):
    for i in range(n):
        q=(t*1.6+i/n)%1; circ(c,x-q*190,y-q*46-10*math.sin(i*3),12+34*q,col,a=.55*(1-q))
def apple(c,x,y,k=1,r=0,bad=False,bite=False):
    with P(c,x,y,k,r):
        c.new_path(); c.arc(-16,0,30,0,7); c.new_sub_path(); c.arc(16,0,30,0,7); fill(c,INK,1,14)
        circ(c,-16,0,30,'#a8582f' if bad else '#d43d2a'); circ(c,16,0,30,'#a8582f' if bad else '#d43d2a')
        stroke(c,[(0,-24),(6,-50)],INK,8); oval(c,24,-46,18,8,'#5d7d3a',4)
        if bad:
            for a,b,s in((-20,6,10),(14,-8,7),(20,14,8)): circ(c,a,b,s,'#5b3320')
            for d in(-1,1): stroke(c,[(d*50,-60),(d*62,-84),(d*50,-106)],'#7f9a3f',7)
def limb(c,x,y,a1,l1,a2,l2,w,col,tip=None,tipcol=None,foot=False):
    kx,ky=x+l1*math.sin(a1),y+l1*math.cos(a1); ex,ey=kx+l2*math.sin(a2),ky+l2*math.cos(a2)
    stroke(c,[(x,y),(kx,ky),(ex,ey)],INK,w+12); stroke(c,[(x,y),(kx,ky),(ex,ey)],col,w)
    if foot:
        with P(c,ex,ey,1,-a2*.8): rrect(c,-16,-12,56,26,12,tipcol or '#4a2f20',6)
    elif tipcol: circ(c,ex,ey,w*.62,tipcol,5)
    return ex,ey
def person(c,x,y,k=1,ph=0,pose='run',skin='#e8b48a',shirt='#f7f0dc',shorts='#2f5d62',hair='#3a2417',num=None,face='ok',
           tache=False,cap=None,wave=None,lean=0,flip=1,sleeve=None,medal=False,arms=None):
    """Origin is between the feet. pose: run/stand/sit/walk. face: ok/smile/pain/sleep/dizzy/shock."""
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; s,co=math.sin(ph),math.cos(ph)
    bob=-abs(co)*22*A
    with P(c,x,y,k,0,flip):
      with P(c,0,-205+bob,1,lean):
        sl=sleeve or shirt
        def leg(q):
            if pose=='sit': return (1.45,.15)
            th=A*math.sin(q)+.05; return th,th-(.12+1.25*A*max(0,math.cos(q)))
        def arm(q):
            u=-A*.95*math.sin(q); return u,u+(.25+1.35*A)
        a,b=arm(ph+math.pi) if not arms else arms[0]; limb(c,0,-128,a,62,b,58,24,skin,tipcol=skin)
        a,b=leg(ph+math.pi); limb(c,-6,0,a,98,b,96,32,skin,foot=True)
        a,b=leg(ph); limb(c,6,0,a,98,b,96,32,skin,foot=True)
        for q in(ph+math.pi,ph):
            a,_=leg(q); stroke(c,[(0,-4),(62*math.sin(a),62*math.cos(a))],INK,60)
        for q in(ph+math.pi,ph):
            a,_=leg(q); stroke(c,[(0,-4),(62*math.sin(a),62*math.cos(a))],shorts,48)
        rrect(c,-42,-160,84,166,34,shirt,7)
        c.rectangle(-42,-26,84,26); c.save(); fill(c,shorts); c.restore()
        if num: rrect(c,-29,-118,58,50,6,'#fffaf0',4); text(c,str(num),0,-79,38,INK)
        if medal: stroke(c,[(-22,-155),(2,-96),(24,-155)],'#c0392b',9); circ(c,2,-86,22,'#f2b632',5)
        hx,hy=8,-212
        stroke(c,[(2,-150),(6,-180)],INK,40); stroke(c,[(2,-150),(6,-180)],skin,28)
        circ(c,hx,hy,55,skin,7)
        c.save(); c.new_path(); c.arc(hx,hy,51,0,7); c.clip(); poly(c,[(hx-70,hy+14),(hx-28,hy+6),(hx-14,hy-24),(hx+60,hy-28),(hx+60,hy-80),(hx-70,hy-80)],hair); c.restore()
        circ(c,hx-14,hy+8,11,skin,4)
        oval(c,hx+55,hy+8,14,10,skin,5); circ(c,hx+46,hy+8,10,skin)
        ex,ey=hx+28,hy-6
        if face in('pain','sleep'):
            if face=='sleep': arcline(c,ex,ey,10,.2,2.9,INK,6)
            else: stroke(c,[(ex-10,ey-8),(ex+6,ey),(ex-10,ey+8)],INK,6)
        elif face=='dizzy': stroke(c,[(ex-9,ey-9),(ex+9,ey+9)],INK,6); stroke(c,[(ex+9,ey-9),(ex-9,ey+9)],INK,6)
        elif face=='shock': circ(c,ex,ey,14,'#ffffff',5); circ(c,ex+3,ey,5,INK)
        else: circ(c,ex,ey,7,INK)
        if face=='smile': arcline(c,hx+24,hy+16,17,.1,2.4,INK,6)
        elif face in('pain','dizzy'): arcline(c,hx+30,hy+38,12,3.4,6.0,INK,6)
        elif face=='shock': oval(c,hx+30,hy+30,9,12,INK)
        else: stroke(c,[(hx+20,hy+28),(hx+38,hy+26)],INK,6)
        if tache: stroke(c,[(hx+20,hy+20),(hx+36,hy+14),(hx+52,hy+22)],hair,10)
        if cap: 
            c.new_path(); c.arc(hx,hy-16,56,math.pi,0); c.close_path(); fill(c,cap,1,7); rrect(c,hx+20,hy-26,64,16,8,cap,6)
        a,b=arms[1] if arms else arm(ph)
        if wave is not None: a,b=1.75,2.7+.35*math.sin(wave*9)
        limb(c,0,-128,a,72 if wave is not None else 62,b,74 if wave is not None else 58,24,skin,tipcol=skin); stroke(c,[(0,-130),(26*math.sin(a),-130+26*math.cos(a))],sl,36)
def car(c,x,y,k,t,passengers=()):
    """1900s open motorcar, driving right."""
    j=3*math.sin(t*38)
    with P(c,x,y+j,k):
        for f in passengers: f()
        c.new_path(); c.move_to(-250,-70); c.line_to(-250,-190); c.curve_to(-250,-230,-190,-230,-180,-190); c.line_to(-165,-140); c.line_to(-10,-140)
        c.line_to(0,-180); c.line_to(30,-180); c.line_to(40,-150); c.line_to(225,-140); c.line_to(235,-70); c.close_path(); fill(c,'#a8322a',1,9)
        rrect(c,-270,-82,540,26,10,'#6e1f1a',7); stroke(c,[(30,-150),(64,-250)],INK,10); 
        c.save(); c.translate(-8,-222); c.rotate(-.5); c.scale(.35,1); c.arc(0,0,40,0,7); c.restore(); c.set_source_rgba(*rgb(INK)); c.set_line_width(9); c.stroke()
        for yy in(-128,-112,-96): stroke(c,[(80,yy),(200,yy)],'#6e1f1a',6)
        circ(c,246,-130,24,'#f2b632',7)
        for wx in(-165,165):
            circ(c,wx,-40-j,76,INK); circ(c,wx,-40-j,60,'#e9d3a1')
            for i in range(6):
                a=t*9+i*math.pi/3; stroke(c,[(wx,-40-j),(wx+58*math.cos(a),-40-j+58*math.sin(a))],'#6b4327',9)
            circ(c,wx,-40-j,15,'#6b4327',5)
def dog(c,x,y,k,ph,col='#7a5230'):
    s=math.sin(ph); hop=-abs(math.cos(ph))*28
    with P(c,x,y+hop,k,.06*s):
        for lx,d in((-78,1),(-60,-1),(62,-1),(80,1)):
            a=.75*s*d; stroke(c,[(lx,-88),(lx+78*math.sin(a),-88+78*math.cos(a))],INK,30); stroke(c,[(lx,-88),(lx+78*math.sin(a),-88+78*math.cos(a))],col,18)
        stroke(c,[(-100,-120),(-150,-165+14*s)],INK,28); stroke(c,[(-100,-120),(-150,-165+14*s)],col,16)
        rrect(c,-112,-146,222,76,36,col,7)
        poly(c,[(92,-190),(150,-206),(212,-172),(208,-150),(150,-128),(96,-110)],col,7)
        poly(c,[(158,-146),(210,-140),(160,-122+8*s)],'#c0392b',5); poly(c,[(172,-148),(180,-134),(188,-147)],'#fff')
        poly(c,[(104,-186),(92,-232),(134,-200)],col,6); circ(c,210,-166,9,INK); circ(c,154,-176,7,INK); stroke(c,[(140,-194),(164,-186)],INK,6)
def crowd(c,y,t,n=11,cheer=1,seed=1,k=1):
    r=random.Random(seed); cols=['#2f5d62','#a8322a','#d99a2b','#4c4a6b','#e9d3a1','#7a5230']; sk=['#e8b48a','#c98f63','#8a5a3a','#f0c9a4']
    for i in range(n):
        x=(i+.5)*W/n+r.uniform(-14,14); b=abs(math.sin(t*6+r.random()*6))*26*cheer; co=r.choice(cols); s=r.choice(sk)
        with P(c,x,y-b,k):
            if cheer:
                for d in(-1,1): stroke(c,[(d*34,20),(d*56,-70-10*math.sin(t*9+i))],INK,28); stroke(c,[(d*34,20),(d*56,-70-10*math.sin(t*9+i))],s,17)
            rrect(c,-44,0,88,190,30,co,6); circ(c,0,-34,36,s,6)
            h=r.random()
            if h<.5: rrect(c,-50,-62,100,13,6,'#ead9ae',5); rrect(c,-30,-92,60,34,8,'#ead9ae',5)
            else: 
                c.new_path(); c.arc(0,-40,37,math.pi,0); c.close_path(); fill(c,'#3a2417',1,5)
            circ(c,-12,-32,4,INK); circ(c,12,-32,4,INK); oval(c,0,-15,8,6 if cheer else 2,INK)
def bottle(c,x,y,k,col,label,r=0):
    with P(c,x,y,k,r):
        rrect(c,-24,-250,48,100,10,col,8); rrect(c,-60,-170,120,190,24,col,8); rrect(c,-20,-272,40,30,6,'#c79a5b',6)
        rrect(c,-52,-120,104,86,6,'#fff3d6',5); 
        if label=='skull':
            circ(c,0,-86,24,INK); rrect(c,-13,-72,26,20,4,INK); circ(c,-9,-86,6,'#fff3d6'); circ(c,9,-86,6,'#fff3d6')
        else: text(c,label,0,-66,30,INK)
