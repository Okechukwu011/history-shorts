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
           tache=False,cap=None,wave=None,lean=0,flip=1,sleeve=None,medal=False,arms=None,peg=False,trousers=False):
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
        for q,ox in((ph+math.pi,-6),(ph,6)):
            a,b=leg(q)
            if peg:  # wooden legs below the knee
                kx,ky=ox+98*math.sin(a),98*math.cos(a); ex,ey=kx+100*math.sin(b),ky+100*math.cos(b)
                stroke(c,[(kx,ky),(ex,ey)],INK,24); stroke(c,[(kx,ky),(ex,ey)],'#c79a5b',13)
                stroke(c,[(ox,0),(kx,ky)],INK,46); stroke(c,[(ox,0),(kx,ky)],shorts,34)
            else: limb(c,ox,0,a,98,b,96,32,shorts if trousers else skin,foot=True)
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

# --- railway + baboon props (added for 2026-12-24) ---
def reach(sx,sy,tx,ty,l1,l2,bend=1):
    """Elbow and hand for an arm of two bones that tries to touch a point."""
    dx,dy=tx-sx,ty-sy; d=max(1,math.hypot(dx,dy)); m=min(d,(l1+l2)*.995); a=math.atan2(dy,dx)
    q=math.acos(clamp((l1*l1+m*m-l2*l2)/(2*l1*m),-1,1))*bend
    return (sx+l1*math.cos(a+q),sy+l1*math.sin(a+q)),(sx+m*math.cos(a),sy+m*math.sin(a))
def baboon(c,x,y,k=1,ph=0,walk=0,hands=(None,None),face='ok',cap=None,badge=None,flip=1,look=0,t=0,talk=0):
    """Upright chacma baboon, origin between the feet, facing right. hands: world points to hold."""
    F,D,L,S='#8d7a54','#6a5a3c','#b3a072','#4b3a38'
    s=math.sin(ph); bob=-abs(math.cos(ph))*12*walk
    def loc(p): return ((p[0]-x)/(k*flip),(p[1]-y)/k-bob)
    def arm(sx,sy,p,rest,col):
        (ex,ey),(hx,hy)=reach(sx,sy,*(loc(p) if p else rest),82,86)
        for w,q in((44,INK),(32,col)): stroke(c,[(sx,sy),(ex,ey),(hx,hy)],q,w)
        circ(c,hx,hy,19,S,5)
    def leg(ox,q,col):
        a=.55*walk*math.sin(q); kx,ky=ox+16+62*math.sin(a),-122+58*math.cos(a); fx,fy=ox-4+90*math.sin(a),-14-26*walk*max(0,math.cos(q))-bob
        for w,z in((52,INK),(39,col)): stroke(c,[(ox,-122),(kx,ky),(fx,fy)],z,w)
        rrect(c,fx-20,fy-10,68,24,12,S,5)
    with P(c,x,y+bob*k,k,0,flip):
        w=10*math.sin(t*3)
        for q,z in((26,INK),(15,D)):
            c.new_path(); c.move_to(-48,-120); c.curve_to(-120,-190,-165,-190+w,-160,-95+w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(z)); c.set_line_width(q); c.stroke()
        leg(24,ph+math.pi,D); arm(26,-232,hands[1],(70,-110+8*s*walk),D); leg(-30,ph,F)
        with P(c,-4,-172,1,.12): oval(c,0,0,64,98,F,7); oval(c,26,14,28,66,L)
        pts=[]
        for i in range(22):
            a=i/22*6.283; r=1 if i%2 else 1.17; pts.append((6+84*r*math.cos(a),-246+72*r*math.sin(a)+1.5*math.sin(t*5+i)))
        poly(c,pts,D,7)
        with P(c,20,-268,1,look):
            circ(c,-34,2,17,S,5); circ(c,0,-12,55,F,7)
            j=9*abs(math.sin(t*14))*talk
            if face in('shock','grin') or talk: poly(c,[(20,22),(112,32),(104,56+j),(30,50+j)],S,6)
            if face=='grin': rrect(c,44,28,64,16,5,'#fff6e0',4)
            poly(c,[(14,-26),(46,-28),(118,2),(126,22),(112,36),(16,32)],'#5f4a47',7)
            stroke(c,[(56,-12),(108,8)],'#7c6460',9); circ(c,118,10,5,INK); 
            if face not in('shock','grin') and not talk: stroke(c,[(54,24),(104,28)],INK,5)
            up=-10 if face in('shock','grin') else 0
            circ(c,24,-16,17,'#f3d9a0',5); circ(c,28,-15,8,INK); circ(c,31,-18,3,'#fff')
            for q,z in((22,INK),(12,D)): stroke(c,[(2,-38+up),(28,-42+up),(50,-32+up*.5)],z,q)
            if cap: 
                c.new_path(); c.move_to(-56,-40); c.curve_to(-60,-100,40,-104,46,-46); c.close_path(); fill(c,cap,1,7)
                rrect(c,-58,-54,108,20,8,'#1c1a2a',5); rrect(c,40,-50,50,14,7,'#1c1a2a',5); circ(c,8,-68,10,'#f2b632',4)
        arm(18,-226,hands[0],(62,-104-8*s*walk),F)
        if badge: 
            with P(c,24,-168,1,.06): rrect(c,-36,-24,72,48,8,'#f2b632',5); text(c,badge,0,14,34,INK)
def lever(c,x,y,a,col,L=330):
    """Signal lever pivoting at x,y. Returns the handle position."""
    hx,hy=x+L*math.sin(a),y-L*math.cos(a); mx,my=lerp(x,hx,.72),lerp(y,hy,.72)
    stroke(c,[(x,y),(hx,hy)],INK,34); stroke(c,[(x,y),(mx,my)],col,21); stroke(c,[(mx,my),(hx,hy)],'#dfe3e0',21)
    return hx,hy
def frame_box(c,x,y,w,col='#3b4a57'):
    rrect(c,x,y,w,90,12,col,9); rrect(c,x+16,y+16,w-32,14,6,'#1f2a33')
def track(c,y,off,k=1):
    for i in range(-1,14):
        q=(i*96*k-off)%(96*13*k)-96; rrect(c,q,y,52*k,22*k,4,'#6b4a35',4)
    c.rectangle(0,y-10*k,W,13*k); fill(c,'#39424a'); c.rectangle(0,y-10*k,W,4*k); fill(c,'#aab6bb')
def steam(c,x,y,t,n=7,d=-1,k=1):
    for i in range(n):
        q=(t*.8+i/n)%1; circ(c,x+d*q*330*k+12*math.sin(i*2),y-q*170*k,(24+62*q)*k,'#fdf7ea',a=.85*(1-q))
def loco(c,x,y,k,t,flip=1,speed=1,whistle=0):
    """Generic small steam engine; x,y is the rail under its middle; faces right."""
    a=t*8*speed; j=2*math.sin(t*30)*speed
    with P(c,x,y,k,0,flip):
        steam(c,165,-330,t,7,-1)
        if whistle:
            for i in range(4): q=(t*3+i/4)%1; circ(c,-10+8*math.sin(i*4),-300-q*130,12+26*q,'#ffffff',a=1-q)
        with P(c,0,j):
            rrect(c,142,-330,46,120,6,'#2a2f36',8); poly(c,[(128,-330),(202,-330),(190,-304),(140,-304)],'#2a2f36',8)
            rrect(c,-110,-232,330,120,34,'#2f6b4f',9)
            for xx in(-20,70,160): c.rectangle(xx,-228,10,112); fill(c,'#f2b632')
            rrect(c,200,-226,34,108,14,'#2a2f36',8); circ(c,30,-240,30,'#f2b632',7); rrect(c,-20,-288,16,60,5,'#f2b632',5)
            rrect(c,-238,-330,140,222,8,'#2f6b4f',9); rrect(c,-262,-352,186,30,10,'#8e2f28',8); rrect(c,-212,-296,82,82,8,'#f7e0a8',7)
            rrect(c,-250,-122,500,34,8,'#8e2f28',8); poly(c,[(236,-90),(306,-12),(236,-12)],'#8e2f28',7); circ(c,244,-176,20,'#ffe9a8',6)
        ps=[]
        for wx,r in((-160,62),(-20,62),(120,62)):
            circ(c,wx,-r,r,INK); circ(c,wx,-r,r-13,'#a8432f')
            for i in range(6): b=a+i*1.047; stroke(c,[(wx,-r),(wx+42*math.cos(b),-r+42*math.sin(b))],INK,7)
            circ(c,wx,-r,13,'#f2b632',4); ps.append((wx+30*math.cos(a),-r+30*math.sin(a)))
        stroke(c,[ps[0],ps[2]],INK,20); stroke(c,[ps[0],ps[2]],'#cfd6d6',10); circ(c,212,-32,32,INK); circ(c,212,-32,18,'#a8432f')
def carriage(c,x,y,k,t,who=None,col='#8e2f28'):
    with P(c,x,y+2*math.sin(t*26+x*.01),k):
        for wx in(-190,190): circ(c,wx,-34,34,INK); circ(c,wx,-34,18,'#a8432f')
        rrect(c,-270,-330,540,280,14,col,9); rrect(c,-290,-356,580,36,14,'#4a3530',8); c.rectangle(-266,-130,532,12); fill(c,'#f2b632')
        for i,wx in enumerate((-180,0,180)):
            rrect(c,wx-66,-292,132,140,12,'#f7e0a8',8)
            if who:
                c.save(); c.rectangle(wx-60,-286,120,128); c.clip(); who(i,wx); c.restore()
def semaphore(c,x,y,k,a):
    """Railway signal: a=0 arm level (stop), a=.8 arm down (clear)."""
    with P(c,x,y,k):
        rrect(c,-14,-620,28,620,4,'#fff3d6',7); rrect(c,-14,-90,28,90,2,'#39424a',7); poly(c,[(-20,-618),(0,-664),(20,-618)],'#39424a',6)
        with P(c,0,-560,1,a): rrect(c,-24,-28,220,56,6,'#cf3a2b',8); c.rectangle(142,-24,20,48); fill(c,'#fff3d6'); circ(c,-38,0,22,'#4fa36b' if a>.4 else '#ffcf4a',6)
def trolley(c,x,y,k,roll):
    with P(c,x,y,k):
        for wx in(-120,120):
            circ(c,wx,-34,34,INK); circ(c,wx,-34,22,'#8b979c')
            for i in range(4): b=roll+i*1.571; stroke(c,[(wx,-34),(wx+20*math.cos(b),-34+20*math.sin(b))],INK,6)
        rrect(c,-190,-92,380,34,8,'#b5793f',8); stroke(c,[(-176,-92),(-206,-215)],INK,22); stroke(c,[(-176,-92),(-206,-215)],'#b5793f',11)
def aloe(c,x,y,k,sway=0):
    with P(c,x,y,k,sway):
        stroke(c,[(0,0),(0,-150)],INK,40); stroke(c,[(0,0),(0,-150)],'#8a6a48',26)
        for i in range(9):
            a=-1.45+i*.3625; poly(c,[(-14,-140),(120*math.sin(a),-150-110*math.cos(a)),(14,-140)],'#5f8f78',6)
        for d in(-1,0,1): poly(c,[(d*16-9,-215),(d*36,-330),(d*16+9,-215)],'#e2562f',5)
def ox(c,x,y,k,ph,col='#9c5a34'):
    b=-abs(math.sin(ph))*6
    with P(c,x,y+b,k):
        for lx,d in((-120,1),(-82,-1),(84,-1),(122,1)):
            a=.3*math.sin(ph)*d
            for w,z in((42,INK),(29,col)): stroke(c,[(lx,-120),(lx+100*math.sin(a),-14)],z,w)
        stroke(c,[(-160,-230),(-196,-120+10*math.sin(ph))],INK,14)
        rrect(c,-168,-262,336,162,60,col,8); oval(c,-50,-190,56,38,'#f0dfc0'); oval(c,130,-272,54,38,col,8)
        for d in(0,1):
            c.new_path(); c.move_to(196+d*22,-300); c.curve_to(176+d*22,-370,230+d*40,-400,262+d*44,-408); c.set_source_rgba(*rgb(INK)); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgba(*rgb('#f4ead0')); c.set_line_width(17); c.stroke()
        with P(c,205,-262,1,.35): rrect(c,-52,-50,128,92,36,col,8); rrect(c,46,-40,52,80,24,'#e3bd98',7); circ(c,80,-14,6,INK); circ(c,12,-18,8,INK); oval(c,-44,-34,34,14,col,6)
def bowler(c,x,y,k,col='#2a2f36'):
    with P(c,x,y,k): c.new_path(); c.arc(0,0,48,math.pi,0); c.close_path(); fill(c,col,1,7); rrect(c,-70,-8,140,18,9,col,6)

# --- 1783 balloon + French village props (added for 2026-12-25) ---
def globe(c,x,y,r,t=0,limp=0,holes=0,monster=0,rot=0,cols=('#d9503f','#fbeecb'),wob=1):
    """Striped silk gas balloon. limp 0..1 = how deflated; monster 0..1 = how big its imagined face is."""
    with P(c,x,y,1,rot):
        n=60; rr=random.Random(5); no=[rr.uniform(-1,1) for _ in range(n)]; pts=[]
        for i in range(n):
            a=i/n*6.283; q=1+.02*wob*math.sin(3*a+t*6)+limp*(.07*math.sin(5*a+t*4)+.05*no[i]); px,py=r*q*math.cos(a),r*q*math.sin(a)
            py=py*(1-.42*limp); py=min(py,r*(1-.55*limp)); px*=1+.16*limp; pts.append((px,py))
        def path(): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
        path(); c.set_source_rgba(*rgb(INK)); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        c.save(); path(); c.clip(); c.set_source_rgba(*rgb(cols[0])); c.paint()
        for i,f in enumerate((1.0,.76,.5,.2)):
            oval(c,14*limp*math.sin(t*3+i),0,r*1.25*f,r*1.3,cols[(i+1)%2])
        oval(c,-r*.42,-r*.42,r*.16,r*.3,'#ffffff',a=.35); oval(c,0,r*1.15,r*1.4,r*.5,INK,a=.16)
        c.restore()
        for i in range(holes):
            a=i*2.4+.4; d=r*(.25+.45*((i*37)%10)/10); hx,hy=d*math.cos(a),d*math.sin(a)*(1-.5*limp); s=r*.11
            poly(c,[(hx-s,hy),(hx-s*.3,hy-s*.35),(hx,hy-s),(hx+s*.35,hy-s*.3),(hx+s,hy+s*.1),(hx+s*.3,hy+s*.4),(hx-s*.1,hy+s)],INK)
        if monster>0:
            for d in(-1,1):
                with P(c,d*r*.36,-r*.2*(1-.4*limp),monster):
                    circ(c,0,0,r*.2,'#fff7d8',8); circ(c,r*.05*math.sin(t*5),r*.03,r*.08,INK); stroke(c,[(-d*r*.2,-r*.17),(d*r*.2,-r*.33)],INK,16)
            with P(c,0,r*.2,monster):
                w=r*.52; h=r*(.2+.05*math.sin(t*12)); oval(c,0,0,w,h,'#4a1420',9)
                c.save(); c.scale(w,h); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip()
                for i in range(7):
                    q=-w+i*w*2/7; poly(c,[(q,-h),(q+w*2/7,-h),(q+w/7,-h*.15)],'#ffffff'); poly(c,[(q,h),(q+w*2/7,h),(q+w/7,h*.2)],'#ffffff')
                c.restore()
