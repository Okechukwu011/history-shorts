from art import *
TITLE='The City That Paid for Rat Tails #shorts'
DESCRIPTION='''Hanoi, Vietnam, 1902: the French colonial government paid one cent for every rat tail. Soon there were rats with no tails, and then rat farms.

Series: Worst ideas in history.
Sources: Atlas Obscura; historian Michael G. Vann in World History Connected (University of Illinois Press) and Made in China Journal; Saigoneer. Kill counts are the official figures of the time.
Script, voice and animation made with AI.

#history #vietnam #shorts'''
TAGS=['history','hanoi','vietnam history','great hanoi rat massacre','1902','cobra effect','history facts','weird history']
SOURCES=['https://www.atlasobscura.com/articles/hanoi-rat-massacre-1902','https://worldhistoryconnected.press.uillinois.edu/15.2/vann_interview.html','https://madeinchinajournal.com/?p=21957','https://saigoneer.com/hanoi-heritage/23265-author-michael-vann-on-hanoi-s-infamous-colonial-rat-hunt','https://saigoneer.com/vietnam-heritage/10344-the-great-hanoi-rat-massacre-how-hanoi-fought-the-plague,-and-win']
VOICE='af_heart'; SPEED=1.16; MOOD='playful'; SEED=37; HI='#ff9ec4'
SAY={'1902':'nineteen oh two','20,000':'twenty thousand'}
CR,NV,RD='#fff3d6','#2b2a4a','#c9402f'
def sign(c,s,x,y,w,size,bg=CR,fg=NV,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def lantern(c,x,y,k,t):
    with P(c,x,y,k,.08*math.sin(t*2+x)): stroke(c,[(0,-90),(0,-40)],INK,6); oval(c,0,0,150,140,'#ffcf6a',a=.16); oval(c,0,0,48,44,'#e2503a',7); oval(c,0,0,20,44,'#f58a4a'); rrect(c,-20,-50,40,12,4,'#c99a3a',4); rrect(c,-20,38,40,12,4,'#c99a3a',4); stroke(c,[(0,52),(0,86)],'#c99a3a',8)
def street(c,t,off=0,top='#2f2a5e',bot='#f08a6a',gy=1180):
    sky(c,top,bot); circ(c,830,420,80,'#ffeec2')
    n=[('#efc25a','#3f7f72'),('#e79a6a','#4a5f8a'),('#cfd9a0','#8a4a3a'),('#f0d9a8','#2f6b7a')]
    for i in range(4): villa(c,(i*430-off*.45)%1720-330,gy+6,1.0,*n[i])
    for i in range(2): palm(c,(200+i*860-off*.7)%1720-330,gy+10,.95,.03*math.sin(t*2+i))
    ground(c,gy,off,'#b9825a','#8a5a40')
def s_hook(c,t,d,p):
    if p<.55:
        off=t*620; street(c,t,off); [lantern(c,(i*360-off*.6)%1440-180,330,1,t) for i in range(4)]
        dust(c,330,1300,t,7,'#ffd9b0'); rat(c,130,1310,.75,t*17+1,0,1,'ok',t=t,col='#a08a78')
        rat(c,610,1310,2.0,t*16,0,1,'shock',t=t)
    else:
        q=(p-.55)/.45; sky(c,'#7a2f5a','#f0705a'); rays(c,560,900,t,'#ffd9a0',.2); ground(c,1230,0,'#8a3f4a','#6a2f3f')
        rat(c,600,1290,2.05,0,0,0,'shock',t=t,ghost=1); 
        k=pop(q/.2); stroke(c,[(240,690),(160,900+14*math.sin(t*9))],INK,34); stroke(c,[(240,690),(160,900+14*math.sin(t*9))],'#ffd84a',18)
        yy=900+14*math.sin(t*9); poly(c,[(108,yy-14),(216,yy+12),(136,yy+80)],'#ffd84a',8); sign(c,'NO TAIL?',420,560,600,160,k=k)
def brick(c,x,y,w,h):
    c.save(); c.rectangle(x,y,w,h); c.clip(); c.set_source_rgba(*rgb('#6a4a5a')); c.paint()
    for r_ in range(int(h//44)+1):
        for i in range(int(w//110)+3): rrect(c,x-110+i*110+(r_%2)*55,y+r_*44,102,37,6,'#8a6070' if (i*3+r_)%4 else '#7a5465')
    c.restore()
def s_sewer(c,t,d,p):
    sky(c,'#4fa8a8','#fbe6b0',800); cloud(c,(200+t*20)%1400-150,360,.9); villa(c,250,760,.85); villa(c,800,760,.85,'#e79a6a','#4a5f8a'); palm(c,530,760,.75,.03*math.sin(t*2))
    c.rectangle(0,750,W,1200); fill(c,'#7a5238'); c.rectangle(0,750,W,26); fill(c,'#b9825a')
    r=random.Random(9); [oval(c,r.uniform(0,W),r.uniform(1330,1880),r.uniform(12,30),r.uniform(8,16),'#5f3f2c') for _ in range(24)]
    for x in(250,800): rrect(c,x-46,744,92,170,4,'#4a3a48',8)
    brick(c,0,880,W,390); c.rectangle(0,930,W,290); fill(c,'#2f2638'); c.rectangle(0,872,W,14); fill(c,INK); c.rectangle(0,1262,W,14); fill(c,INK)
    c.new_path(); c.move_to(0,1220)
    for x in range(0,W+20,20): c.line_to(x,1168+7*math.sin(x*.03+t*5))
    c.line_to(W,1220); c.close_path(); fill(c,'#4f8f86')
    if p<.52:
        q=p/.52; sign(c,'NEW SEWERS!',540,500,700,130,k=pop(q/.12)); [stroke(c,[(100+i*300-t*0,1040),(170+i*300,1010-20*math.sin(t*6+i))],'#ffffff',8,.55) for i in range(4)]
        for i in range(3): x=(i*380+t*300)%1300-150; circ(c,x,1080+30*math.sin(t*3+i),10,'#ffd84a',a=.8)
    else:
        q=(p-.52)/.48
        for i in range(4):
            x=min(-160+q*1900-i*330,900-i*265) ; rat(c,x,1185,.92,t*15+i,1,1,'grin',t=t,col=['#8f8796','#a08a78','#7d8a92','#9a8f7a'][i])
            with P(c,x-30,1040,.9,.08*math.sin(t*9+i)): rrect(c,-50,-62,100,70,10,['#c9402f','#d9a03a','#3f7f72','#5b4a86'][i],7); arcline(c,0,-64,18,math.pi,0,INK,8); stroke(c,[(-20,-60),(-20,6)],CR,7); stroke(c,[(20,-60),(20,6)],CR,7)
        sign(c,'5 STARS',540,520,520,140,RD,CR,pop((q-.45)/.15),.04) if q>.45 else 0
def tiles(c,a='#bfe0d8',b='#d8eee6',gy=1220):
    c.set_source_rgba(*rgb(a)); c.paint()
    for y in range(0,gy,120):
        for x in range(0,W,120):
            if (x+y)//120%2: c.rectangle(x,y,120,120); fill(c,b)
    c.rectangle(0,gy-40,W,40); fill(c,'#3f7f72'); c.rectangle(0,gy,W,800); fill(c,'#8a5f6a')
    for i in range(12): stroke(c,[(540+(i-6)*90,gy),(540+(i-6)*260,H)],'#74505c',6)
def s_toilet(c,t,d,p):
    if p<.42:
        c.set_source_rgba(*rgb('#3a2c40')); c.paint(); brick(c,0,0,W,H); rrect(c,250,-40,580,2040,30,'#4b5560',14); rrect(c,310,-40,460,2040,10,'#241c2c',8)
        for i in range(4):
            y=(1500-(t*520+i*470)%1980)+350; rat(c,430+(i%2)*220,y,1.1,t*18+i,1,1,'grin',r=-1.5708,t=t,col=['#8f8796','#a08a78'][i%2])
        with P(c,150,800+30*math.sin(t*8)): poly(c,[(-60,40),(0,-80),(60,40),(24,40),(24,140),(-24,140),(-24,40)],'#ffd84a',9)
    else:
        q=(p-.42)/.58; tiles(c); rrect(c,470,330,250,190,14,'#fdfbf4',9); rrect(c,575,510,40,440,4,'#c99a3a',7); stroke(c,[(700,520),(700,680+12*math.sin(t*6))],INK,8); circ(c,700,690+12*math.sin(t*6),18,'#c99a3a',6)
        u=pop(q/.18); 
        for i,(dx,k_) in enumerate(((-105,.8),(115,.8))): 
            if q>.35: rat(c,595+dx,lerp(1000,905,pop((q-.35)/.15)),.8,0,1,0,'grin',flip=-1 if i==0 else 1,r=-.8 if i else .8,t=t,col='#a08a78')
        rat(c,595,lerp(1130,890,u)+8*math.sin(t*10),1.35,0,0 if u<.5 else 1,0,'grin',r=-1.1,flip=1,t=t); toilet(c,595,1310,1.55)
        for i in range(8): a=-2.7+i*.32; z=(q*2.2)%1.0; circ(c,595+300*z*math.cos(a),900+330*z*math.sin(a)+260*z*z,13,'#6fb8d8',5) if q<.45 else 0
        official(c,150-30*pop(q/.2),1350,1.35,face='shock',helmet=False,arms=((.9,2.5),(1.1,2.6+.2*math.sin(t*14))),shirt='#a9c4e0',shorts='#a9c4e0')
def s_offer(c,t,d,p):
    if p<.3:
        q=p/.3; sky(c,'#3a4a2f','#b8b04a'); rays(c,540,850,t,'#e8e08a',.2); ground(c,1230,0,'#5f6a3a','#4a522c'); rat(c,560,1290,2.0,0,1,0,'ok',t=t,col='#7d8a72')
        for i in range(6): a=t*4+i*1.05; circ(c,520+270*math.cos(a),930+110*math.sin(a*1.3),13,INK); circ(c,520+270*math.cos(a)-3,926+110*math.sin(a*1.3),5,'#c9402f')
        sign(c,'PLAGUE RISK',540,500,740,150,RD,CR,pop(q/.25))
    else:
        q=(p-.3)/.7; sky(c,'#e9b85a','#f7dc96'); rrect(c,-20,300,W+40,920,0,'#e8b850',0); rrect(c,-20,280,W+40,40,0,'#c98f3a',8); [rrect(c,x,300,50,920,0,'#dca644',0) for x in(20,1010)]
        ground(c,1220,0,'#a8825a','#7f5f40')
        with P(c,540,600,pop(q/.15),.01*math.sin(t*3)):
            rrect(c,-320,-300,640,570,10,CR,10); text(c,'REWARD',0,-170,130,RD); text(c,'1 CENT',0,30 if q<.5 else 30,170,NV); text(c,'PER RAT',0,160,110,NV); [circ(c,a,b,12,RD,5) for a in(-292,292) for b in(-272,242)]
        for i in range(5): z=(t*.9+i/5)%1; coin(c,lerp(800,440,z),1060-150*math.sin(z*3.14),34,t*7+i) if q>.35 else 0
        hanoian(c,120,1370,1.05,face='smile',arms=((.3,.6),(1.3,2.4+.2*math.sin(t*9)))); hanoian(c,310,1370,1.0,face='shock' if q<.5 else 'smile',shirt='#3f6f7a',arms=((.3,.6),(.6,1.4)))
        official(c,935,1370,1.05,flip=-1,face='smile',arms=((.3,.6),(1.2,2.2+.15*math.sin(t*6))))
def office(c,t):
    c.set_source_rgba(*rgb('#7fa898')); c.paint(); [c.rectangle(x,0,60,1200) or fill(c,'#88b2a2') for x in range(0,W,120)]
    rrect(c,90,330,260,360,8,'#ffe9b0',12); stroke(c,[(220,330),(220,690)],INK,10); stroke(c,[(90,510),(350,510)],INK,10)
    with P(c,560,330,1): stroke(c,[(0,-330),(0,0)],INK,10); [poly(c,[(0,-9),(210*math.cos(t*5+j*1.571),-18),(210*math.cos(t*5+j*1.571),16),(0,9)],'#8a5a35',6) for j in range(2)]
def desk(c,y=1130): rrect(c,-20,y,W+40,70,8,'#a8653a',9); rrect(c,20,y+66,W-40,800,0,'#8a4f2c',9); [rrect(c,60+i*330,y+110,290,150,10,'#9c5c34',7) for i in range(3)]
def s_tail(c,t,d,p):
    office(c,t)
    if p<.5:
        q=p/.5; official(c,860,1420,1.6,flip=-1,face='pain',arms=((.5,1.1),(.9,2.9))); desk(c)
        for i in range(10):
            yy=[0,0,0,0,1,1,1,2,2,3][i]; xx=[0,1,2,3,.5,1.5,2.5,1,2,1.5][i]; f=clamp((q-i*.055)/.08); rat(c,130+xx*150,lerp(200,1050-yy*76,f*f),.62,0,1,0,'out',flip=1 if i%2 else -1,r=math.pi,t=t if f<1 else 0,col=['#8f8796','#a08a78','#7d8a92'][i%3]) if f>0 else 0
        for i in range(5): a=t*5+i*1.3; circ(c,360+230*math.cos(a),700+110*math.sin(a*1.7),8,INK)
        for i in range(3): stroke(c,[(210+i*140+18*math.sin(t*4+u*1.2+i),760-u*32) for u in range(6)],'#b9c46a',11,.8) if q>.55 else 0
    else:
        q=(p-.5)/.5; official(c,830,1420,1.6,flip=-1,face='smile',arms=((.5,1.1),(1.1,1.5+.15*math.sin(t*7)))); desk(c)
        sign(c,'TAILS ONLY',540,470,760,170,RD,CR,pop(q/.15))
        for i in range(5):
            f=clamp((q-.12-i*.13)/.12); y=lerp(620,1100,f*f); x=130+i*105; w=10*math.sin(t*8+i) if f<1 else 0
            if f>0:
                for wd,z in((26,INK),(14,'#f0a9a4')): c.new_path(); c.move_to(x-60,y); c.curve_to(x-20,y-60+w,x+20,y+40-w,x+66,y-34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(z)); c.set_line_width(wd); c.stroke()
def s_count(c,t,d,p):
    sky(c,'#1f5a6a','#8fd0b8'); rays(c,540,760,t,'#ffffff',.16); ground(c,1230,0,'#c98f5a','#96663c'); q=ease((p-.12)/.55); n=int(20000*q**1.6)
    rrect(c,150,330,780,470,18,'#2b2a4a',12); text(c,'JUNE 1902',540,440,96,'#ffd84a'); text(c,f'{n:,}'+('+' if n>=20000 else ''),540,640,(200+(16*abs(math.sin(t*8)) if q>=1 else 0)),CR); text(c,'RATS IN ONE DAY',540,755,80,'#ff9ec4')
    h=q*250
    for i in range(34):
        r=random.Random(i); f=clamp(q*34-i); 
        if f<=0: continue
        lv=i//9; x=250+(i%9)*68+lv*28+r.uniform(-12,12); y=lerp(700,1200-lv*46,f); a=r.uniform(-.7,.7)
        with P(c,x,y,1,a):
            for wd,z in((25,INK),(13,'#f0a9a4' if i%3 else '#d98f94')): c.new_path(); c.move_to(-64,8); c.curve_to(-20,-40,20,36,66,-20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(z)); c.set_line_width(wd); c.stroke()
    j=-30*abs(math.sin(t*8)) if p>.5 else 0; f='smile'
    official(c,120,1370+j,1.3,face=f,arms=((-1.9,-2.8),(1.75,2.75)) if p>.5 else ((.3,.5),(.6,1.4))); official(c,960,1370+j*.8,1.3,flip=-1,face=f,arms=((-1.9,-2.8),(1.75,2.75)) if p>.5 else ((.3,.5),(.6,1.4)),hair='#3a2a20')
def s_snip(c,t,d,p):
    if p<.34:
        q=p/.34; street(c,t,0,'#3f9aa0','#ffe0a0'); official(c,820,1350,1.5,flip=-1,face='shock',arms=((.4,.9),(1.2,1.9)))
        for i in range(3): rat(c,lerp(-250,760,q)-i*330+100,1300+i*22,1.15,t*17+i,0,1,'grin',t=t,col=['#8f8796','#a08a78','#7d8a92'][i])
        circ(c,600,860,92,'#cfeaf0',12,.65); stroke(c,[(660,930),(716,1000)],INK,34); stroke(c,[(660,930),(716,1000)],'#a8653a',20)
        sign(c,'WAIT...',420,480,460,150,k=pop(q/.2))
    elif p<.62:
        q=(p-.34)/.28; street(c,t,0,'#1c1f4a','#5a4a8a'); lantern(c,180,420,1.3,t); lantern(c,900,420,1.3,t)
        cut=q>.5; hanoian(c,190,1370,1.55,face='smile',arms=((.8,1.5),(1.0,1.6)))
        rat(c,lerp(760,1000,ease((q-.6)/.4)),1300,1.5,t*17 if cut else 0,0 if cut else 1,1 if cut else 0,'grin',t=t if cut else 0)
        g=.5*abs(math.sin(q*3.14*2)) if not cut else .5
        with P(c,400,1125,1.5,0):
            for s in(-1,1):
                with P(c,0,0,1,s*(.08+g)): stroke(c,[(-70,0),(110,0)],INK,24); stroke(c,[(0,0),(108,0)],'#cfd6da',12); circ(c,-84,s*8,25,'#c9402f',7); circ(c,-84,s*8,12,'#4a3a5a')
            circ(c,0,0,9,'#cfd6da',4)
        if cut:
            with P(c,540,640,pop((q-.5)/.15),-.06): poly(c,[((270 if i%2 else 180)*math.cos(i*.393),(165 if i%2 else 110)*math.sin(i*.393)) for i in range(16)],'#ffd84a',9); text(c,'SNIP!',0,44,130,RD)
    else:
        q=(p-.62)/.38; sky(c,'#f08aa0','#ffe0c0'); rays(c,540,800,t,'#ffffff',.2); ground(c,1200,0,'#8fae5a','#667f3d'); n=min(9,int(q*13))
        for i in range(n):
            f=pop((q*13-i)/1.2); rat(c,150+(i%3)*380+(i//3)*28,900+(i//3)*105,.62*f,t*13+i,1,.6,'grin',flip=1 if i%2 else -1,t=t+i,col=['#8f8796','#a08a78','#7d8a92'][i%3])
        for s,x in((1,290),(-1,790)): rat(c,x,1330,1.35,0,0,0,'grin',flip=s,t=t)
        for i in range(3):
            z=(t*.9+i/3)%1
            with P(c,540+40*math.sin(i*3+t*3),1180-z*330,1.1*(1-z*.4)): circ(c,-17,0,22,RD,0,1-z); circ(c,17,0,22,RD,0,1-z); poly(c,[(-37,9),(37,9),(0,50)],RD,a=1-z)
        sign(c,'MORE RATS!',540,460,720,160,k=pop((q-.3)/.12)) if q>.3 else 0
def s_farm(c,t,d,p):
    sky(c,'#e8a04a','#fff0c0'); circ(c,220,430,90,'#fff8dc'); hills(c,960,40,100,'#8fb06a',640); hills(c,1040,16,300,'#6f9a52',420); palm(c,990,1120,1.0,.03*math.sin(t*2)); ground(c,1100,0,'#c9a05a','#96733a')
    if p>.45: official(c,900,1240+lerp(260,0,pop((p-.45)/.1)),1.35,flip=-1,face='shock',arms=((.9,2.4),(1.0,2.5+.2*math.sin(t*12))))
    for i in range(6): r_=['#8f8796','#a08a78','#7d8a92']; rat(c,330+(i%3)*250+(i//3)*70,1175+(i//3)*105-12*abs(math.sin(t*9+i)),.78,t*10+i,1 if i%3 else 0,.4,'grin',flip=1 if i%2 else -1,t=t+i,col=r_[i%3])
    for x in range(200,1100,74): rrect(c,x,1130,26,220,8,'#c9b04a',6); stroke(c,[(x+4,1200),(x+22,1200)],'#8f7a2c',5)
    for y in(1160,1290): rrect(c,190,y,920,24,8,'#dcc66a',6)
    hanoian(c,125,1360,1.45,face='smile',arms=((.4,.9),(1.3,1.7+.25*math.sin(t*9))),shirt='#3f6f7a')
    for i in range(6): z=(t*1.6+i/6)%1; circ(c,300+z*200+i*14,1000-90*math.sin(z*3.14)+z*170,8,'#fff3c0',4)
    if p>.5:
        k=pop((p-.5)/.1)
        with P(c,500,500,k,-.02): stroke(c,[(-170,60),(-170,440)],INK,28); stroke(c,[(-170,60),(-170,440)],'#a8653a',16); rrect(c,-310,-120,620,220,16,'#a8653a',10); text(c,'RAT FARM',0,40,165,CR)
def s_end(c,t,d,p):
    if p<.42:
        q=p/.42; c.set_source_rgba(*rgb('#e8b850')); c.paint(); rrect(c,-20,1220,W+40,800,0,'#a8825a',8)
        with P(c,620,640,1,.02*math.sin(t*3)):
            rrect(c,-340,-330,680,620,10,CR,10); text(c,'REWARD',0,-190,140,RD); text(c,'1 CENT',0,20,180,NV); text(c,'PER RAT',0,170,120,NV)
            if q>.35:
                with P(c,0,-20,1+1.5*(1-ease((q-.35)/.12)),-.2): rrect(c,-350,-100,700,200,18,RD,12); text(c,'CANCELLED',0,62,170,CR)
        official(c,130,1380,1.3,face='pain',arms=((.3,.5),(.5,2.6))); 
    else:
        off=t*620; street(c,t,off); [lantern(c,(i*360-off*.6)%1440-180,330,1,t) for i in range(4)]
        q=(p-.42)/.58
        dust(c,330,1300,t,7,'#ffd9b0'); rat(c,lerp(100,1700,q**1.2),1310,1.15,t*17+1,1,1,'grin',t=t,col='#a08a78'); rat(c,lerp(-900,610,ease(q*1.35)),1310,2.0,t*16,0,1,'grin',t=t)
SCENES=[
("In 1902, rats with no tails started running around Hanoi.",s_hook),
("Vietnam's French rulers had just given the city modern sewers. Rats loved them.",s_sewer),
("They bred down there, then climbed out of the toilets.",s_toilet),
("Rats can carry plague. So the city offered cash: one cent for every dead rat.",s_offer),
("But nobody wanted piles of bodies at the office. So you only had to bring the tail.",s_tail),
("It seemed to work. One day in June, over 20,000 rats were reported killed.",s_count),
("Then came the healthy rats, with no tails. Hunters were snipping them off and letting the rats go, to make more rats.",s_snip),
("And outside the city, inspectors found something worse. Rat farms!",s_farm),
("The city scrapped the reward. The rats stayed, with or without tails.",s_end)]
SFX=[(0,.03,'whoosh',.5),(0,.55,'pop',.5),(1,.04,'pop',.4),(1,.52,'whoosh',.5),(1,.75,'pop',.4),(2,.05,'whoosh',.4),(2,.42,'pop',.9),(2,.6,'honk',.2),(3,.02,'thud',.6),(3,.3,'pop',.5),(4,.1,'thud',.5),(4,.25,'thud',.5),(4,.5,'pop',.6),(5,.64,'cheer',.35),(6,.02,'whoosh',.5),(6,.48,'pop',.8),(6,.66,'pop',.4),(6,.8,'pop',.4),(7,.5,'thud',.8),(8,.15,'thud',.9),(8,.42,'whoosh',.5)]
