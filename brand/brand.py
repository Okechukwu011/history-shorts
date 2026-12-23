import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art; from art import *
D=os.path.dirname(os.path.abspath(__file__))
def mascot(c,x,y,k,r=-.07):
    """A surprised old page with a bowler hat and a grand moustache. About 520 wide, 700 tall."""
    with P(c,x,y,k,r):
        pts=[(-230,-240),(230,-240),(230,190),(120,300),(-230,300)]
        poly(c,pts,'#fff3d6',20)
        poly(c,[(230,190),(120,300),(128,196)],'#d9b679',14)
        for yy,x1 in((205,60),(248,30)): stroke(c,[(-170,yy),(x1,yy)],'#d9b679',16)
        for ex,rr in((-92,60),(92,68)):
            circ(c,ex,-66,rr,'#ffffff',16); circ(c,ex+16,-58,rr*.42,INK); circ(c,ex+26,-72,rr*.13,'#ffffff')
        stroke(c,[(-150,-166),(-44,-158)],INK,22); stroke(c,[(44,-172),(150,-186)],INK,22)
        rrect(c,-14,47,28,42,8,INK)
        for d in(-1,1):
            c.new_path(); c.move_to(0,40); c.curve_to(d*40,-4,d*120,6,d*150,70); c.curve_to(d*166,100,d*206,92,d*204,46)
            c.curve_to(d*236,120,d*180,170,d*118,150); c.curve_to(d*60,134,d*30,110,0,84); c.close_path(); fill(c,INK)
        with P(c,14,-250,1.04,.09):
            c.new_path(); c.move_to(-165,0); c.curve_to(-175,-215,175,-215,165,0); c.close_path(); fill(c,'#2f5d62',1,18)
            poly(c,[(-165,-48),(165,-48),(166,0),(-166,0)],'#ffd23f',12); rrect(c,-245,-14,490,46,22,'#2f5d62',18)
def surf(w,h): art.W,art.H=w,h; s=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h); return s,cairo.Context(s)
s,c=surf(1024,1024); c.set_source_rgba(*rgb('#c9402f')); c.paint(); rays(c,512,540,.2,'#a8322a',1,12); mascot(c,510,580,1.03); s.write_to_png(D+'/logo.png')
q,d=surf(620,240)
d.set_source_rgba(*rgb('#0f0f0f')); d.paint()
for x,sz in((20,200),(260,98),(400,48),(490,28)):
    d.save(); d.arc(x+sz/2,120,sz/2,0,7); d.clip(); d.translate(x,120-sz/2); d.scale(sz/1024,sz/1024); d.set_source_surface(s); d.get_source().set_filter(cairo.FILTER_BEST); d.paint(); d.restore()
q.write_to_png('/tmp/logo_sizes.png')
s,c=surf(2560,1440); G=915
sky(c,'#f0a35a','#fbe3b0',G); rays(c,1280,760,.1,'#ffd98a',.35,18)
for x,y,k in((330,300,1.5),(2180,240,1.7),(1300,180,1.2),(130,600,.8),(2440,585,.8)): cloud(c,x,y,k)
hills(c,770,44,0,'#dca25f',900); hills(c,845,32,300,'#c08a48',700)
for x in(60,470,2090,2500): tree(c,x,G+4,.85)
ground(c,G,0,'#d8a766','#a87440')
r=random.Random(9)
for i in range(70): oval(c,r.uniform(0,2560),G+40+r.random()*480,r.uniform(10,40),r.uniform(3,8),'#a87440',a=.45)
dust(c,60,925,.3,6); car(c,235,925,.8,.35,[lambda:person(c,-95,-10,1.0,pose='sit',face='smile',wave=.1,num=31,shorts='#2f5d62',hair='#6b4327')])
for x,k,cl,ph in((2060,.66,'#4a3a33',.6),(2235,.74,'#7a5230',2.1)): dust(c,x-60,922,.4,3); dog(c,x,926,k,ph,cl)
person(c,2435,922,.8,.75,face='shock',lean=.18,skin='#6d4329',shirt='#e8b23a',shorts='#a8322a',hair='#1a100b',num=35)
mascot(c,850,752,.52)
text(c,'ODD PAGES',1450,704,186,'#ffd23f',outline=15,oc='#1c120d')
text(c,'OF HISTORY',1450,868,158,'#ffffff',outline=14,oc='#1c120d')
s.write_to_png(D+'/banner.png')
q,d=surf(1280,1000); d.set_source_rgba(*rgb('#0f0f0f')); d.paint()
d.save(); d.scale(.5,.5); d.set_source_surface(s); d.paint(); d.restore()
for (sx,sy,sw,sh,oy) in((0,508,2560,423,745),(507,508,1546,423,745)):
    pass
d.save(); d.translate(0,745); d.scale(.5,.5); d.rectangle(0,0,2560,423); d.clip(); d.set_source_surface(s,0,-508); d.paint(); d.restore()
d.rectangle(507/2,745,1546/2,211); d.set_source_rgba(1,0,1,1); d.set_line_width(2); d.stroke(); q.write_to_png('/tmp/banner_check.png')