def pitchfork(c,x,y,r,k=1):
    """Held at x,y; points along r (0 = up)."""
    with P(c,x,y,k,r):
        for w,q in((24,INK),(13,'#a8713f')): stroke(c,[(0,210),(0,-190)],q,w)
        for w,q in((20,INK),(9,'#b9c2c6')):
            stroke(c,[(-46,-270),(-42,-200),(0,-185),(42,-200),(46,-270)],q,w); stroke(c,[(0,-185),(0,-290)],q,w)
def tricorn(c,x,y,k=1,col='#2c2a3d',trim='#f2b632'):
    with P(c,x,y,k):
        c.new_path(); c.arc(0,-8,46,math.pi,0); c.close_path(); fill(c,col,1,7)
        c.new_path(); c.move_to(-88,-34); c.curve_to(-50,6,50,6,92,-30); c.curve_to(60,34,-56,36,-88,-34); fill(c,col,1,7); stroke(c,[(-60,2),(0,17),(64,3)],trim,6)
def villager(c,x,y,k=1,ph=0,pose='stand',hat='straw',skirt=None,tool=None,ta=.3,flip=1,face='shock',arms=None,wig=None,**kw):
    """18th century person. hat: straw/tricorn/bonnet/None. tool: 'fork' held in the front hand at angle ta."""
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A; ar=arms or ((.5,1.3),(.7,1.7))
    hd=dict(skin='#e8b48a',shirt='#f7f0dc',shorts='#6a4a36',hair='#4a2f1f'); hd.update(kw)
    with P(c,x,y,k,0,flip):
        a,b=ar[1]; hx,hy=62*math.sin(a)+58*math.sin(b),-333+bob+62*math.cos(a)+58*math.cos(b)
        if tool=='fork': pitchfork(c,hx,hy,ta)
        if wig: 
            for i in range(3): circ(c,-44-4*i,-425+bob+i*30,24-3*i,wig,6)
        person(c,0,0,1,ph,pose,face=face,arms=ar,**hd)
        if skirt: 
            s=12*math.sin(ph); poly(c,[(-42,-228+bob),(42,-228+bob),(86+s,-44),(-84+s,-44)],skirt,8); poly(c,[(0,-224+bob),(40,-224+bob),(62+s,-80),(4+s,-80)],'#fff3d6',5)
        hy2=-417+bob
        if hat=='straw': 
            c.new_path(); c.arc(8,hy2-28,46,math.pi,0); c.close_path(); fill(c,'#e8c468',1,7); oval(c,8,hy2-26,92,15,'#e8c468',7); stroke(c,[(-32,hy2-40),(48,hy2-40)],'#a8432f',8)
        elif hat=='tricorn': tricorn(c,8,hy2-30)
        elif hat=='bonnet':
            c.new_path(); c.arc(-4,hy2-10,64,2.5,5.6); c.close_path(); fill(c,'#fffaf0',1,7)
def cottage(c,x,y,k,wall='#f3dfb8',roof='#c98d45',smoke=None):
    with P(c,x,y,k):
        if smoke is not None:
            for i in range(4): q=(smoke*.35+i/4)%1; circ(c,86+30*q*math.sin(i+smoke),-330-q*150,14+26*q,'#fff6e0',a=.7*(1-q))
        rrect(c,66,-330,40,110,4,'#9a6a4a',7); rrect(c,-140,-170,280,170,4,wall,8)
        poly(c,[(-180,-155),(-96,-300),(96,-300),(180,-155)],roof,8)
        for i in range(5): stroke(c,[(-104+i*52,-180),(-84+i*42,-280)],'#a06a2c',6)
        rrect(c,-30,-110,60,110,6,'#6a4a36',7); rrect(c,-112,-120,54,50,4,'#8fc3cf',6); rrect(c,60,-120,54,50,4,'#8fc3cf',6)
def church(c,x,y,k,wall='#e6d3b4',roof='#5f6f8a'):
    with P(c,x,y,k):
        rrect(c,-40,-210,270,210,4,wall,8); poly(c,[(-50,-200),(-20,-300),(210,-300),(245,-200)],roof,8)
        for i in range(3): rrect(c,60+i*56,-150,30,80,15,'#8fc3cf',5)
        rrect(c,-120,-370,110,370,4,wall,8); poly(c,[(-134,-365),(-65,-590),(4,-365)],roof,8); circ(c,-65,-290,30,'#fff6e0',6); rrect(c,-90,-80,50,80,20,'#6a4a36',6)
def haystack(c,x,y,k):
    with P(c,x,y,k):
        c.new_path(); c.move_to(-130,0); c.curve_to(-150,-150,-60,-230,0,-240); c.curve_to(60,-230,150,-150,130,0); c.close_path(); fill(c,'#e3b54e',1,8)
        for i in range(8): stroke(c,[(-90+i*25,-30-(i*47)%110),(-78+i*25,-60-(i*47)%110)],'#b8862f',6)
def horse(c,x,y,k,ph,col='#8a5a3a',run=1):
    """Cartoon horse facing right. Returns nothing; tail root is about (-165,-255) in its own units."""
    b=-abs(math.sin(ph))*26*run
    def leg(lx,q,z):
        a=.8*run*math.sin(q); e=a-.9*run*max(0,math.cos(q)); kx,ky=lx+82*math.sin(a),-165+82*math.cos(a); fx,fy=kx+84*math.sin(e),ky+80*math.cos(e)
        for w,o in((40,INK),(27,z)): stroke(c,[(lx,-175),(kx,ky),(fx,fy)],o,w)
        circ(c,fx,fy,17,'#2f2320',5)
    with P(c,x,y+b*k,k,.04*math.sin(ph)*run):
        leg(-110,ph+2.6,'#6f452b'); leg(112,ph+3.6,'#6f452b')
        for w,o in((44,INK),(30,'#3a2417')):
            c.new_path(); c.move_to(-160,-255); c.curve_to(-220,-280,-260,-230+20*math.sin(ph),-270,-170+24*math.sin(ph)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(o)); c.set_line_width(w); c.stroke()
        poly(c,[(70,-270),(170,-440),(236,-400),(168,-190)],col,8); rrect(c,-172,-292,344,140,66,col,8); poly(c,[(84,-262),(172,-420),(222,-390),(156,-200)],col)
        leg(-128,ph,col); leg(130,ph+1,col)
        for i in range(6): circ(c,68+i*19,-292-i*30,25,'#3a2417',5)
        with P(c,205,-430,1,.55): rrect(c,-46,-44,170,84,34,col,8); rrect(c,72,-36,54,70,24,'#d9b08a',6); circ(c,20,-12,12,'#fff',5); circ(c,24,-12,6,INK); circ(c,108,-10,5,INK); poly(c,[(-34,-36),(-28,-92),(4,-44)],col,7)

# --- rats + old Hanoi props (added for 2026-12-26) ---
def rat(c,x,y,k=1,ph=0,tail=1,run=1,face='ok',flip=1,r=0,col='#8f8796',t=0,ghost=0):
    """Cartoon rat facing right, origin on the ground under its middle, about 330 wide. tail=0 gives a tiny plaster-wrapped stump; ghost draws a dashed missing tail. face: ok/grin/shock/out."""
    D,PK='#6d6576','#f0a9a4'; b=-abs(math.sin(ph))*16*run
    def curve(col_,w,dash=None):
        c.new_path(); c.move_to(-122,-66); c.curve_to(-200,-40,-215,-150+16*math.sin(t*6),-290,-118+22*math.sin(t*6+1)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if dash: c.set_dash(dash)
        c.set_source_rgba(*rgb(col_)); c.set_line_width(w); c.stroke(); c.set_dash([])
    with P(c,x,y+b*k,k,r,flip):
        if tail: curve(INK,27); curve(PK,14)
        else:
            if ghost: curve('#fff6e0',12,[4,28])
            stroke(c,[(-118,-68),(-146,-74)],INK,36); stroke(c,[(-118,-68),(-146,-74)],'#fff6e0',22)
        def leg(lx,q,z):
            a=.75*run*math.sin(q); fx,fy=lx+44*math.sin(a),-8-14*run*max(0,math.cos(q))-b
            stroke(c,[(lx,-46),(fx,fy)],INK,30); stroke(c,[(lx,-46),(fx,fy)],z,17); rrect(c,fx-10,fy-9,36,17,8,PK,5)
        leg(-62,ph+2.4,D); leg(66,ph+3.4,D)
        c.new_path(); c.move_to(-128,-60); c.curve_to(-140,-160,-20,-190,60,-150); c.curve_to(110,-150,170,-110,196,-74); c.curve_to(190,-44,130,-34,90,-32); c.line_to(-80,-28); c.curve_to(-110,-28,-126,-40,-128,-60); c.close_path(); fill(c,col,1,8)
        oval(c,-10,-46,72,16,'#c9c2cc'); circ(c,58,-158,35,D,7); circ(c,60,-156,20,PK)
        leg(-86,ph,col); leg(86,ph+1,col)
        circ(c,196,-74,13,PK,5)
        for q in(-.35,0,.35): stroke(c,[(160,-66),(160-62*math.cos(q),-60+62*math.sin(q))],INK,4)
        if face=='out': stroke(c,[(108,-122),(130,-100)],INK,7); stroke(c,[(130,-122),(108,-100)],INK,7)
        else:
            z=20 if face=='shock' else 15; circ(c,120,-108,z,'#ffffff',5); circ(c,126,-107,7,INK)
        if face=='grin': poly(c,[(128,-58),(180,-60),(150,-38)],'#7a2636',5); rrect(c,158,-60,14,15,2,'#fff',3)
        elif face=='shock': oval(c,158,-48,10,13,INK)
def cone_hat(c,x,y,k=1):
    """Woven conical leaf hat, sits with its rim at y."""
    with P(c,x,y,k):
        poly(c,[(-96,6),(0,-86),(96,6)],'#ecd49a',8)
        for q in(.36,.68): stroke(c,[(-92*q,-80+82*q),(92*q,-80+82*q)],'#c9a45c',5)
        oval(c,0,8,96,11,'#d9ba78',6)
def hanoian(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=None,**kw):
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A
    hd=dict(skin='#dba673',shirt='#7a4a3a',shorts='#3a3340',hair='#1f1a1e',trousers=True); hd.update(kw)
    with P(c,x,y,k,0,flip): person(c,0,0,1,ph,pose,face=face,arms=arms,**hd); cone_hat(c,8,-446+bob)
def official(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=None,helmet=True,**kw):
    """1900s colonial official: white suit, sun helmet, big moustache."""
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A
    hd=dict(skin='#f0c3a0',shirt='#f6f1e2',shorts='#e4dcc6',hair='#6b3f22',trousers=True,tache=True); hd.update(kw)
    with P(c,x,y,k,0,flip):
        person(c,0,0,1,ph,pose,face=face,arms=arms,**hd)
        for i in range(3): circ(c,22,-330+i*38+bob,6,'#c99a3a',3)
        if helmet:
            c.new_path(); c.arc(8,-444+bob,56,math.pi,0); c.close_path(); fill(c,'#fbf5e3',1,7); oval(c,10,-444+bob,88,14,'#fbf5e3',7); circ(c,8,-502+bob,9,'#c99a3a',4); stroke(c,[(-46,-456+bob),(62,-456+bob)],'#b0573a',9)
def villa(c,x,y,k,wall='#efc25a',shut='#3f7f72',roof='#b5533a'):
    """Old Hanoi French-style house front."""
    with P(c,x,y,k):
        rrect(c,-190,-420,380,420,4,wall,8); poly(c,[(-220,-412),(-150,-520),(150,-520),(220,-412)],roof,8); rrect(c,-200,-216,400,18,4,'#fff3d6',6)
        for yy in(-370,-170):
            for xx in(-120,0,120):
                if yy>-200 and xx==0: rrect(c,-38,-165,76,165,30,'#6a4030',7); continue
                rrect(c,xx-22,yy,44,100,20,'#fff3d6',6)
                for d in(-1,1): rrect(c,xx+d*34-13,yy+4,26,94,3,shut,5)
def palm(c,x,y,k,sway=0,leaf='#3f8a5a'):
    with P(c,x,y,k,sway):
        for w,q in((42,INK),(27,'#96704a')): c.new_path(); c.move_to(0,0); c.curve_to(26,-160,-20,-300,20,-430); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(q)); c.set_line_width(w); c.stroke()
        for i in range(8):
            a=-2.95+i*.4; ex,ey=20+230*math.cos(a),-430+150*math.sin(a)+70; mx,my=20+130*math.cos(a),-430+165*math.sin(a)-24
            c.new_path(); c.move_to(20,-430); c.curve_to(mx,my-22,mx,my-22,ex,ey); c.curve_to(mx,my+34,mx,my+34,20,-430); c.close_path(); fill(c,leaf,1,6)
def toilet(c,x,y,k):
    """Old porcelain toilet, bowl mouth centre about (0,-250). Draw a guest first, then toilet(front) over it."""
    with P(c,x,y,k):
        poly(c,[(-70,0),(-46,-110),(46,-110),(70,0)],'#fdfbf4',9); c.new_path(); c.move_to(-150,-245); c.curve_to(-140,-110,-70,-90,0,-90); c.curve_to(70,-90,140,-110,150,-245); c.close_path(); fill(c,'#fdfbf4',1,9)
        rrect(c,-168,-262,336,34,16,'#a8653a',8); stroke(c,[(-60,-170),(-30,-128)],'#a9c8d8',9)
def coin(c,x,y,r,ph=0):
    with P(c,x,y,1,0,max(.15,abs(math.cos(ph)))): circ(c,0,0,r,'#d98a3f',7); circ(c,0,0,r*.72,'#efa95c',4); text(c,'1c',0,r*.32,r*.85,INK)

