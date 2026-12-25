from art import *
TITLE='The Village That Attacked a Balloon #shorts'
DESCRIPTION='''In August 1783 the world's first hydrogen balloon, launched in Paris by Jacques Charles, came down near the French village of Gonesse. The villagers thought it was a monster and fought it with pitchforks.

Series: Great misunderstandings in history.
Sources: Smithsonian National Air and Space Museum, Benjamin Franklin's letter to Joseph Banks (US National Archives, Founders Online), Science History Institute, Le Temps, The Met.
Script, voice and animation made with AI.

#history #france #shorts'''
TAGS=['history','first hydrogen balloon','jacques charles','gonesse','1783','history of flight','history facts','weird history']
SOURCES=['https://airandspace.si.edu/collection-media/NASM-A19680118000cp01','https://founders.archives.gov/documents/Franklin/01-40-02-0342','https://sciencehistory.org/stories/magazine/artificial-clouds-and-inflammable-air-the-science-and-spectacle-of-the-first-balloon-flights-1783/','https://www.letemps.ch/societe/premier-crash-aerien-lhistoire-lieu-gonesse-217-ans-concorde','https://todayinsci.com/M/Montgolfier_Brothers/MontgolfierBalloon-EB1911.htm','https://www.metmuseum.org/art/collection/search/361967','https://futilitycloset.com/2015/04/21/progress-7']
VOICE='bf_emma'; SPEED=1.17; MOOD='playful'; SEED=23; HI='#ffd84a'
SAY={'1783':'seventeen eighty-three','Gonesse':'Go Ness','Jacques Charles':'Zhahk Sharl'}
GR,GE='#7fae5a','#557f3d'
def sign(c,s,x,y,w,size,bg='#fffaf0',fg='#2c2a3d',k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def village(c,t,top='#5fa8c9',bot='#ffe6a8',gy=1200,off=0):
    sky(c,top,bot); cloud(c,(240+t*14)%1500-200,430,1); cloud(c,(900+t*20)%1500-200,600,.7)
    hills(c,1050,34,off*.3,'#a8c274',620)
    church(c,800-off*.4,1150,.95); cottage(c,190-off*.4,1150,.95,smoke=t); cottage(c,510-off*.4,1140,.72,'#eacfa0','#b5743a')
    hills(c,1140,10,off*.5+90,'#93b862',500); ground(c,gy,off,GR,GE)
V=[dict(hat='straw',shirt='#4f7fa3',shorts='#6a4a36'),dict(hat='bonnet',shirt='#8a4a6a',skirt='#5b4a86',shorts='#5b4a86',hair='#7a4a2a'),dict(hat='tricorn',shirt='#b5603a',shorts='#3d3a4a',tache=True),dict(hat='straw',shirt='#6f8a4a',shorts='#4a3a30',skin='#d9a077')]
def s_hook(c,t,d,p):
    al=p>.6; village(c,t,*(('#6a3f7a','#ff9f7a') if al else ('#5fa8c9','#ffe6a8')))
    b=abs(math.sin(t*4)); mk=pop((p-.6)/.1) if al else 0; j=26*max(0,math.sin(t*11)) if not al else -20
    f='shock' if al else 'pain'
    villager(c,285,1170,.95,face=f,arms=((.9,2.4),(1.0,2.5+.2*math.sin(t*9))),**V[1]); villager(c,800,1170,.95,flip=-1,face=f,arms=((.9,2.4),(1.0,2.5+.2*math.sin(t*8))),**V[3])
    globe(c,540,1060-36*b,250+(40*mk if al else 0),t,.22,3,mk,.05*math.sin(t*5))
    for i,(x,fl) in enumerate(((112,1),(968,-1))): villager(c,x+fl*j,1340,1.3,flip=fl,tool='fork',ta=.12+.1*math.sin(t*14+i) if al else 1.62-.25*i,face=f,arms=((.7,1.4),(.9,1.5)),**V[i*2])
def paris(c,t,gy=1200):
    sky(c,'#6d93b8','#f5dcc0'); cloud(c,(100+t*18)%1500-200,330,1.1,'#eef1f4'); cloud(c,(760+t*14)%1500-200,470,.8,'#eef1f4')
    for i in range(9): rrect(c,-30+i*130,960-(i*53)%90,122,300,2,'#b9b6c4'); poly(c,[(-34+i*130,962-(i*53)%90),(-6+i*130,900-(i*53)%90),(70+i*130,900-(i*53)%90),(96+i*130,962-(i*53)%90)],'#8b8fa8')
    rrect(c,240,960,600,240,4,'#efe0c4',8); c.new_path(); c.arc(540,965,110,math.pi,0); c.close_path(); fill(c,'#7d8bab',1,8); rrect(c,532,800,16,60,4,'#f2b632',5)
    for i in range(9): rrect(c,262+i*63,1010,34,70,14,'#8fb3c9',5)
    ground(c,gy,0,'#c9b98a','#9c8c60')
CH=dict(hat=None,wig='#f4f1ea',hair='#f4f1ea',shirt='#2f6b7a',shorts='#e6d3b4')
def s_paris(c,t,d,p):
    if p<.56:
        q=p/.56; paris(c,t); y=lerp(960,440,ease((q-.4)/.6)); globe(c,560,y,230,t,0,0,0,.04*math.sin(t*3))
        rrect(c,400,1190,320,60,8,'#a8713f',8)
        sx=560+10*math.sin(t*3); stroke(c,[(560,y+236),(sx,min(1190,y+400))],INK,9)
        villager(c,220,1330,1.45,face='smile',arms=((.3,.6),(1.6,2.5+.2*math.sin(t*8))),**CH); villager(c,900,1330,1.4,flip=-1,face='smile',arms=((.3,.6),(1.4,2.3+.2*math.sin(t*7))),**{**CH,'shirt':'#7a3f55','hat':'tricorn'})
        sign(c,'PARIS 1783',540,330,560,120,'#2c2a3d','#ffd84a',pop(q/.12)) if q<.5 else 0
    else:
        q=(p-.56)/.44; sky(c,'#3f7f95','#bfe3d6'); rays(c,540,820,t,'#ffffff',.18); ground(c,1240,0,'#c9b98a','#9c8c60')
        globe(c,640,830,370,t,0,0,0,.02*math.sin(t*3)); villager(c,130,1300,.78,face='shock',arms=((.3,.6),(1.4,2.3)),**CH)
        w=ease(q/.3); stroke(c,[(640-370*w,395),(640+370*w,395)],'#fffaf0',14)
        for e in(-1,1): stroke(c,[(640+e*370*w,365),(640+e*370*w,425)],'#fffaf0',14)
        sign(c,'4 METRES',640,310,380,84,k=pop(q/.12),r=0)
        if q>.5: sign(c,'0 PASSENGERS',560,1130,720,130,'#d9503f','#fffaf0',pop((q-.5)/.1),-.05)
def s_rain(c,t,d,p):
    sky(c,'#46566e','#a9b4c0'); e=ease(p); globe(c,560+40*math.sin(t),lerp(900,420,e),lerp(200,34,e),t)
    for i,(x,y,k) in enumerate(((200,380,1.5),(860,430,1.6),(530,340 if p>.72 else 300,1.7))): cloud(c,x+16*math.sin(t+i),y,k,'#dfe4ea' if i%2 else '#cfd6df')
    c.rectangle(0,1180,W,740); fill(c,'#6f7a5a')
    for row,(y,k) in enumerate(((1140,.95),(1290,1.25))):
        for i in range(6-row):
            x=(i+.5)*W/(6-row)+20*row; yy=y-10*abs(math.sin(t*4+i*1.7+row)); z=(i+row*2)%4
            with P(c,x,yy,k):
                rrect(c,-78,40,156,420,50,['#7a3f55','#2f6b7a','#5b4a86','#b5603a'][z],8)
                if z%2==0: tricorn(c,0,-28,1.15); circ(c,0,4,46,'#f4f1ea',7); rrect(c,-14,40,28,70,12,'#f4f1ea',6); tricorn(c,0,-28,1.15)
                else:
                    q=['#7a4a2a','#f4f1ea'][z==1]; circ(c,0,2,48,q,7); [circ(c,e*34,44,20,q,6) for e in(-1,1)]
                    c.new_path(); c.arc(0,-26,48,math.pi,0); c.close_path(); fill(c,'#e8c468',1,7); oval(c,0,-24,96,20,'#e8c468',7); stroke(c,[(-44,-42),(44,-42)],'#e98f9b',12)
    r=random.Random(4)
    for i in range(80): x=r.uniform(0,1150); y=(r.uniform(0,1920)+t*1700)%1980-40; stroke(c,[(x,y),(x-14,y+58)],'#eaf4ff',5,.6)
def s_tear(c,t,d,p):
    if p<.36:
        q=p/.36; sky(c,'#1f3f7a','#9fd0ea'); rays(c,540,800,t,'#ffffff',.12)
        for i in range(5): cloud(c,(i*330-t*160)%1500-200,1180+60*(i%2),1.5)
        if q<.5: globe(c,540,800+14*math.sin(t*20),300+90*q,t)
        else:
            u=(q-.5)/.5; globe(c,540+20*math.sin(t*40),800,330-40*u,t,.3*u,2,rot=.12*math.sin(t*30))
            poly(c,[(760+(190 if i%2 else 100)*pop(u/.3)*math.cos(i*.449),610+(190 if i%2 else 100)*pop(u/.3)*math.sin(i*.449)) for i in range(14)],'#ffd84a',9); text(c,'RIP!',760,648,104,'#d9503f')
    else:
        q=(p-.36)/.64; village(c,t); e=ease(q)**1.3; x,y=lerp(240,600,e),lerp(330,1080,e)
        for i in range(6): circ(c,x-(i+1)*42*(1-.5*e),y-150-(i+1)*46+8*math.sin(t*9+i),30-3*i,'#ffffff',a=.6-.08*i)
        globe(c,x,y,170,t,.35+.3*e,2,rot=t*1.2 if q<.8 else 0)
        sign(c,'45 MIN LATER',620,420,640,110,'#2c2a3d','#ffd84a',pop(q/.08)) if q<.55 else sign(c,'GONESSE',620,420,520,130,k=pop((q-.55)/.08))
def s_bounce(c,t,d,p):
    village(c,t,'#7a5a9a','#ffc08a'); h=abs(math.sin(t*4.2)); y=1190-190*h*(1-.45*p); oval(c,500,1300,250-70*h,26,INK,a=.25)
    globe(c,500,y,215,t,.55-.2*h,2,rot=.12*math.sin(t*4.2)); sh=4*math.sin(t*34)
    villager(c,120+sh,1350,1.35,face='shock',arms=((.9,2.2),(1.0,2.3)),**V[1]); villager(c,935-sh,1350,1.4,flip=-1,face='shock',arms=((.9,2.2),(1.0,2.3)),**V[0])
    if p>.42:
        k=pop((p-.42)/.1)
        for x,yy,r in((850,690,18),(800,630,28)): circ(c,x,yy,r*k,'#ffffff',7)
        with P(c,560,440,k): oval(c,0,0,330,175,'#ffffff',10); globe(c,0,6,140,t,.05,0,1,cols=('#6f9a4b','#a8c46a')); [stroke(c,[(d*120,70),(d*190,96+14*math.sin(t*9)),(d*215,60)],'#6f9a4b',18) for d in(-1,1)]
def s_melee(c,t,p):
    x=lerp(-160,470,ease(p*2.4)); w='walk' if p<.42 else 'stand'; j=40*max(0,math.sin(t*12)) if p>.36 else 0
    villager(c,x+j,1330,1.4,t*11,w,tool='fork',ta=1.35,face='pain',arms=((.8,1.4),(1.0,1.5)),**V[0])
    villager(c,x-190,1360,1.4,t*11+1,w,tool=None,face='pain',arms=((.6,1.4),(1.6,2.7-1.3*max(0,math.sin(t*9)))),**V[1])
    for i in range(3):
        q=(t*1.5+i/3)%1
        if p>.36: circ(c,lerp(400,790,q),lerp(860,1010,q)-190*math.sin(q*3.14),24,'#8b8f95',7)
def s_attack(c,t,d,p):
    village(c,t,'#c9603f','#ffd59a'); hit=8*math.sin(t*45) if p>.3 else 0
    globe(c,830+hit,1080,225,t,.35,int(p*9),0,.05*math.sin(t*9))
    if p<.62: s_melee(c,t,p); return
    x=0
    if p>.62:
        u=(p-.62)/.38; gx=lerp(40,190,ease(u*8)); rc=-26*math.exp(-max(0,u-.2)*14) if u>.2 else 0
        villager(c,gx+rc,1375,1.5,face='ok',arms=((1.2,1.6),(1.1,1.7)),**V[2])
        hy=1375-1.5*300; hx=gx+rc
        for wd,q in((30,INK),(17,'#6a4a36')): stroke(c,[(hx+30,hy+22),(hx+330,hy-22)],q,wd)
        stroke(c,[(hx+150,hy-8),(hx+400,hy-44)],INK,17); stroke(c,[(hx+150,hy-8),(hx+400,hy-44)],'#aab4ba',8)
        if u>.2:
            z=(u-.2)/.8
            for i in range(6): circ(c,hx+440+i*26*z*2,hy-60-20*math.sin(i*2)-z*60,30+40*z,'#ffffff',a=.85*(1-z))
            with P(c,610,560,pop(z/.25),-.06): poly(c,[((250 if i%2 else 165)*math.cos(i*.393),(165 if i%2 else 105)*math.sin(i*.393)) for i in range(16)],'#ffd84a',9); text(c,'BANG!',0,44,128,'#d9503f')
def s_horse(c,t,d,p):
    off=t*760; sky(c,'#3f9aa8','#fff0b8'); circ(c,840,440,90,'#fffbe0'); cloud(c,(700-t*40)%1500-200,560,.9); hills(c,1020,40,off*.25,'#a8c274',640); church(c,(900-off*.25)%1700-250,1120,.7)
    hills(c,1120,14,off*.45,'#d8b754',420); [haystack(c,(i*560-off*.7)%1680-250,1190,.75) for i in range(3)]; ground(c,1200,off,GR,GE)
    hx=640+18*math.sin(t*2); hy=1330; bx=185+20*math.sin(t*3); by=1200-40*abs(math.sin(t*9))
    dust(c,bx-60,1330,t,8,'#fff3cf'); globe(c,bx,by,150,t,.8,6,rot=.18*math.sin(t*10))
    pts=[(hx-250,hy-215),(lerp(hx-250,bx+130,.5),hy-190+14*math.sin(t*12)),(bx+140,by)]; stroke(c,pts,INK,18); stroke(c,pts,'#d9b77a',9)
    horse(c,hx,hy,1.1,t*13); dust(c,hx-150,1340,t+.3,6,'#fff3cf')
def s_notice(c,t,d,p):
    sky(c,'#d99a5a','#f3d3a0')
    for r in range(11):
        for i in range(7): rrect(c,-90+i*190+(r%2)*95,180+r*96,180,88,10,'#e6bd86' if (i+r)%3 else '#dcae74')
    ground(c,1230,0,'#a89a86','#7f7262'); k=pop(p/.14)
    with P(c,560,720,k,.012*math.sin(t*3)):
        rrect(c,-310,-400,620,790,8,'#fffaf0',10); [circ(c,a,b,13,'#d9503f',5) for a in(-280,280) for b in(-370,360)]
        text(c,'NOTICE',0,-250,150,'#2c2a3d'); globe(c,0,-60,130,t)
        if p>.55:
            with P(c,0,220,pop((p-.55)/.1),-.03): text(c,'NOT A MONSTER',0,0,96,'#d9503f'); text(c,'JUST A BALLOON',0,110,84,'#2c2a3d')
    villager(c,120,1360,1.35,face='shock' if p<.6 else 'smile',arms=((.3,.5),(.5,1.2) if p<.6 else (1.3,2.4)),**V[0]); 
    villager(c,975,1360,1.35,flip=-1,face='shock' if p<.6 else 'smile',arms=((.3,.5),(.6,1.6) if p<.6 else (1.3,2.3)),**V[3])
def s_note(c,t,d,p):
    if p<.34:
        sky(c,'#3a2c4a','#7a4a4a'); rrect(c,610,330,330,440,10,'#2a3f6a',12); [circ(c,650+(i*83)%260,370+(i*67)%340,5,'#fff6d0') for i in range(9)]; stroke(c,[(775,336),(775,764)],INK,12)
        x=420; rrect(c,x-150,960,330,420,60,'#6a4a36',9); poly(c,[(x-34,960),(x+44,960),(x+6,1090)],'#fffaf0',7)
        circ(c,x-120,890,62,'#b9b4ac',8); circ(c,x+110,900,48,'#b9b4ac',8); circ(c,x,800,150,'#efc09a',9)
        c.new_path(); c.arc(x,800,150,2.4,3.75); c.line_to(x-110,800); c.close_path(); fill(c,'#b9b4ac',1,6)
        for e in(0,96): circ(c,x+e,800,42,'#ffffff',9,.6); circ(c,x+e+6,806+3*math.sin(t*4),9,INK)
        stroke(c,[(x+42,800),(x+54,800)],INK,9); arcline(c,x+44,858,40,.3,2.7,INK,9); stroke(c,[(x+44,825),(x+62,850),(x+40,856)],'#c98f63',9)
        rrect(c,0,1230,W,700,0,'#8a5a35',10); poly(c,[(520,1200),(880,1180),(920,1290),(540,1310)],'#fffaf0',7)
        for i in range(3): stroke(c,[(570,1218+i*28),(570+(270 if i<2 else 270*(t%1)),1210+i*28)],'#4a4a6a',6)
        qx,qy=700+60*math.sin(t*8),1235+8*math.cos(t*16); poly(c,[(qx,qy),(qx+60,qy-190),(qx+130,qy-260),(qx+110,qy-130)],'#ffffff',7); circ(c,qx+30,qy-60,38,'#efc09a',8); stroke(c,[(x+140,1130),(qx+10,qy-40)],INK,86); stroke(c,[(x+140,1130),(qx+10,qy-40)],'#6a4a36',70); circ(c,qx+30,qy-60,38,'#efc09a',8)
    else:
        q=(p-.34)/.66; village(c,t,'#4a3f7a','#ff9f6a'); globe(c,330,1180,300,t,.85,8)
        k=pop(q/.12); stroke(c,[(450,1080),(610,820)],INK,14)
        with P(c,590,640,k,.04*math.sin(t*2.5)):
            rrect(c,-370,-270,740,500,20,'#fff3d6',10); circ(c,-320,-222,16,INK); text(c,'IF FOUND, PLEASE',0,-130,86,'#2c2a3d'); text(c,'REPORT CONDITION:',0,-20,86,'#2c2a3d')
            for i in range(9): stroke(c,[(-280+i*66,150),(-250+i*66,150)],'#9a8c70',7)
            if q>.74:
                with P(c,0,115,1+1.6*(1-ease((q-.74)/.08)),-.09): rrect(c,-250,-84,500,150,14,'#fff3d6',0); text(c,'NOT GREAT',0,40,118,'#d9503f')
        villager(c,920,1370,1.2,flip=-1,face='smile' if q<.74 else 'shock',arms=((.3,.6),(.6,1.6) if q<.74 else (.9,2.5)),**V[0])
SCENES=[
("In 1783, a French village attacked a balloon with pitchforks. They thought it was alive.",s_hook),
("That day in Paris, Jacques Charles had launched the world's first hydrogen balloon. It was silk, four metres wide, with nobody on board.",s_paris),
("Crowds stood in the rain and watched it vanish into the clouds.",s_rain),
("Up there, it tore open. Forty-five minutes after launch, it dropped near Gonesse.",s_tear),
("It bounced. So people thought there was an animal inside!",s_bounce),
("They came with pitchforks, stones, and even a gun.",s_attack),
("Then they tied it to a horse and dragged it through the fields.",s_horse),
("The government had to tell France it was only a balloon.",s_notice),
("And Benjamin Franklin wrote that it carried a note, asking whoever found it to report its condition. Not great.",s_note)]
SFX=[(0,.03,'thud',.5),(0,.3,'thud',.4),(0,.6,'honk',.25),(1,.03,'pop',.4),(1,.25,'whoosh',.5),(1,.56,'pop',.4),(1,.78,'pop',.4),(2,.55,'cheer',.25),(3,.18,'honk',.3),(3,.36,'whoosh',.5),(4,.05,'thud',.6),(4,.42,'pop',.45),(5,.36,'thud',.5),(5,.7,'thud',1.0),(6,.02,'whoosh',.5),(6,.3,'cheer',.25),(7,.02,'pop',.4),(7,.55,'thud',.5),(8,.34,'pop',.4),(8,.83,'thud',.7)]