# --- 1671 Tower of London heist props (added for 2026-12-27) ---
def crown(c,x,y,k=1,s=1,r=0,wob=0):
    """Royal crown, origin at the middle of its base, about 330 wide and 290 tall. s = how tall it still is (1 whole, .15 flat)."""
    with P(c,x,y,k,r):
        c.save(); w=1+.28*(1-s); c.transform(cairo.Matrix(w,0,wob*(1-s),s,0,0))
        c.new_path(); c.move_to(-118,-60); c.curve_to(-150,-230,-60,-225,0,-205); c.curve_to(60,-225,150,-230,118,-60); c.close_path(); fill(c,'#7a2f8f',1,9)
        for z,q in((INK,40),('#f2b632',24)):
            for d in(-1,1):
                c.new_path(); c.move_to(d*128,-60); c.curve_to(d*170,-250,d*50,-250,0,-215); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(z)); c.set_line_width(q); c.stroke()
            stroke(c,[(0,-60),(0,-215)],z,q)
        for d in(-1,1):
            for i in range(3): circ(c,d*(134-i*8),-108-i*34,9,'#fffaf0',4)
        circ(c,0,-232,27,'#f2b632',8); stroke(c,[(0,-262),(0,-306)],INK,28); stroke(c,[(-21,-285),(21,-285)],INK,28); stroke(c,[(0,-262),(0,-306)],'#f2b632',13); stroke(c,[(-21,-285),(21,-285)],'#f2b632',13)
        for xx in(-120,0,120): poly(c,[(xx-28,-52),(xx-34,-112),(xx-12,-100),(xx,-130),(xx+12,-100),(xx+34,-112),(xx+28,-52)],'#f2b632',7)
        rrect(c,-152,-64,304,64,14,'#f2b632',9)
        for i in range(5): circ(c,-112+i*56,-32,15,['#d43d4a','#3fa7c9'][i%2],5)
        c.restore()
def orb(c,x,y,r):
    with P(c,x,y,r/60):
        stroke(c,[(0,-60),(0,-122)],INK,26); stroke(c,[(-24,-96),(24,-96)],INK,26); stroke(c,[(0,-60),(0,-122)],'#f2b632',12); stroke(c,[(-24,-96),(24,-96)],'#f2b632',12)
        circ(c,0,0,60,'#f2b632',9); circ(c,-20,-20,13,'#fff1b8'); c.save(); c.new_path(); c.arc(0,0,56,0,7); c.clip(); rrect(c,-70,-10,140,20,2,'#fffaf0',5); c.restore()
        for i in(-34,0,34): circ(c,i,0,8,'#d43d4a',3)
def sceptre(c,x,y,k,r=0,gap=0):
    """Lies along x, about 640 long. gap opens a cut in the middle."""
    with P(c,x,y,k,r):
        for d in(-1,1):
            with P(c,d*gap/2,0,1,d*gap*.0022):
                stroke(c,[(d*8,0),(d*290,0)],INK,38); stroke(c,[(d*8,0),(d*290,0)],'#f2b632',22)
                for i in(90,190): stroke(c,[(d*i,-15),(d*i,15)],'#d43d4a',12)
                if d>0: poly(c,[(290,-44),(350,0),(290,44),(256,0)],'#bfe9f2',8); stroke(c,[(276,-20),(320,0)],'#ffffff',6); circ(c,378,0,20,'#7a2f8f',7)
                else: circ(c,-300,0,26,'#f2b632',8)
def hand_at(arms,k,x,y,flip=1,bob=0):
    a,b=arms; return x+flip*k*(62*math.sin(a)+58*math.sin(b)),y+k*(-333+bob+62*math.cos(a)+58*math.cos(b))
def mallet(c,x,y,k,r):
    """Held at x,y; the head is 150 away along r (0 = up)."""
    with P(c,x,y,k,r):
        for w,q in((28,INK),(16,'#a8713f')): stroke(c,[(0,30),(0,-120)],q,w)
        rrect(c,-68,-190,136,80,14,'#c98d55',8); stroke(c,[(-44,-184),(-44,-116)],'#8a5a35',7); stroke(c,[(44,-184),(44,-116)],'#8a5a35',7)
def widehat(c,x,y,k=1,col='#241f33',band='#5a4a6a'):
    with P(c,x,y,k,-.05): rrect(c,-46,-78,92,86,20,col,7); c.rectangle(-44,-22,88,18); fill(c,band); oval(c,0,4,104,17,col,7)
def curls(c,x,y,col,n=6,step=30,r=30,t=0):
    for i in range(n): circ(c,x-14*math.sin(i*.8)+3*math.sin(t*4+i),y+i*step,r,col,6)
    for i in range(n): circ(c,x-14*math.sin(i*.8)+3*math.sin(t*4+i),y+i*step,r-7,col)
def rogue(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.4,.9)),coat='#2c2740',cloak='#5b2436',hat=True,bands=True,robe=True,t=0,hair='#5a2f1c',tache=True,skin='#e8b48a',breech='#2c2740'):
    """1670s man facing right: long coat or cassock, cloak behind, wide hat. bands = the white collar of a clergyman."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A; sw=14*math.sin(ph)+5*math.sin(t*3)
    with P(c,x,y,k,0,flip):
        if cloak: 
            tail=-120-(120 if pose=='run' else 0); poly(c,[(-20,-352+bob),(36,-350+bob),(44,-60),(tail,-50+sw),(-66,-240+bob)],cloak,8)
        curls(c,-38,-418+bob,hair,4,26,24,t)
        person(c,0,0,1,ph,pose,face=face,arms=arms,skin=skin,shirt=coat,shorts=breech,hair=hair,tache=tache,trousers=True)
        if robe:
            poly(c,[(-44,-238+bob),(44,-238+bob),(66+sw,-34),(-64+sw,-34)],coat,8); stroke(c,[(6,-226+bob),(8+sw*.7,-44)],'#4a4266',5)
            a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,24,coat,tipcol=skin)
        if bands: 
            for d in(0,20): rrect(c,-4+d,-362+bob,20,52,4,'#fffaf0',5)
        if hat: widehat(c,6,-452+bob)
def warder(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=((.3,.6),(.6,1.6)),pike=None,t=0,hair='#8a5a35'):
    """Tower guard: red tunic, flat black hat, optional halberd at angle pike."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A
    with P(c,x,y,k,0,flip):
        if pike is not None:
            hx,hy=hand_at(arms[1],1,0,0,bob=bob)
            with P(c,hx,hy,1,pike):
                stroke(c,[(0,260),(0,-260)],INK,22); stroke(c,[(0,260),(0,-260)],'#a8713f',11); poly(c,[(-10,-250),(0,-340),(10,-250)],'#cdd6da',7); poly(c,[(4,-250),(62,-272),(62,-196),(4,-214)],'#cdd6da',7)
        person(c,0,0,1,ph,pose,face=face,arms=arms,shirt='#c4372f',shorts='#8f2430',hair=hair,tache=True,trousers=True)
        poly(c,[(-44,-240+bob),(44,-240+bob),(62,-150+bob),(-60,-150+bob)],'#c4372f',7); stroke(c,[(-52,-168+bob),(54,-168+bob)],'#f2b632',9); stroke(c,[(-40,-226+bob),(40,-226+bob)],'#241f33',14)
        for i in range(5): circ(c,-24+i*13,-354+bob,12,'#fffaf0',4)
        rrect(c,-40,-506+bob,94,50,12,'#241f33',7); oval(c,8,-456+bob,82,13,'#241f33',6)
def king(c,x,y,k=1,flip=1,face='ok',arms=((.3,.6),(.6,1.6)),t=0,small=1):
    """A generic 17th century king: huge dark wig, thin moustache, red robe with white fur."""
    with P(c,x,y,k,0,flip):
        poly(c,[(-40,-350),(40,-350),(96,-10),(-130,-10)],'#a82a3f',9)
        person(c,0,0,1,0,'stand',face=face,arms=arms,shirt='#e8c15a',shorts='#3f4f8a',hair='#221a22',tache=True,trousers=True,sleeve='#a82a3f')
        poly(c,[(-46,-240),(44,-240),(58,-120),(-60,-120)],'#e8c15a',7); poly(c,[(-62,-352),(-22,-360),(-34,-10),(-134,-10)],'#a82a3f',8)
        for i in range(9): oval(c,-32-i*1.5,-335+i*38,17,21,'#fffaf0',4); circ(c,-32-i*1.5,-332+i*38,4,INK)
        curls(c,-44,-430,'#221a22',7,28,34,t); curls(c,-16,-466,'#221a22',2,16,34,t); circ(c,20,-478,30,'#221a22',6); circ(c,-4,-474,30,'#221a22')
        rrect(c,-4,-362,30,50,8,'#fffaf0',5)
        if small: crown(c,8,-486,.36)
def stonewall(c,col,joint,gy=1180,seed=2):
    c.set_source_rgba(*rgb(col)); c.paint(); r=random.Random(seed)
    for j in range(int(gy//92)+1):
        for i in range(-1,7):
            if r.random()<.42: rrect(c,i*210+(j%2)*105+6,j*92+6,198,80,12,joint,a=.55)
def torch(c,x,y,t,k=1):
    with P(c,x,y,k):
        for r,a in((230,.1),(150,.14)): circ(c,0,-60,r+8*math.sin(t*13),'#ffc45a',a=a)
        poly(c,[(-22,-10),(22,-10),(9,110),(-9,110)],'#6b4a35',7); f=10*math.sin(t*17+x)
        poly(c,[(-34,-14),(-30,-70),(f-4,-140),(30,-66),(34,-14)],'#f07a2a',6); poly(c,[(-16,-16),(-12,-50),(f*.6,-90),(16,-46),(16,-16)],'#ffe07a')
def fortress(c,x,y,k,wall='#e9dcc0',shade='#bfae95',t=0):
    """Square old keep with four turrets, origin at bottom middle."""
    with P(c,x,y,k):
        for d in(-1,1): rrect(c,d*300-70 ,-560,140,560,6,wall,9); 
        rrect(c,-290,-470,580,470,4,wall,9)
        for i in range(9): rrect(c,-286+i*66,-508,40,44,4,wall,7)
        for d in(-1,1):
            c.new_path(); c.move_to(d*300-76,-556); c.curve_to(d*300-70,-650,d*300-20,-650,d*300,-700); c.curve_to(d*300+20,-650,d*300+70,-650,d*300+76,-556); c.close_path(); fill(c,'#4f6a86',1,8)
            stroke(c,[(d*300,-700),(d*300,-770)],INK,9); w=8*math.sin(t*6+d); poly(c,[(d*300,-770),(d*300+66,-752+w),(d*300,-732)],'#d43d4a',5)
            for yy in(-480,-330,-180): rrect(c,d*300-17,yy,34,66,16,'#3a3148',5)
        for yy in(-400,-250):
            for xx in(-165,-55,55,165): rrect(c,xx-20,yy,40,80,19,'#3a3148',5)
        c.new_path(); c.arc(0,-90,58,math.pi,0); c.line_to(58,0); c.line_to(-58,0); c.close_path(); fill(c,'#6b4a35',1,8)

# --- Mali + medieval Cairo props (added for 2026-12-28) ---
def dinar(c,x,y,r,ph=0,rot=0):
    with P(c,x,y,1,rot,max(.18,abs(math.cos(ph)))): circ(c,0,0,r,'#e8a321',max(4,r*.14)); circ(c,0,0,r*.72,'#ffd45a',max(2,r*.06)); poly(c,[(0,-r*.42),(r*.36,0),(0,r*.42),(-r*.36,0)],'#e8a321',max(2,r*.05)); arcline(c,0,0,r*.84,3.4,4.4,'#fff3c0',max(2,r*.09))
def goldpile(c,x,y,w,h,t=0,seed=5):
    """Heap of coins, bottom middle at x,y."""
    c.new_path(); c.move_to(x-w/2,y); c.curve_to(x-w*.3,y-h*.25,x-w*.2,y-h,x,y-h); c.curve_to(x+w*.2,y-h,x+w*.3,y-h*.25,x+w/2,y); c.close_path(); fill(c,'#e8a321',1,10)
    r=random.Random(seed); pts=[]
    for i in range(int(w*h/2600)):
        u=r.uniform(-1,1); top=h*(1-abs(u))**.75*.93; pts.append((y-r.random()*top,x+u*w*.43))
    for yy,xx in sorted(pts): oval(c,xx,yy-8,30,17,'#ffd45a',5); oval(c,xx-6,yy-12,12,5,'#fff0b0')
    for i in range(4):
        q=(t*.8+i/4)%1; a=xx=x+(r.uniform(-.3,.3))*w; b=y-h*r.uniform(.2,.6); s=34*math.sin(math.pi*q)
        poly(c,[(a,b-s),(a+s*.22,b-s*.22),(a+s,b),(a+s*.22,b+s*.22),(a,b+s),(a-s*.22,b+s*.22),(a-s,b),(a-s*.22,b-s*.22)],'#fffbe0')
def sack(c,x,y,k=1,r=0,full=1,col='#c98d55'):
    """Tied sack standing on x,y with gold showing at the neck; full 0 = limp and empty."""
    with P(c,x,y,k,r):
        w=lerp(46,82,full); h=lerp(60,150,full)
        if full>.3: [circ(c,d,-h-24,17,'#ffd45a',5) for d in(-24,0,24)]
        c.new_path(); c.move_to(-w*.5,0); c.curve_to(-w*1.35,-h*.35,-w*.9,-h*.9,-30,-h); c.line_to(-40,-h-24); c.line_to(40,-h-24); c.line_to(30,-h); c.curve_to(w*.9,-h*.9,w*1.35,-h*.35,w*.5,0); c.close_path(); fill(c,col,1,8)
        stroke(c,[(-32,-h),(32,-h)],'#7a4a2c',11); stroke(c,[(-w*.45,-h*.3),(-w*.3,-h*.62)],'#a86f3f',7)
def camel(c,x,y,k,ph,col='#d9a25e',load=1,rug='#c4372f',walk=1,face='ok'):
    """Facing right, about 520 long. load 1 = full gold sacks, 0 = limp empty ones."""
    b=-abs(math.sin(ph))*10*walk; dk='#b07c40'
    def leg(lx,q,z):
        a=.42*walk*math.sin(q); e=a-.5*walk*max(0,math.cos(q)); kx,ky=lx+115*math.sin(a),-210+115*math.cos(a); fx,fy=kx+100*math.sin(e),ky+92*math.cos(e)
        for w,o in((36,INK),(23,z)): stroke(c,[(lx,-215),(kx,ky),(fx,fy)],o,w)
        circ(c,kx,ky,17,z); oval(c,fx+6,fy+4,24,13,dk,5)
    with P(c,x,y+b*k,k,.02*math.sin(ph)*walk):
        leg(-105,ph+math.pi,dk); leg(105,ph+math.pi+.6,dk)
        stroke(c,[(-165,-290),(-196,-190+12*math.sin(ph))],INK,18); stroke(c,[(-165,-290),(-196,-190+12*math.sin(ph))],dk,8)
        for w,o in((74,INK),(58,col)):
            c.new_path(); c.move_to(130,-270); c.curve_to(250,-190,240,-340,262,-440); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(o)); c.set_line_width(w); c.stroke()
        c.new_path(); c.move_to(-170,-270); c.curve_to(-180,-350,-90,-350,-70,-380); c.curve_to(-50,-450,40,-450,60,-380); c.curve_to(90,-345,170,-350,170,-270); c.curve_to(150,-190,-150,-190,-170,-270); c.close_path(); fill(c,col,1,9)
        leg(-125,ph,col); leg(125,ph+.6,col)
        with P(c,268,-462,1,.12+.05*math.sin(ph)):
            poly(c,[(-34,-28),(-44,-64),(-10,-42)],col,6); rrect(c,-46,-42,150,66,32,col,8); rrect(c,46,-26,66,56,24,'#ecc78d',6); circ(c,96,-8,5,INK)
            if face=='sad': stroke(c,[(2,-14),(26,-8)],INK,7); arcline(c,82,26,12,3.5,5.9,INK,5)
            else: circ(c,14,-14,9,INK); arcline(c,76,6,16,.3,2.2,INK,5)
        poly(c,[(-92,-392),(82,-392),(112,-235),(-122,-235)],rug,8); stroke(c,[(-112,-255),(102,-255)],'#ffd45a',10); [stroke(c,[(-105+i*34,-232),(-105+i*34,-208)],'#ffd45a',7) for i in range(7)]
        sack(c,-46,-250,.92,.04*math.sin(ph),load); sack(c,48,-250,.92,.04*math.sin(ph+1),load)
def robed(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.4,.9)),skin='#e0ab7a',robe='#4f8f8a',trim='#fff3d6',head='turban',hcol='#fff3d6',beard='#3a2417',lap=False,long=0):
    """14th century figure in a long robe. head: turban / crown / cap. lap = sitting cross-legged on x,y. long = extra beard."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A; sw=14*math.sin(ph)*(A>0); lt=lambda:None
    with P(c,x,y+(150*k if lap else 0),k,0,flip):
        a,b=arms[0]; limb(c,0,-333+bob,a,62,b,58,38,robe,tipcol=skin)
        c.save()
        if lap: c.rectangle(-400,-900,800,740); c.clip()
        person(c,0,0,1,ph,pose,face=face,arms=((0,0),arms[1]),skin=skin,shirt=robe,shorts=robe,hair=beard,trousers=True); c.restore()
        if lap:
            oval(c,0,-178,150,48,robe,8); stroke(c,[(-110,-172),(110,-172)],trim,9); poly(c,[(-44,-352),(44,-352),(70,-190),(-70,-190)],robe,8)
        else:
            poly(c,[(-42,-354+bob),(42,-354+bob),(84+sw,-30),(-82+sw,-30)],robe,8); stroke(c,[(-74+sw,-46),(76+sw,-46)],trim,13)
        stroke(c,[(10,-345+bob),(14+sw*.6,-200 if lap else -60)],trim,11)
        hx,hy=8,-417+bob
        if face in('ok','smile'): circ(c,hx+27,hy-6,14,'#ffffff',4); circ(c,hx+31,hy-6,6.5,INK)
        arcline(c,hx,hy,47,.5,2.1,beard,17); poly(c,[(hx+2,hy+44),(hx+40,hy+34),(hx+24,hy+66+long),(hx+10,hy+62+long)],beard)
        if head=='turban':
            for i,(a_,b_,r_) in enumerate(((-30,-36,30),(28,-40,28),(0,-56,36))): circ(c,hx+a_,hy+b_,r_,hcol,7)
            for a_,b_,r_ in((-30,-36,26),(28,-40,24),(0,-56,32)): circ(c,hx+a_,hy+b_,r_,hcol)
            stroke(c,[(hx-48,hy-30),(hx+4,hy-52),(hx+48,hy-30)],trim if trim!=hcol else '#d9b98a',6)
        elif head=='crown':
            rrect(c,hx-52,hy-60,106,38,12,'#fffaf0',7); poly(c,[(hx-50,hy-52),(hx-60,hy-112),(hx-28,hy-82),(hx,hy-124),(hx+28,hy-82),(hx+60,hy-112),(hx+50,hy-52)],'#f2b632',7); circ(c,hx,hy-70,9,'#d43d4a',4); [circ(c,hx+d*60,hy-114,8,'#ffd45a',4) for d in(-1,1)]; circ(c,hx,hy-126,9,'#ffd45a',4)
        else: c.new_path(); c.arc(hx,hy-26,50,math.pi,0); c.close_path(); fill(c,hcol,1,7); stroke(c,[(hx-46,hy-30),(hx+46,hy-30)],trim,9)
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,38,robe,tipcol=skin)
def cairo_city(c,y,off=0,wall='#f0cf96',shade='#d9ac6c',dome='#3fa39a'):
    """Low sandy skyline with domes and towers; scrolls and wraps with off."""
    r=random.Random(8)
    for i in range(9):
        x=(i*190-off)%1710-260; h=r.uniform(170,330); w=200; kind=i%3
        if kind==1: rrect(c,x+70,y-h-250,56,h+250,6,wall,7); rrect(c,x+56,y-h-190,84,24,6,shade,6); c.new_path(); c.arc(x+98,y-h-250,30,math.pi,0); c.close_path(); fill(c,dome,1,7)
        rrect(c,x,y-h,w,h+20,6,wall if i%2 else '#e8bd80',8)
        if kind==0: c.new_path(); c.move_to(x+20,y-h); c.curve_to(x+10,y-h-110,x+80,y-h-130,x+100,y-h-170); c.curve_to(x+120,y-h-130,x+190,y-h-110,x+180,y-h); c.close_path(); fill(c,dome,1,8)
        if kind==2: [rrect(c,x+8+j*48,y-h-30,34,36,4,wall,6) for j in range(4)]
        for j in range(2):
            c.new_path(); c.arc(x+58+j*84,y-h+80,20,math.pi,0); c.line_to(x+78+j*84,y-h+130); c.line_to(x+38+j*84,y-h+130); c.close_path(); fill(c,'#8a5a3a',1,6)
def dunes(c,y,off,cols=('#f2c078','#e5a559','#d48f45')):
    for i,q in enumerate(cols): hills(c,y+i*70,46-i*8,off*(.3+.3*i)+i*300,q,900-i*120)

# --- 1859 San Juan Island props (added for 2026-12-29) ---
def pig(c,x,y,k=1,ph=0,run=0,flip=1,r=0,face='ok',t=0,ghost=0,chew=0):
    """Dark boar facing right, origin on the ground under its middle, about 430 wide. ghost = pale, with wings and halo."""
    B,D,S,L=('#eef2ff','#c9d2ee','#ffd9e2','#ffffff') if ghost else('#5a4f60','#3f3646','#e79aa0','#7b6e82'); b=-abs(math.sin(ph))*18*run
    with P(c,x,y+b*k,k,r+.03*math.sin(ph)*run,flip):
        def leg(lx,q,z):
            a=.6*run*math.sin(q); stroke(c,[(lx,-80),(lx+74*math.sin(a),-14-b)],INK,46); stroke(c,[(lx,-80),(lx+74*math.sin(a),-14-b)],z,31); rrect(c,lx+74*math.sin(a)-18,-20-b,36,20,6,'#2b2230' if not ghost else D,4)
        for w,q in((18,INK),(8,S)):
            c.new_path(); c.move_to(-175,-170); c.curve_to(-250,-170,-250,-240,-210,-235+6*math.sin(t*9)); c.curve_to(-180,-228,-200,-180,-250,-205); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(q)); c.set_line_width(w); c.stroke()
        leg(-95,ph+2.6,D); leg(85,ph+3.6,D)
        oval(c,-10,-155,185,115,B,9); oval(c,-30,-205,110,42,L,a=.55); oval(c,-10,-75,120,24,D,a=.7)
        leg(-125,ph,B); leg(118,ph+1,B)
        if ghost:
            f=.35*math.sin(t*9)
            with P(c,-40,-230,1,-.5+f): [oval(c,-30-i*34,-30-i*12,54-i*8,28,'#ffffff',6) for i in(2,1,0)]
        with P(c,150,-185,1,.05*math.sin(t*12)*chew):
            circ(c,0,0,88,B,9); poly(c,[(-52,-62),(-78,-138),(2,-86)],D,8); poly(c,[(26,-82),(66,-140),(70,-52)],D,8)
            rrect(c,-10,40+8*chew*(1+math.sin(t*16)),74,30,14,D,6); rrect(c,26,-26,84,74,32,S,8); oval(c,86,8,9,14,'#8f4a58'); oval(c,58,8,9,14,'#8f4a58')
            if face=='shock': circ(c,6,-26,21,'#fff',5); circ(c,10,-24,7,INK); circ(c,54,-40,18,'#fff',5); circ(c,58,-38,6,INK)
            elif face=='happy': arcline(c,4,-18,17,3.4,6.0,INK,8); arcline(c,52,-34,14,3.4,6.0,INK,8)
            else: circ(c,6,-24,17,'#fff',4); circ(c,12,-22,8,INK); circ(c,54,-38,14,'#fff',4); circ(c,58,-36,7,INK)
            if ghost: c.save(); c.translate(-4,-168+5*math.sin(t*5)); c.scale(62,17); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*rgb(INK)); c.set_line_width(23); c.stroke_preserve(); c.set_source_rgba(*rgb('#ffd45a')); c.set_line_width(12); c.stroke()
def potato(c,x,y,k=1,r=0):
    with P(c,x,y,k,r):
        c.new_path(); c.move_to(-44,4); c.curve_to(-50,-40,0,-34,20,-32); c.curve_to(60,-28,54,32,14,32); c.curve_to(-10,34,-40,40,-44,4); c.close_path(); fill(c,'#d9a868',1,7)
        for a,b in((-18,-8),(10,8),(26,-12)): oval(c,a,b,5,3,'#8f6236')
def spudplant(c,x,y,k=1,sway=0,up=0):
    with P(c,x,y,k,sway):
        for i in range(7):
            a=-1.2+i*.4; ex,ey=110*math.sin(a),-105*math.cos(a)-10; stroke(c,[(0,0),(ex,ey)],INK,13); stroke(c,[(0,0),(ex,ey)],'#5f9a4a',6); oval(c,ex,ey,29,21,'#6fae55',6)
        for d in(-1,1): circ(c,d*24,-112,12,'#fff',5); circ(c,d*24,-112,4,'#ffd45a')
        oval(c,0,4,76,20,'#7a4a32',6)
def fir(c,x,y,k,col='#2f6b5a',sway=0):
    with P(c,x,y,k,sway):
        rrect(c,-16,-80,32,80,4,'#6b4a35',6)
        for i in range(4): w=150-i*30; yy=-60-i*95; poly(c,[(-w,yy),(0,yy-170),(w,yy)],col,7)
def firs(c,y,off,col,k=.8,seed=3,n=9):
    r=random.Random(seed)
    for i in range(n): fir(c,(i*170-off)%(170*n)-150,y+r.uniform(-6,14),k*r.uniform(.75,1.2),col)
def sea(c,y,t,col='#2f7f93',lt='#58a9b5'):
    c.rectangle(0,y,W,H-y); fill(c,col)
    for j in range(9):
        yy=y+34+j*62
        for i in range(-1,6): x=i*230+(j%2)*115+24*math.sin(t*1.8+j); arcline(c,x,yy,36,3.6,5.8,lt,8)
def flag(c,x,y,w,kind,t=0,pole=0,poleup=0):
    """Hoist at x, top at y; ripples. kind us / uk. pole = pole length below the top."""
    h=abs(w)*.6
    if pole: stroke(c,[(x,y-14-poleup),(x,y+pole)],INK,20); stroke(c,[(x,y-14-poleup),(x,y+pole)],'#d9b98a',10); circ(c,x,y-18-poleup,12,'#ffd45a',5)
    n=16
    def yo(u): return .055*abs(w)*math.sin(u*6.5-t*7)*min(1,u*3)
    def band(v0,v1,col,u0=0,u1=1,line=0):
        a=[(x+w*(u0+(u1-u0)*i/n),y+h*v0+yo(u0+(u1-u0)*i/n)) for i in range(n+1)]; b=[(x+w*(u0+(u1-u0)*i/n),y+h*v1+yo(u0+(u1-u0)*i/n)) for i in range(n+1)]; poly(c,a+b[::-1],col,line)
    def line(p,q,col,lw):
        stroke(c,[(x+w*lerp(p[0],q[0],i/n),y+h*lerp(p[1],q[1],i/n)+yo(lerp(p[0],q[0],i/n))) for i in range(n+1)],col,lw)
    band(0,1,'#ffffff',line=max(10,abs(w)*.045))
    if kind=='us':
        for i in range(0,13,2): band(i/13,(i+1)/13,'#c4372f')
        band(0,7/13,'#2c3f73',0,.42)
        for a in range(4):
            for b in range(3): u=.055+a*.1; circ(c,x+w*u,y+h*(.1+b*.17)+yo(u),max(2,abs(w)*.017),'#fff')
    else:
        band(0,1,'#2c3f73')
        for p,q in(((.05,.07),(.95,.93)),((.05,.93),(.95,.07))): line(p,q,'#ffffff',h*.17); line(p,q,'#c4372f',h*.06)
        band(.33,.67,'#fff'); band(0,1,'#fff',.4,.6); band(.4,.6,'#c4372f'); band(0,1,'#c4372f',.44,.56)
def warship(c,x,y,k,t=0,flip=1,seed=0,kind='uk'):
    """Three-masted steam warship, waterline middle at x,y, about 760 long."""
    with P(c,x,y+9*math.sin(t*2+seed)*k,k,.022*math.sin(t*1.7+seed),flip):
        for i,(mx,h) in enumerate(((-210,470),(0,560),(205,460))):
            stroke(c,[(mx,-120),(mx,-120-h)],INK,20); stroke(c,[(mx,-120),(mx,-120-h)],'#a8713f',10)
            for j in range(3):
                w=(120-j*24); y0=-190-j*h*.27; y1=y0-h*.235; b=16+6*math.sin(t*2+i+j)
                c.new_path(); c.move_to(mx-w,y0); c.curve_to(mx-w+b,(y0+y1)/2,mx-w+20,y1,mx-w+18,y1); c.line_to(mx+w-18,y1); c.curve_to(mx+w-18+b*2,(y0+y1)/2,mx+w+b,y0,mx+w,y0); c.curve_to(mx+w*.4,y0-26,mx-w*.4,y0-26,mx-w,y0); c.close_path(); fill(c,'#fff6e0',1,7)
        stroke(c,[(340,-130),(470,-215)],INK,18); stroke(c,[(340,-130),(470,-215)],'#a8713f',9)
        c.new_path(); c.move_to(-380,-170); c.line_to(-330,-120); c.line_to(345,-120); c.line_to(400,-150); c.curve_to(370,-60,330,0,300,20); c.line_to(-320,20); c.curve_to(-360,-30,-370,-90,-380,-170); c.close_path(); fill(c,'#2b2f3f',1,10)
        c.rectangle(-352,-92,690,46); fill(c,'#fff3d6')
        for i in range(9): rrect(c,-322+i*72,-88,38,38,4,INK); oval(c,-303+i*72,-69,12,12,'#6b7280')
    with P(c,x-flip*380*k,y-170*k+9*math.sin(t*2+seed)*k,k): flag(c,0,-210,150 if flip<0 else -150,kind,t,220)
def cannon(c,x,y,k,flip=1,a=-.18):
    with P(c,x,y,k,0,flip):
        poly(c,[(-190,0),(-30,-100),(20,-60),(-150,16)],'#8a5a3a',8)
        with P(c,-10,-100,1,a): poly(c,[(-110,-44),(170,-30),(170,30),(-110,44)],'#4a5160',9); rrect(c,160,-40,30,80,8,'#4a5160',8); circ(c,-122,0,20,'#4a5160',8); stroke(c,[(-70,-20),(130,-14)],'#8b95a5',8)
        circ(c,0,-62,62,'#8a5a3a',9); circ(c,0,-62,40,'#c98d55',7); [stroke(c,[(0,-62),(40*math.cos(i*1.047),-62+40*math.sin(i*1.047))],INK,8) for i in range(6)]; circ(c,0,-62,12,'#8a5a3a',5)
def musket(c,x,y,k,r=0):
    """Along +x, held at x,y."""
    with P(c,x,y,k,r):
        poly(c,[(-120,2),(-110,46),(-30,18),(-10,-8),(-40,-12)],'#8a5a3a',7); stroke(c,[(-30,0),(230,0)],INK,24); stroke(c,[(-30,0),(230,0)],'#8b95a5',10); stroke(c,[(-20,9),(140,9)],'#8a5a3a',10)
def trooper(c,x,y,k=1,side='us',ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.5,1.9)),gun=1,hair=None,tache=False):
    """1859 soldier: us = dark blue coat, light blue trousers; uk = red coat of the Royal Marines."""
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A; us=side=='us'; co,tr='#2f4a7f' if us else '#c4372f','#8fb4d9' if us else '#2b2f3f'
    with P(c,x,y,k,0,flip):
        if gun: hx,hy=hand_at(arms[1],1,0,0,bob=bob); musket(c,hx-14,hy-20,.95,-1.75)
        person(c,0,0,1,ph,pose,face=face,arms=arms,shirt=co,shorts=tr,hair=hair or('#6b3f22' if us else '#a8602f'),trousers=True,sleeve=co,tache=tache)
        poly(c,[(-44,-245+bob),(44,-245+bob),(56,-172+bob),(-54,-172+bob)],co,7); 
        if us: [circ(c,26,-338+i*32+bob,6,'#ffd45a',3) for i in range(4)]
        else: stroke(c,[(-34,-352+bob),(34,-250+bob)],'#fff',12); stroke(c,[(34,-352+bob),(-34,-250+bob)],'#fff',12)
        stroke(c,[(-40,-240+bob),(40,-240+bob)],'#fff' if not us else INK,12)
        if us: poly(c,[(-44,-440+bob),(-34,-500+bob),(44,-496+bob),(58,-440+bob)],'#2f4a7f',7); rrect(c,28,-452+bob,62,15,7,INK)
        else: rrect(c,-44,-524+bob,100,86,14,INK,7); rrect(c,28,-452+bob,56,14,7,INK); circ(c,16,-486+bob,14,'#ffd45a',4)
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,26,co,tipcol='#e8b48a')
def settler(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.4,.9))):
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A
    with P(c,x,y,k,0,flip):
        person(c,0,0,1,ph,pose,face=face,arms=arms,shirt='#e2a13a',shorts='#4f6a86',hair='#8a4a24',trousers=True); stroke(c,[(-22,-354+bob),(-22,-232+bob)],'#6b3f22',11); stroke(c,[(24,-354+bob),(24,-232+bob)],'#6b3f22',11)
        arcline(c,8,-417+bob,46,.4,2.1,'#8a4a24',20); widehat(c,8,-452+bob,1,'#c99a5a','#6b3f22'); a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,26,'#e2a13a',tipcol='#e8b48a')
def gent(c,x,y,k=1,flip=1,face='ok',arms=((.2,.4),(.4,.9)),coat='#4a3f6b'):
    with P(c,x,y,k,0,flip):
        poly(c,[(-44,-345),(20,-345),(30,-150),(-84,-110)],coat,8); person(c,0,0,1,0,'stand',face=face,arms=arms,shirt='#e8d9b0',shorts='#6b6470',hair='#4a3428',trousers=True,sleeve=coat,tache=True)
        poly(c,[(-46,-352),(-6,-352),(-14,-150),(-84,-120)],coat,7); rrect(c,-38,-560,92,112,8,'#2b2f3f',7); c.rectangle(-36,-478,88,18); fill(c,'#c4372f'); oval(c,8,-450,84,14,'#2b2f3f',6); poly(c,[(0,-352),(34,-372),(34,-332)],'#c4372f',5); a,b=arms[1]; limb(c,0,-333,a,62,b,58,26,coat,tipcol='#e8b48a')
def admiral(c,x,y,k=1,flip=1,face='ok',arms=((.2,.4),(.4,.9))):
    with P(c,x,y,k,0,flip):
        poly(c,[(-46,-345),(44,-345),(58,-130),(-80,-120)],'#26335c',8); person(c,0,0,1,0,'stand',face=face,arms=arms,shirt='#26335c',shorts='#f6f1e2',hair='#e6e2da',trousers=True,tache=True)
        poly(c,[(-44,-240),(44,-240),(56,-140),(-72,-130)],'#26335c',7); [circ(c,d,-330+i*36,7,'#ffd45a',3) for i in range(5) for d in(-2,28)]
        arcline(c,8,-417,46,.6,2.4,'#e6e2da',18)
        c.new_path(); c.move_to(-108,-440); c.curve_to(-70,-480,-40,-560,8,-560); c.curve_to(56,-560,86,-480,124,-440); c.curve_to(60,-466,-40,-466,-108,-440); c.close_path(); fill(c,'#1f2745',1,8); arcline(c,8,-400,116,4.05,5.35,'#ffd45a',9); circ(c,30,-506,15,'#c4372f',5)
        a,b=arms[1]; limb(c,0,-333,a,62,b,58,28,'#26335c',tipcol='#e8b48a'); [rrect(c,-54+d,-364,40,20,8,'#ffd45a',5) for d in(0,68)]
def emperor(c,x,y,k=1,flip=1,face='ok',arms=((.2,.4),(.4,.9))):
    """Generic 1870s German emperor: spiked helmet, big white side whiskers."""
    with P(c,x,y,k,0,flip):
        person(c,0,0,1,0,'stand',face=face,arms=arms,shirt='#34507a',shorts='#e4dcc6',hair='#f4f0e6',trousers=True); poly(c,[(-44,-240),(44,-240),(58,-140),(-60,-140)],'#34507a',7)
        [circ(c,30,-336+i*32,7,'#ffd45a',3) for i in range(4)]; stroke(c,[(-34,-350),(34,-246)],'#f28a2a',18)
        for a,b,r in((-26,-398,24),(-14,-374,24),(8,-362,20)): circ(c,a,b,r,'#f4f0e6',6)
        for a,b,r in((-26,-398,20),(-14,-374,20),(8,-362,16)): circ(c,a,b,r,'#f4f0e6')
        stroke(c,[(24,-398),(48,-402),(70,-392)],INK,24); stroke(c,[(24,-398),(48,-402),(70,-392)],'#f4f0e6',13)
        stroke(c,[(6,-500),(6,-566)],INK,24); stroke(c,[(6,-500),(6,-566)],'#ffd45a',11); c.new_path(); c.arc(6,-444,60,math.pi,0); c.close_path(); fill(c,'#23263a',1,8); rrect(c,44,-452,46,14,6,'#ffd45a',5); circ(c,40,-476,14,'#ffd45a',4)
        a,b=arms[1]; limb(c,0,-333,a,62,b,58,28,'#34507a',tipcol='#f0c3a0'); [rrect(c,-52+d,-364,40,20,8,'#ffd45a',5) for d in(0,64)]
def tent(c,x,y,k,col='#fff6e0'):
    with P(c,x,y,k): poly(c,[(-170,0),(0,-250),(170,0)],col,9); poly(c,[(-44,0),(0,-170),(44,0)],'#6b5a4a',7); stroke(c,[(0,-250),(0,-286)],INK,10)
def island(c,x,y,k,r=0):
    with P(c,x,y,k,r):
        c.new_path(); c.move_to(-120,-230); c.curve_to(-20,-330,90,-250,80,-170); c.curve_to(70,-90,170,-60,150,40); c.curve_to(130,120,260,170,240,250); c.curve_to(150,290,60,190,-20,200); c.curve_to(-130,190,-170,60,-150,-30); c.curve_to(-140,-110,-190,-150,-120,-230); c.close_path(); fill(c,'#7fb56a',1,10)

# --- Ming China + giraffe props (added for 2026-12-30) ---
def blob(c,pts,col,line=0):
    """Smooth closed shape through the midpoints of pts."""
    n=len(pts); m=lambda i:((pts[i%n][0]+pts[(i+1)%n][0])/2,(pts[i%n][1]+pts[(i+1)%n][1])/2)
    c.new_path(); c.move_to(*m(0))
    for i in range(1,n+1):
        a=m(i-1); b=pts[i%n]; e=m(i); c.curve_to(a[0]+(b[0]-a[0])*.67,a[1]+(b[1]-a[1])*.67,e[0]+(b[0]-e[0])*.67,e[1]+(b[1]-e[1])*.67,*e)
    c.close_path(); fill(c,col,1,line)
def giraffe(c,x,y,k=1,ph=0,walk=0,flip=1,hx=235,hy=-800,face='ok',t=0,chew=0,tilt=0,col='#f0c263',spot='#a85a28',tail=0,leaf=0,neck_only=False):
    """Facing right, origin on the ground under its middle. hx,hy = head position in its own units (default about 880 tall). face ok/smile/shock/sleep/proud."""
    b=-abs(math.sin(ph))*12*walk; dk='#d39d45'; hf='#5a3a26'
    def leg(lx,q,z):
        a=.36*walk*math.sin(q); e=a-.55*walk*max(0,math.cos(q)); kx,ky=lx+155*math.sin(a),-318+155*math.cos(a); fx,fy=kx+150*math.sin(e),ky+146*math.cos(e)-b
        for w,o in((44,INK),(30,z)): stroke(c,[(lx,-330),(kx,ky),(fx,fy)],o,w)
        circ(c,kx,ky,20,z); poly(c,[(fx-20,fy-10),(fx+20,fy-10),(fx+27,fy+18),(fx-20,fy+18)],hf,6)
    hx+=5*math.sin(t*2.2)+10*walk*math.sin(ph*2); hy+=6*math.sin(t*1.7)
    B=(110,-385); M=(150+(hx-235)*.25,(-385+hy)/2-10)
    def np(u): return ((1-u)**2*B[0]+2*u*(1-u)*M[0]+u*u*hx,(1-u)**2*B[1]+2*u*(1-u)*M[1]+u*u*hy)
    def edge(u,s):
        p,q=np(max(0,u-.02)),np(min(1,u+.02)); dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy) or 1; w=lerp(74,33,u**.7)*s; X,Y=np(u); return X-dy/L*w,Y+dx/L*w
    with P(c,x,y+b*k,k,0,flip):
        if not neck_only:
            leg(-112,ph+math.pi,dk); leg(118,ph+math.pi+.7,dk)
            tx,ty=-205-30*math.sin(tail+t*3),-240
            for w,o in((20,INK),(9,col)): stroke(c,[(-165,-400),(-198,-330),(tx,ty)],o,w)
            blob(c,[(tx-16,ty-14),(tx+16,ty-14),(tx+24,ty+44),(tx,ty+74),(tx-24,ty+44)],hf,6)
        L=[edge(i/14,-1) for i in range(15)]; R=[edge(i/14,1) for i in range(15)]; N=L+R[::-1]
        # mane then neck
        for i in range(1,14):
            q=edge(i/14,-1) if flip else 0; circ(c,q[0]-4,q[1],17,INK)
        for i in range(1,14): q=edge(i/14,-1); circ(c,q[0]-4,q[1],11,'#8a4a24')
        poly(c,N,col,9)
        body=[(-185,-440),(-60,-452),(60,-470),(175,-470),(205,-380),(165,-275),(0,-262),(-150,-268),(-205,-340)]
        if not neck_only: blob(c,body,col,9)
        r=random.Random(12)
        def sp(X,Y,s):
            m=6; a0=r.random()*6; poly(c,[(X+s*r.uniform(.8,1.1)*math.cos(a0+i*6.283/m),Y+s*r.uniform(.8,1.1)*math.sin(a0+i*6.283/m)) for i in range(m)],spot)
        c.save(); c.new_path(); c.move_to(*N[0]); [c.line_to(*p) for p in N[1:]]; c.close_path(); c.clip()
        c.new_path(); poly(c,[edge(.0,-1.4),edge(.0,1.4),edge(.09,1.4),edge(.09,-1.4)],col)
        for i in range(10):
            u=.1+i*.088; s=lerp(27,12,u)
            for q in ((-.62,.5) if i%2 else (-.05,.98)): X,Y=edge(u,q); sp(X,Y,s)
        c.restore()
        if not neck_only:
            for X,Y,s in((-150,-375,28),(-95,-420,24),(-90,-345,30),(-35,-390,30),(-25,-315,26),(30,-430,24),(35,-350,29),(95,-395,30),(95,-315,26),(150,-425,26),(155,-350,25),(-145,-310,20)): sp(X,Y,s)
            leg(-140,ph,col); leg(142,ph+.7,col); sp(-140,-296,17); sp(142,-296,17)
        with P(c,hx,hy,1,.16+tilt):
            up=0
            for d in(-1,1):  # horns
                for w,o in((26,INK),(13,col)): stroke(c,[(d*15-4,-32),(d*19-8,-82)],o,w)
                circ(c,d*19-8,-86,14,hf,5)
            for d in((-1,) if 1 else ()): poly(c,[(-22,-22),(-92,-46+5*math.sin(t*4)),(-78,-14),(-26,2)],col,7); poly(c,[(-34,-18),(-76,-34+5*math.sin(t*4)),(-68,-18)],'#e8a08a')
            j=(8*abs(math.sin(t*8)) if chew else 0)+(14 if face=='shock' else 0)
            rrect(c,34,18+j,92,26,13,'#e3b26a',6)
            blob(c,[(-44,-46),(30,-52),(92,-26),(150,-14),(156,34),(96,42),(24,44),(-46,46)],col,8)
            blob(c,[(88,-24),(140,-22),(158,4),(146,34),(94,38),(78,8)],'#f7dfae',0); oval(c,134,-4,6,4,INK)
            if leaf:
                stroke(c,[(120,28+j),(190,10+6*math.sin(t*9))],'#4f7a38',9); [oval(c,150+i*18,14-i*4+(-1)**i*13,16,9,'#6fa84f',4) for i in range(3)]
            if face in('ok','smile','shock'):
                R_=24 if face=='shock' else 20; circ(c,26,-14,R_,'#ffffff',6); circ(c,32,-13,8 if face=='shock' else 11,INK); circ(c,35,-17,4,'#ffffff')
                if face!='shock': [stroke(c,[(10+i*12,-33),(4+i*12,-46)],INK,5) for i in range(3)]
            else: arcline(c,26,-16,18,.2,2.9,INK,7); [stroke(c,[(14+i*12,0),(12+i*13,12)],INK,5) for i in range(3)]
            if face in('smile','proud') : arcline(c,104,4,28,.4,2.0,INK,6)
            elif face!='shock': arcline(c,112,2,28,.7,1.8,INK,5)
            oval(c,56,16,15,9,'#e88a6a',a=.55)
def cloudlet(c,x,y,k,col='#ffffff',lc=INK):
    """Curly cloud puff."""
    with P(c,x,y,k):
        for l in(9,0):
            for a,b,r in((-62,0,34),(-18,-20,42),(34,-12,38),(72,6,26)): circ(c,a,b,r+(0 if not l else 5),lc if l else col)
        for a,b,r in((-56,2,17),(-14,-14,22),(36,-6,18)): arcline(c,a,b,r,2.6,6.6,lc,6)
def qilin(c,x,y,k=1,ph=0,walk=0,flip=1,t=0,face='ok',col='#3fa58f',belly='#f6e3a8',flame='#e8603a'):
    """An invented unicorn-like beast: scaly deer body, ox tail, one horn, flames. About 560 tall, faces right."""
    b=-abs(math.sin(ph))*18*walk; dk='#2c7d70'
    def fl(X,Y,s,r):
        with P(c,X,Y,s,r+.16*math.sin(t*9+X)):
            blob(c,[(-22,8),(-34,-34),(-8,-60),(4,-112),(26,-52),(30,-20),(20,10)],flame,7); blob(c,[(-10,4),(-14,-26),(4,-60),(14,-24),(10,6)],'#ffd45a')
    def leg(lx,q,z,f=0):
        a=(.55*math.sin(q) if walk else 0)+f; e=a-.7*walk*max(0,math.cos(q)); kx,ky=lx+90*math.sin(a),-190+90*math.cos(a); fx,fy=kx+92*math.sin(e),ky+88*math.cos(e)
        for w,o in((44,INK),(30,z)): stroke(c,[(lx,-200),(kx,ky),(fx,fy)],o,w)
        fl(kx-16,ky+4,.42,-1.0); poly(c,[(fx-19,fy-10),(fx+19,fy-10),(fx+25,fy+16),(fx-19,fy+16)],'#f2b632',6)
    with P(c,x,y+b*k,k,.03*math.sin(ph)*walk,flip):
        w=18*math.sin(t*3.2)
        for q,z in((26,INK),(13,col)):
            c.new_path(); c.move_to(-140,-262); c.curve_to(-220,-330,-240,-240,-232,-190+w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(z)); c.set_line_width(q); c.stroke()
        fl(-230,-160+w,.75,2.9)
        leg(-86,ph+math.pi,dk); leg(100,ph+math.pi+.6,dk)
        for i in range(5): fl(-110+i*52,-292-i*4,.5,-.45)
        blob(c,[(-170,-290),(-40,-305),(90,-330),(180,-300),(170,-190),(60,-160),(-60,-168),(-165,-180)],col,9)
        c.save(); c.rectangle(-150,-296,300,118); c.clip()
        for j in range(4):
            for i in range(9): arcline(c,-140+i*34+(j%2)*17,-274+j*28,15,.3,2.8,dk,6)
        c.restore()
        for i in range(4): fl(112-i*4,-350-i*34,.55,-.75)
        poly(c,[(96,-300),(150,-450),(212,-430),(186,-260)],col,9); poly(c,[(158,-262),(188,-420),(206,-420),(186,-262)],belly)
        leg(-112,ph,col); leg(126,ph+.6,col)
        with P(c,190,-452,1,.06*math.sin(t*2.4)):
            for q,z in((34,INK),(19,'#f7e9c4')): c.new_path(); c.move_to(6,-46); c.curve_to(0,-90,14,-130,44,-158); c.set_source_rgba(*rgb(z)); c.set_line_width(q); c.stroke()
            poly(c,[(-34,-24),(-96,-52),(-78,-6),(-30,6)],col,7)
            rrect(c,36,16,78,28,14,belly,6); blob(c,[(-52,-52),(30,-62),(80,-34),(136,-36),(148,14),(108,34),(20,40),(-54,38)],col,8)
            circ(c,126,-18,7,INK); circ(c,34,-20,22,'#ffffff',6); circ(c,40,-19,11,INK); circ(c,44,-24,4,'#ffffff')
            for q,z in((18,INK),(8,flame)): stroke(c,[(12,-54),(36,-60),(62,-48)],z,q)
            for q,z in((15,INK),(6,'#ffd45a')): c.new_path(); c.move_to(128,10); c.curve_to(190,20,190,70+w,226,58+w); c.set_source_rgba(*rgb(z)); c.set_line_width(q); c.stroke()
            arcline(c,86,6,26,.4,2.2,INK,6)
def ming(c,x,y,k=1,kind='official',ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.4,.9)),robe='#b8302c',lap=False,skin='#efc39a',beard='#241812',long=0,bend=0):
    """15th century Chinese court figure. kind official (winged black hat, square badge) or emperor (yellow robe, tall black cap)."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A
    with P(c,x,y,k,bend,flip):
        trim='#f2b632' if kind=='emperor' else '#2a2440'; rb='#f0b62e' if kind=='emperor' else robe
        robed(c,0,0,1,ph,pose,1,face,arms,skin,rb,'#c4372f' if kind=='emperor' else trim,'cap','#1f1b2a',beard,lap,long)
        q=bob+(150 if lap else 0)
        with P(c,0,q):
            if kind=='emperor': circ(c,4,-265,33,'#c4372f',6); circ(c,4,-265,20,'#ffd45a',4)
            else: rrect(c,-28,-296,62,62,6,'#ffd9a0',6); circ(c,3,-265,17,'#3f8f9a',4)
            a,b=arms[1]; limb(c,0,-333,a,62,b,58,38,rb,tipcol=skin)
            hx,hy=8,-417
            if kind=='emperor':
                rrect(c,hx-44,hy-104,72,70,20,'#1f1b2a',7); rrect(c,hx-54,hy-52,108,28,9,'#1f1b2a',7); stroke(c,[(hx-46,hy-38),(hx+46,hy-38)],'#f2b632',8); circ(c,hx+4,hy-72,11,'#f2b632',4)
            else:
                w=5*math.sin(ph*2+x); 
                for d in(-1,1): poly(c,[(hx+d*44,hy-48),(hx+d*142,hy-62+w*d),(hx+d*142,hy-36+w*d),(hx+d*44,hy-30)],'#1f1b2a',6)
                rrect(c,hx-40,hy-98,66,60,18,'#1f1b2a',7); rrect(c,hx-53,hy-54,106,30,9,'#1f1b2a',7)
def palace(c,x,y,k,wall='#b5342c',roof='#eeb02e'):
    """Palace gate with two sweeping roofs, origin at bottom middle, about 1000 wide."""
    def rf(w,yy,h):
        c.new_path(); c.move_to(-w-50,yy-34); c.curve_to(-w+20,yy-6,-w*.7,yy-h*.7,-w*.62,yy-h); c.line_to(w*.62,yy-h); c.curve_to(w*.7,yy-h*.7,w-20,yy-6,w+50,yy-34); c.line_to(w+10,yy+26); c.line_to(-w-10,yy+26); c.close_path(); fill(c,roof,1,10)
        n=int(w/32)
        for i in range(-n+1,n): stroke(c,[(i*32*.66,yy-h+14),(i*32,yy+12)],'#c98a1e',7)
        rrect(c,-w*.66,yy-h-20,w*1.32,28,10,'#d99a22',8)
    with P(c,x,y,k):
        rrect(c,-500,-300,1000,300,4,wall,10); c.rectangle(-495,-44,990,40); fill(c,'#e8dcc4')
        for d in(-300,0,300): c.new_path(); c.arc(d,-150,72 if d else 88,math.pi,0); c.line_to(d+(72 if d else 88),0); c.line_to(d-(72 if d else 88),0); c.close_path(); fill(c,'#3a1a22',1,9)
        rf(440,-320,90); rrect(c,-330,-520,660,130,4,'#8f2430',9)
        for i in range(7): rrect(c,-318+i*102,-520,24,126,3,'#d9503f',6)
        c.rectangle(-330,-524,660,22); fill(c,'#2f7f86'); rf(400,-530,130)
def junk(c,x,y,k,t=0,flip=1,seed=0,sail='#c4472f',rider=None):
    """Big Chinese ocean ship with ribbed sails, waterline middle at x,y, about 900 wide. rider is drawn on deck."""
    with P(c,x,y+10*math.sin(t*2+seed)*k,k,.022*math.sin(t*1.6+seed),flip):
        for mx,h,w in((-250,520,120),(225,600,140)):
            stroke(c,[(mx,-120),(mx,-140-h)],INK,26); stroke(c,[(mx,-120),(mx,-140-h)],'#96704a',14)
            b=10*math.sin(t*2+mx); top,bot=-120-h,-210
            S=[(mx-w*.7,bot),(mx-w*.8,(top+bot)/2),(mx-w*.3,top),(mx+w*.5,top+50),(mx+w+b,(top+bot)/2),(mx+w*.95,bot)]; poly(c,S,sail,9)
            for j in range(1,6): u=j/6; yy=lerp(bot,top+40,u); stroke(c,[(mx-w*lerp(.72,.46,u*u),yy),(mx+lerp(w*.96,w*.55,u*u)+b*.6,yy-6)],'#8a2f22',8)
            poly(c,[(mx,-140-h),(mx-90,-125-h+8*math.sin(t*7)),(mx,-105-h)],'#ffd45a',6)
        if rider: rider(c)
        rrect(c,-440,-230,150,110,8,'#d98a3f',9); poly(c,[(-460,-225),(-430,-275),(-300,-275),(-275,-225)],'#2f7f86',8)
        c.new_path(); c.move_to(-470,-190); c.line_to(-430,-120); c.line_to(400,-120); c.line_to(480,-190); c.curve_to(460,-60,400,10,340,30); c.line_to(-370,30); c.curve_to(-430,-10,-460,-90,-470,-190); c.close_path(); fill(c,'#7a4528',1,11)
        stroke(c,[(-430,-84),(430,-84)],'#f2b632',14); stroke(c,[(-420,-40),(405,-40)],'#5b3320',8)
        circ(c,380,-104,24,'#ffffff',7); circ(c,386,-104,10,INK)
def acacia(c,x,y,k,sway=0,leaf='#6f8f3a'):
    with P(c,x,y,k,sway):
        for w,q in((40,INK),(24,'#7a5230')): stroke(c,[(0,0),(10,-210),(-90,-330)],q,w); stroke(c,[(10,-200),(110,-340)],q,w)
        for l in(8,0): [oval(c,a,b,rx+l,46+l,INK if l else leaf) for a,b,rx in((-110,-350,130),(110,-362,140),(0,-400,160))]
def throne(c,x,y,k):
    with P(c,x,y,k):
        rrect(c,-170,-520,340,470,30,'#c4372f',11); rrect(c,-135,-485,270,300,24,'#f2b632',8); rrect(c,-105,-455,210,250,20,'#c4372f',7)
        for d in(-1,1): rrect(c,d*190-24,-230,48,190,12,'#f2b632',9); circ(c,d*190,-244,30,'#f2b632',8); circ(c,d*150,-530,26,'#ffd45a',7)
        rrect(c,-230,-60,460,60,10,'#f2b632',10); rrect(c,-290,0,580,46,8,'#8f2430',9)

# --- 1940s spy props (added for 2026-12-31) ---
def fedora(c,x,y,k=1,col='#7a5a3a',band='#2b1d16'):
    with P(c,x,y,k,-.06):
        c.new_path(); c.move_to(-54,0); c.curve_to(-58,-70,-34,-92,-6,-74); c.curve_to(20,-94,56,-66,52,0); c.close_path(); fill(c,col,1,7); c.rectangle(-52,-24,103,20); fill(c,band); oval(c,2,2,92,14,col,7)
def spy(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.4,.9)),coat='#d8a94e',hat=True,glasses=False,beard=False,t=0):
    """Man in a belted trench coat and soft hat."""
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A; sw=12*math.sin(ph)*(A>0); sk='#e3b083'; dk='#a87a2c'
    with P(c,x,y,k,0,flip):
        a,b=arms[0]; limb(c,0,-333+bob,a,62,b,58,32,coat,tipcol=sk)
        person(c,0,0,1,ph,pose,face=face,arms=((0,0),(0,0)) if pose!='sit' else arms,skin=sk,shirt=coat,shorts='#3d4657',hair='#2a1a14',trousers=True,sleeve=coat)
        if pose=='sit': poly(c,[(-46,-352),(44,-352),(50,-185),(-50,-185)],coat,8)
        else: poly(c,[(-46,-354+bob),(44,-354+bob),(68+sw,-112),(-70+sw,-112)],coat,8)
        poly(c,[(-8,-356+bob),(38,-356+bob),(22,-300+bob)],'#fff3d6',5); poly(c,[(8,-352+bob),(24,-352+bob),(20,-296+bob)],'#a8322a',4)
        poly(c,[(-40,-362+bob),(-4,-358+bob),(16,-292+bob),(-30,-318+bob)],coat,6); poly(c,[(44,-362+bob),(34,-356+bob),(20,-292+bob),(50,-318+bob)],coat,6)
        stroke(c,[(-52,-236+bob),(54,-236+bob)],INK,24); stroke(c,[(-52,-236+bob),(54,-236+bob)],dk,13); rrect(c,8,-250+bob,28,28,4,'#ffd45a',5)
        if beard: poly(c,[(-34,-404+bob),(6,-388+bob),(58,-396+bob),(50,-358+bob),(16,-342+bob),(-22,-364+bob)],'#4a3428',6); stroke(c,[(30,-386+bob),(48,-388+bob)],'#e3b083',6)
        if glasses:
            for d in(16,54): circ(c,d,-424+bob,18,'#dff2f2',6); circ(c,d+4,-424+bob,6,INK)
            stroke(c,[(-2,-424+bob),(-40,-430+bob)],INK,6)
        if hat: fedora(c,8,-448+bob)
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,32,coat,tipcol=sk)
def ww2officer(c,x,y,k=1,side='de',flip=1,face='ok',arms=((.2,.4),(.4,.9)),ph=0,pose='stand'):
    """Generic 1940s officer, no emblems. de = grey green, uk = khaki with a moustache."""
    A={'run':.85,'walk':.42,'stand':0,'sit':0}[pose]; bob=-abs(math.cos(ph))*22*A
    de=side=='de'; co,dk,sk=('#76877c','#46554e','#f0c3a0') if de else ('#b98f4f','#7a5a2c','#eab491')
    with P(c,x,y,k,0,flip):
        a,b=arms[0]; limb(c,0,-333+bob,a,62,b,58,30,co,tipcol=sk)
        person(c,0,0,1,ph,pose,face=face,arms=((0,0),(0,0)),skin=sk,shirt=co,shorts=dk if de else co,hair='#c9a05a' if de else '#8a4a24',trousers=True,sleeve=co,tache=not de)
        poly(c,[(-46,-354+bob),(44,-354+bob),(56,-160+bob),(-58,-160+bob)],co,8); poly(c,[(2,-356+bob),(40,-356+bob),(24,-306+bob)],'#fff3d6',5); stroke(c,[(24,-350+bob),(24,-310+bob)],dk,9)
        for yy in(-290,-262,-206): circ(c,24,yy+bob,7,'#ffd45a',3)
        for d in(-30,): rrect(c,d-8,-300+bob,34,34,5,co,5)
        stroke(c,[(-50,-234+bob),(48,-234+bob)],INK,24); stroke(c,[(-50,-234+bob),(48,-234+bob)],'#5b3320',13)
        c.new_path(); c.move_to(-50,-444+bob); c.curve_to(-86,-500+bob,-50,-520+bob,10,-524+bob); c.curve_to(70,-520+bob,96,-490+bob,62,-444+bob); c.close_path(); fill(c,co,1,7)
        rrect(c,-50,-462+bob,112,26,6,dk if de else '#a8322a',6); poly(c,[(34,-440+bob),(98,-430+bob),(92,-418+bob),(40,-424+bob)],INK,4); circ(c,40,-484+bob,10,'#ffd45a',4)
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,30,co,tipcol=sk)
def ghostman(c,x,y,k=1,kind=0,col='#ffffff',t=0,a=.22):
    """Someone who does not exist: dashed outline, bust only, origin at chin."""
    with P(c,x,y+4*math.sin(t*4+kind),k):
        def go():
            c.set_source_rgba(*rgb(col,a)); c.fill_preserve(); c.set_source_rgba(*rgb(col)); c.set_dash([17,11],t*30); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke(); c.set_dash([])
        c.new_path(); c.move_to(-84,104); c.curve_to(-84,30,-50,6,0,6); c.curve_to(50,6,84,30,84,104); c.close_path(); go()
        c.new_path(); c.arc(0,-46,46,0,7); go(); q=kind%5
        c.new_path()
        if q==0: c.rectangle(-36,-140,72,52); go(); c.new_path(); c.rectangle(-62,-92,124,14); go()
        elif q==1: c.arc(0,-62,52,math.pi,0); c.line_to(76,-56); c.close_path(); go()
        elif q==2: c.move_to(-56,-10); c.curve_to(-80,-130,80,-130,56,-10); go()
        elif q==3: c.arc(0,-74,46,math.pi,0); c.close_path(); go(); c.new_path(); c.rectangle(-70,-80,140,12); go()
        else: c.arc(0,-108,22,0,7); go()
        text(c,'?',0,-24,58,col)
def ironcross(c,x,y,r,rib=1,ribcol=('#26262c','#fff3d6','#b0322a')):
    """Plain black cross with a silver edge; no emblem or date."""
    with P(c,x,y,r/100):
        if rib: rrect(c,-46,-250,92,150,4,ribcol[0],8); c.rectangle(-26,-246,52,142); fill(c,ribcol[1]); c.rectangle(-15,-246,30,142); fill(c,ribcol[2]); circ(c,0,-104,17,'#c9d0d6',7)
        def cr(q,w):
            p=[]
            for i in range(4):
                a=i*math.pi/2
                for u,v in((-w*.42,-w*.12-14),(-q*.62,-q),(q*.62,-q),(w*.42,-w*.12-14)): p.append((u*math.cos(a)-v*math.sin(a),u*math.sin(a)+v*math.cos(a)))
            return p
        poly(c,cr(100,62),'#d5dbe0',9); poly(c,cr(84,42),'#26262c')
        stroke(c,[(-34,-74),(20,-74)],'#5a5a66',7)
def britmedal(c,x,y,r,rib=1):
    """Silver cross with rounded arms on a rose ribbon with grey edges."""
    with P(c,x,y,r/100):
        if rib: rrect(c,-46,-250,92,150,4,'#9aa3ab',8); c.rectangle(-30,-246,60,142); fill(c,'#e0728a'); circ(c,0,-104,17,'#c9d0d6',7)
        for i in range(4):
            with P(c,0,0,1,i*math.pi/2):
                c.new_path(); c.move_to(-20,-16); c.curve_to(-30,-60,-62,-70,-48,-90); c.curve_to(-30,-100,-12,-86,0,-104); c.curve_to(12,-86,30,-100,48,-90); c.curve_to(62,-70,30,-60,20,-16); c.close_path(); fill(c,'#dfe5ea',1,8)
        circ(c,0,0,36,'#dfe5ea',8); circ(c,0,0,23,'#b9c2ca',5); stroke(c,[(-12,-8),(0,-14)],'#ffffff',7)
def halftrack(c,x,y,k,t=0,flip=1,run=0):
    """Generic grey tank."""
    with P(c,x,y+2*math.sin(t*30)*run,k,0,flip):
        stroke(c,[(60,-190),(250,-206)],INK,30); stroke(c,[(60,-190),(250,-206)],'#7f8b86',16)
        poly(c,[(-90,-150),(-70,-226),(60,-232),(100,-150)],'#7f8b86',9); poly(c,[(-190,-84),(-160,-152),(170,-152),(215,-84)],'#93a09a',9); rrect(c,-40,-252,62,24,8,'#7f8b86',7)
        rrect(c,-205,-92,425,92,46,'#46504c',9)
        for i in range(5): circ(c,-158+i*83,-44,30,'#7f8b86',7); circ(c,-158+i*83,-44,9,INK)

# --- ancient Rome props (added for 2027-01-01) ---
def laurel(c,x,y,k=1,col='#5f9a4a'):
    """Leaf wreath round a head of radius 55 centred on x,y, facing right."""
    with P(c,x,y,k,-.12):
        stroke(c,[(-54,-14),(0,-34),(52,-24)],INK,10)
        for i in range(7):
            q=i/6; px=lerp(-54,54,q); py=-14-22*math.sin(q*3.1); 
            for d in(-1,1):
                with P(c,px,py,1,.5*d+.3): oval(c,0,d*13,8,17,col if i%2 else '#7db35c',4)
def roman(c,x,y,k=1,ph=0,pose='stand',flip=1,face='ok',arms=((.2,.4),(.4,.9)),toga='#fbf3df',sash='#b8322e',skin='#dfa67a',hair='#3a2417',head=None,lean=0,beard=False):
    """Roman in tunic and draped toga. head: None / 'laurel' / 'veil' (a priest with the toga pulled over his head)."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A; sw=14*math.sin(ph)*(A>0)
    with P(c,x,y,k,lean,flip):
        a,b=arms[0]; limb(c,0,-333+bob,a,62,b,58,26,skin,tipcol=skin); stroke(c,[(0,-335+bob),(40*math.sin(a),-335+bob+40*math.cos(a))],INK,48); stroke(c,[(0,-335+bob),(40*math.sin(a),-335+bob+40*math.cos(a))],toga,36)
        if head=='veil': poly(c,[(-34,-474+bob),(-62,-430+bob),(-66,-340+bob),(-40,-300+bob),(20,-330+bob),(0,-470+bob)],toga,8)
        person(c,0,0,1,ph,pose,face=face,arms=((0,0),(0,0)),skin=skin,shirt=toga,shorts=toga,hair=hair)
        poly(c,[(-44,-354+bob),(44,-354+bob),(72+sw,-62),(-72+sw,-62)],toga,8); stroke(c,[(-62+sw,-78),(62+sw,-78)],sash,13)
        poly(c,[(-46,-356+bob),(-4,-358+bob),(66+sw*.6,-176),(30+sw*.6,-130),(-60,-250+bob)],toga,7); stroke(c,[(-16,-350+bob),(56+sw*.6,-176)],sash,13)
        for i in(0,1): stroke(c,[(-46+i*18,-280+i*26+bob),(14+i*10+sw*.5,-168+i*14)],'#cdbf9f',6)
        hx,hy=8,-417+bob
        if beard: arcline(c,hx,hy,46,.55,2.0,'#d8d2c4',18)
        if head=='laurel': laurel(c,hx,hy-15)
        elif head=='veil':
            c.new_path(); c.arc(hx-2,hy-4,60,2.3,5.6); c.curve_to(hx+20,hy-36,hx-22,hy-26,hx-42,hy+42); c.close_path(); fill(c,toga,1,7); arcline(c,hx-2,hy-4,50,3.0,5.3,sash,8)
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,26,skin,tipcol=skin); stroke(c,[(0,-335+bob),(40*math.sin(a),-335+bob+40*math.cos(a))],INK,48); stroke(c,[(0,-335+bob),(40*math.sin(a),-335+bob+40*math.cos(a))],toga,36)
def column(c,x,y,h,k=1,col='#f4e8cf',sh='#d3bf98'):
    with P(c,x,y,k):
        rrect(c,-44,-h,88,h,4,col,8)
        for i in(-20,2,24): stroke(c,[(i,-h+34),(i,-34)],sh,8)
        rrect(c,-62,-28,124,30,6,col,8); rrect(c,-62,-h-8,124,34,6,col,8)
def temple(c,x,y,k=1,roof='#c65f3f',col='#f4e8cf'):
    """Front of a Roman temple, base on y."""
    with P(c,x,y,k):
        for i in range(3): rrect(c,-340-i*26,-78+i*26,680+i*52,30,3,'#e4d3ae',7)
        rrect(c,-290,-420,580,344,0,'#8a5a4a',0); rrect(c,-60,-330,120,254,4,'#4a2c2a',7)
        for i in range(5): column(c,-270+i*135,-76,330,.95,col)
        rrect(c,-345,-448,690,56,4,col,8); poly(c,[(-370,-448),(0,-610),(370,-448)],roof,10); poly(c,[(-270,-464),(0,-580),(270,-464)],col,6); circ(c,0,-505,24,'#f2b632',6)
def tablet(c,x,y,w,h,s,size,k=1,r=0,bg='#f7eeda',fg='#9c2a2a',edge='#d8c59b',sub=None):
    """Carved marble tile with big letters."""
    with P(c,x,y,k,r):
        rrect(c,-w/2,-h/2,w,h,12,edge,9); rrect(c,-w/2+10,-h/2+8,w-20,h-24,8,bg)
        text(c,s,0,size*.37-(size*.3 if sub else 4),size,fg)
        if sub: text(c,sub,0,h/2-26,size*.5,INK)
def amphora(c,x,y,k=1,bulge=0,label='',lab2='',wob=0,col='#cf7a45'):
    """Big clay jar with an open neck at about y-470*k; bulge 0..1 swells it."""
    with P(c,x,y,k,wob):
        b=190+70*bulge
        for d in(-1,1): 
            for w,q in((40,INK),(24,col)):
                c.new_path(); c.move_to(d*84,-440); c.curve_to(d*(b+60),-450,d*(b+60),-330,d*(b-30),-300); c.set_source_rgba(*rgb(q)); c.set_line_width(w); c.stroke()
        c.new_path(); c.move_to(-90,-470); c.curve_to(-70,-400,-b,-400,-b,-240); c.curve_to(-b,-90,-90,-60,-80,0); c.line_to(80,0); c.curve_to(90,-60,b,-90,b,-240); c.curve_to(b,-400,70,-400,90,-470); c.close_path(); fill(c,col,1,11)
        rrect(c,-112,-496,224,40,14,col,10); stroke(c,[(-b+22,-330),(b-22,-330)],'#8a3f26',12); stroke(c,[(-b+30,-120),(b-30,-120)],'#8a3f26',12)
        if label: text(c,label,0,-180 if not lab2 else -214,120,'#fff3d6',outline=6)
        if lab2: text(c,lab2,0,-136,62,'#ffd45a',outline=5)
def wheat(c,x,y,k=1,sway=0,grow=1):
    """grow 0 = tiny green sprout, 1 = ripe ear."""
    with P(c,x,y,k,sway):
        if grow<.5:
            for d in(-1,1): poly(c,[(0,0),(d*34,-44),(d*10,-52)],'#6fae4a',6)
        else:
            stroke(c,[(0,0),(0,-190)],INK,14); stroke(c,[(0,0),(0,-190)],'#d9a531',7)
            for i in range(5): [oval(c,d*13,-150-i*24,10,17,'#f2c13f',5) for d in(-1,1)]

# --- 18th century chess machine props (added for 2027-01-02) ---
def chessman(c,x,y,k=1,kind='pawn',col='#fbeecb',r=0):
    """Chess piece standing on x,y, about 100 tall. kind: pawn/king/queen/knight/rook."""
    with P(c,x,y,k,r):
        if kind=='knight': poly(c,[(-22,-16),(-18,-50),(-36,-58),(-30,-78),(-4,-100),(6,-112),(14,-96),(28,-66),(24,-16)],col,7); circ(c,-6,-82,4,INK)
        elif kind=='rook': poly(c,[(-20,-16),(-16,-62),(-26,-70),(-26,-98),(-12,-98),(-12,-86),(-5,-86),(-5,-98),(8,-98),(8,-86),(14,-86),(14,-98),(26,-98),(26,-70),(16,-62),(20,-16)],col,7)
        else:
            h={'pawn':0,'queen':24,'king':30}[kind]; poly(c,[(-24,-16),(-10,-54-h),(10,-54-h),(24,-16)],col,7)
            if kind=='pawn': circ(c,0,-66,19,col,7)
            elif kind=='queen': poly(c,[(-16,-74),(-28,-116),(-10,-98),(0,-124),(10,-98),(28,-116),(16,-74)],col,7)
            else: rrect(c,-20,-106,40,26,8,col,7); rrect(c,-5,-136,10,32,2,col,6); rrect(c,-14,-128,28,10,2,col,6)
        rrect(c,-30,-20,60,20,8,col,7)
def cog(c,x,y,r,a,col='#e0a93a',n=10,hole='#4a2c1e'):
    with P(c,x,y,1,a):
        pts=[]
        for i in range(n):
            b=i*6.2832/n; w=6.2832/n
            for q,z in((0,.8),(.2,1),(.5,1),(.7,.8)): pts.append((r*z*math.cos(b+q*w),r*z*math.sin(b+q*w)))
        poly(c,pts,col,7)
        for i in range(4): b=i*1.571; circ(c,r*.45*math.cos(b),r*.45*math.sin(b),r*.15,hole,4)
        circ(c,0,0,r*.14,hole,4)
def candle(c,x,y,k,t,h=80):
    with P(c,x,y,k):
        circ(c,0,-h-26,92+6*math.sin(t*17),'#ffd98a',a=.22); circ(c,0,-h-26,52+4*math.sin(t*23),'#ffe9a8',a=.35)
        rrect(c,-40,-14,80,18,8,'#c98d35',6); rrect(c,-14,-h,28,h-10,5,'#fff6e0',6)
        s=5*math.sin(t*13); c.new_path(); c.move_to(s,-h-64); c.curve_to(26,-h-28,18,-h-6,0,-h-6); c.curve_to(-18,-h-6,-26,-h-28,s,-h-64); fill(c,'#ff9d2e',1,5); oval(c,0,-h-18,7,11,'#fff3b0')
def woodface(c,x,y,k=1,tilt=0,t=0,look=0,eyes='#ffffff',glow=0,brow=0,jaw=0,turban='#fbf1da',band='#c4372f'):
    """Carved wooden head seen from the front, with jointed jaw and glass eyes."""
    with P(c,x,y,k,tilt):
        rrect(c,-24,40,48,60,6,'#8f5a34',8)
        rrect(c,-66,-74,132,150,46,'#c98d55',9)
        for yy in(-8,26,54): arcline(c,-120,yy,70,-.25,.1,'#a86f3e',4)
        rrect(c,-34,34+jaw,68,40,10,'#b87b46',6); stroke(c,[(-34,10),(-34,40)],INK,5); stroke(c,[(34,10),(34,40)],INK,5)
        for d in(-1,1):
            if glow: circ(c,d*30,-18,34,'#ffe27a',a=.4*glow)
            circ(c,d*30,-18,19,eyes,6); circ(c,d*30+look*8,-17,8,INK); stroke(c,[(d*12,-44+brow*12),(d*50,-50-brow*6)],'#3a2417',11)
        poly(c,[(-9,-8),(9,-8),(14,18),(-14,18)],'#b87b46',5)
        c.new_path(); c.move_to(-2,24); c.curve_to(-20,18,-44,24,-54,10); c.curve_to(-44,40,-16,40,0,32); c.curve_to(16,40,44,40,54,10); c.curve_to(44,24,20,18,2,24); c.close_path(); fill(c,'#3a2417',1,4)
        poly(c,[(-10,-150),(-34,-214),(0,-240),(30,-210),(12,-150)],band,7); stroke(c,[(0,-156),(0,-218)],'#8f2430',5)
        for w,q in((9,INK),(0,turban)):
            for a,b,rx,ry,o in((0,-132,58,36,0),(-22,-104,66,34,-.28),(26,-96,66,34,.3),(0,-72,80,26,0)):
                with P(c,a,b,1,o): oval(c,0,0,rx,ry,turban,9 if w else 0)
        for x0,y0,x1,y1 in((-66,-66,40,-128),(-30,-58,66,-106),(-46,-116,10,-154),(20,-58,72,-78)):
            c.new_path(); c.move_to(x0,y0); c.curve_to(lerp(x0,x1,.3),y0-4,lerp(x0,x1,.7),y1+14,x1,y1); c.set_source_rgba(*rgb('#c9b48a')); c.set_line_width(7); c.stroke()
        circ(c,0,-142,15,'#3fa58f',6)
SETUP=[(-120,-388,'king','#3a2a3c'),(-50,-392,'knight','#3a2a3c'),(40,-390,'rook','#3a2a3c'),(-90,-352,'pawn','#fbeecb'),(10,-350,'queen','#fbeecb'),(110,-352,'pawn','#fbeecb')]
def chessbox(c,x,y,k=1,t=0,hand=None,hold=None,head=0,look=0,brow=0,glow=0,jaw=0,robe='#2f7f72',pieces=SETUP,doors=(0,0,0),inside=None,front=1,wood='#9a4f2c',hand2=None):
    """The chess-playing figure behind its cabinet; origin is the floor under the middle. Cabinet is x -310..310, top y -330.
    hand: local point for the moving hand. doors: 0..1 for each of three. inside(c): draws the interior (clipped). front 0 = front panel gone."""
    DK='#6b3420'
    with P(c,x,y,k):
        poly(c,[(-150,-350),(-128,-560),(-60,-620),(60,-620),(128,-560),(150,-350)],robe,9); poly(c,[(-26,-620),(26,-620),(40,-350),(-40,-350)],'#fbeecb',7)
        for i in range(4): circ(c,0,-580+i*50,9,'#f2b632',4)
        poly(c,[(-62,-618),(-24,-622),(-48,-350),(-104,-350)],'#f4ead0',7); poly(c,[(62,-618),(24,-622),(48,-350),(104,-350)],'#f4ead0',7)
        woodface(c,0,-700,1,head,t,look,glow=glow,brow=brow,jaw=jaw)
        poly(c,[(-235,-420),(235,-420),(335,-326),(-335,-326)],wood,9)
        n=8
        for i in range(n):
            for j in range(4):
                a0,a1=-180+i*45,-180+(i+1)*45; s0,s1=1+j*.0875,1+(j+1)*.0875; y0,y1=-414+j*20,-414+(j+1)*20
                poly(c,[(a0*s0,y0),(a1*s0,y0),(a1*s1,y1),(a0*s1,y1)],'#fbeecb' if (i+j)%2 else '#7a3d28')
        def arm(d,h):
            (ex,ey),(hx,hy)=reach(d*118,-560,h[0],h[1],130,140,-d)
            for w,q in((66,INK),(50,robe)): stroke(c,[(d*118,-560),(ex,ey),(lerp(ex,hx,.72),lerp(ey,hy,.72))],q,w)
            stroke(c,[(lerp(ex,hx,.66),lerp(ey,hy,.66)),(lerp(ex,hx,.84),lerp(ey,hy,.84))],INK,54); stroke(c,[(lerp(ex,hx,.66),lerp(ey,hy,.66)),(lerp(ex,hx,.84),lerp(ey,hy,.84))],'#f4ead0',40)
            circ(c,hx,hy,27,'#c98d55',7); [stroke(c,[(hx+q*13,hy+6),(hx+q*15,hy+30)],'#8f5a34',7) for q in(-1,0,1)]
        arm(-1,hand2 or (-205,-400))
        for a,b,z,q in pieces: chessman(c,a,b,.62,z,q)
        if hold and hand: chessman(c,hand[0],hand[1]+64,.72,*hold)
        arm(1,hand or (190,-400))
        rrect(c,-345,-332,690,34,8,wood,9)
        for d in(-1,1): circ(c,d*270,-2,22,'#c98d35',7)
        rrect(c,-310,-300,620,284,8,DK,9)
        if inside: c.save(); c.rectangle(-298,-288,596,262); c.clip(); inside(c); c.restore()
        if front:
            for i,(a,w) in enumerate(((-300,190),(-102,200),(106,194))):
                o=ease(doors[i]); ww=w*(1-.8*o); hx=a if i<2 else a+w
                if o<.03: rrect(c,a,-290,w,264,6,wood,7); rrect(c,a+22,-266,w-44,216,6,DK,5); circ(c,(a+w-16) if i<2 else a+16,-158,9,'#f2b632',5)
                else:
                    s=1 if i<2 else -1; e=-s*60*o; q=hx-s*ww*.55*o+s*ww*(1-o)
                    poly(c,[(hx,-290),(q,-290-30*o),(q,-26+30*o),(hx,-26)],wood,7)
def napoleon(c,x,y,k=1,flip=1,face='ok',arms=((.2,.4),(.4,.9)),ph=0,pose='stand',tilt=0,hatup=0):
    """Cartoon Napoleon: sideways two-pointed hat, dark green coat, white waistcoat."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A; G='#2b5a4a'
    with P(c,x,y,k,0,flip):
        poly(c,[(-48,-340+bob),(-6,-340+bob),(-20,-96+bob),(-92,-84+bob)],G,8)
        person(c,0,0,1,ph,pose,face=face,arms=arms,shirt='#fbf3df',shorts='#fbf3df',hair='#3a2417',trousers=True,skin='#f0c3a0')
        poly(c,[(-46,-356+bob),(4,-356+bob),(-10,-250+bob),(-16,-120+bob),(-78,-110+bob),(-52,-240+bob)],G,7); poly(c,[(0,-356+bob),(20,-352+bob),(-4,-286+bob)],'#c4372f',5)
        stroke(c,[(14,-349+bob),(-36,-246+bob)],'#c4372f',13)
        with P(c,6,-446+bob-hatup,1,tilt):
            c.new_path(); c.move_to(-122,26); c.curve_to(-90,-20,-50,-96,4,-96); c.curve_to(58,-96,98,-20,128,26); c.curve_to(60,0,-50,0,-122,26); c.close_path(); fill(c,'#25232f',1,8); circ(c,34,-44,16,'#c4372f',5); circ(c,34,-44,8,'#fbf3df'); circ(c,34,-44,3,'#3f6fa0')
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,28,G,tipcol='#f0c3a0'); rrect(c,-28,-366+bob,54,18,8,'#ffd45a',5)
def courtier(c,x,y,k=1,flip=1,face='ok',arms=((.2,.4),(.4,.9)),coat='#8a3f5c',ph=0,pose='stand',bald=False,glasses=False,hair='#f4f0e6',vest='#f2dca0'):
    """18th century gentleman: knee coat, powdered wig with a bow. bald+glasses = an older man with long grey hair."""
    A={'run':.85,'walk':.42,'stand':0}[pose]; bob=-abs(math.cos(ph))*22*A; sw=12*math.sin(ph)*(A>0)
    with P(c,x,y,k,0,flip):
        if bald: curls(c,-34,-420+bob,hair,4,26,24)
        else: circ(c,-52,-392+bob,20,hair,6); poly(c,[(-66,-376+bob),(-40,-372+bob),(-46,-310+bob),(-74,-314+bob)],hair,6); poly(c,[(-84,-386+bob),(-54,-372+bob),(-84,-356+bob)],INK)
        person(c,0,0,1,ph,pose,face=face,arms=arms,shirt=vest,shorts=coat,hair='#e8b48a' if bald else hair,trousers=False)
        poly(c,[(-46,-354+bob),(10,-354+bob),(-2,-250+bob),(28+sw,-120),(-76+sw,-112)],coat,7); [circ(c,0+i*4,-320+i*42+bob,6,'#f2b632',3) for i in range(5)]
        circ(c,24,-352+bob,14,'#fffaf0',5); circ(c,28,-334+bob,12,'#fffaf0',5)
        if not bald:
            for a,b,r in((-36,-442,28),(-4,-466,32),(32,-460,24)): circ(c,a,b+bob,r,hair,6)
            for a,b,r in((-36,-442,23),(-4,-466,27),(32,-460,19)): circ(c,a,b+bob,r,hair)
            for i in(0,1): rrect(c,-56,-426+i*26+bob,36,22,10,hair,5)
        else: arcline(c,8,-417+bob,48,2.6,4.1,hair,18)
        if glasses: 
            c.new_path(); c.arc(38,-423+bob,19,0,7); c.set_source_rgba(*rgb('#c98d35')); c.set_line_width(7); c.stroke(); stroke(c,[(18,-424+bob),(-4,-416+bob)],'#c98d35',6)
        a,b=arms[1]; limb(c,0,-333+bob,a,62,b,58,28,coat,tipcol='#e8b48a')
def empress(c,x,y,k=1,flip=1,t=0,face='smile',fan=0,gown='#3f6fa0'):
    """Generic 18th century empress in a very wide gown."""
    a=((.3,.8),(1.2,2.3+.25*math.sin(t*9)*fan)); sw=8*math.sin(t*3)
    with P(c,x,y,k,0,flip):
        person(c,0,0,1,0,'stand',face=face,arms=a,shirt=gown,shorts=gown,hair='#f4f0e6',skin='#f0c9a4')
        c.new_path(); c.move_to(-40,-246); c.curve_to(-170,-250,-200+sw,-120,-205+sw,-6); c.line_to(205+sw,-6); c.curve_to(200+sw,-120,170,-250,40,-246); c.close_path(); fill(c,gown,1,9)
        poly(c,[(-10,-244),(26,-244),(86+sw,-10),(-56+sw,-10)],'#fbeecb',6); [stroke(c,[(-26+sw*.5-i*9,-170+i*55),(36+sw*.5+i*12,-170+i*55)],'#f2b632',8) for i in range(3)]
        for i in range(5): circ(c,-26+i*15,-350,10,'#fffaf0',4)
        for p,q,r in((-36,-440,30),(34,-466,26),(0,-490,36),(-10,-526,28)): circ(c,p,q,r,'#f4f0e6',6)
        for p,q,r in((-36,-440,25),(34,-466,21),(0,-490,31),(-10,-526,23)): circ(c,p,q,r,'#f4f0e6')
        poly(c,[(-26,-540),(-32,-582),(-12,-562),(4,-592),(18,-562),(38,-580),(32,-540)],'#f2b632',6)
        u,v=a[1]; limb(c,0,-333,u,62,v,58,26,gown,tipcol='#f0c9a4')
        if fan:
            hx,hy=hand_at(a[1],1,0,0)
            with P(c,hx,hy,1,-.2+.2*math.sin(t*9)): 
                for i in range(6): b=-2.5+i*.36; poly(c,[(0,0),(95*math.cos(b),95*math.sin(b)),(95*math.cos(b+.36),95*math.sin(b+.36))],'#e98aa0' if i%2 else '#fbeecb',5)
def hall(c,wall,panel,trim,floor,fl2,gy=1200):
    """Palace room with tall wall panels and a checked floor."""
    c.set_source_rgba(*rgb(wall)); c.paint()
    for i in range(4):
        rrect(c,24+i*268,250,228,gy-340,14,panel,0)
        c.new_path(); c.rectangle(44+i*268,272,188,gy-384); c.set_source_rgba(*rgb(trim)); c.set_line_width(7); c.stroke()
    c.rectangle(0,gy-70,W,18); fill(c,trim); c.rectangle(0,gy,W,H-gy); fill(c,floor)
    for j in range(5):
        y0,y1=gy+j*j*26+j*40,gy+(j+1)**2*26+(j+1)*40; s0,s1=1+(y0-gy)/420,1+(y1-gy)/420
        for i in range(-6,6):
            if (i+j)%2: poly(c,[(540+i*120*s0,y0),(540+(i+1)*120*s0,y0),(540+(i+1)*120*s1,y1),(540+i*120*s1,y1)],fl2)
    c.rectangle(0,gy,W,10); fill(c,INK)
def schloss(c,x,y,k=1):
    """Long yellow baroque palace, base on y."""
    with P(c,x,y,k):
        for i in range(5): poly(c,[(-420+i*210-30,-420),(-420+i*210,-470),(-420+i*210+30,-420)],'#fff3d6',6)
        rrect(c,-560,-420,1120,420,4,'#f0c04e',10); rrect(c,-190,-500,380,500,4,'#f4cc66',10); poly(c,[(-210,-500),(0,-590),(210,-500)],'#fff3d6',9); rrect(c,-575,-432,1150,24,4,'#fff3d6',7)
        for j,yy in enumerate((-370,-230)):
            for i in range(11):
                if abs(i-5)<2 and j==1: continue
                xx=-520+i*104; rrect(c,xx-26,yy,52,90,4,'#3f7a5a',6); rrect(c,xx-13,yy+8,26,74,2,'#ffe9a8',0)
        for i in(-1,0,1): rrect(c,i*104-32,-150,64,150,26,'#6b3420',7)
        for i in range(4): rrect(c,-170+i*104+6,-490,18,490,2,'#fff3d6',5)
