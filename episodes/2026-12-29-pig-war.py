from art import *
TITLE='The War That Almost Started Over a Pig #shorts'
DESCRIPTION='''San Juan Island, 1859: an American settler shot a British company's pig in his potato patch, and Britain and the United States sent warships and soldiers. It became known as the Pig War.

Series: Great overreactions in history.
Sources: US National Park Service (San Juan Island National Historical Park), Smithsonian Magazine, The Canadian Encyclopedia, HistoryLink.
Script, voice and animation made with AI.

#history #pigwar #shorts'''
TAGS=['history','pig war','san juan island','1859','weird history','american history','british history','history facts']
SOURCES=['https://nps.gov/sajh/learn/historyculture/the-pig-war.htm','https://www.smithsonianmag.com/history/boar-war-75236932/','https://www.historylink.org/File/5037','https://www.historylink.org/File/20385','https://www.thecollector.com/pig-war-1859/','https://www.thecanadianencyclopedia.ca/en/article/pig-war','https://www.npshistory.com/publications/sajh/brochures/2012.pdf']
VOICE='bf_emma'; SPEED=1.16; MOOD='playful'; SEED=1859; HI='#ffb3c1'
SAY={'461':'four hundred and sixty-one','1859':'eighteen fifty-nine','1872':'eighteen seventy-two','100 dollars':'one hundred dollars'}
CR,NV,RD,GR='#fff3d6','#23304a','#c4372f','#4f8a5a'
def sign(c,s,x,y,w,size,bg=CR,fg=NV,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def meadow(c,t,off=0,top='#9fd0d8',bot='#f6ecd0',gy=1190):
    sky(c,top,bot); cloud(c,(260+t*30)%1300-100,420,1); cloud(c,(860+t*22)%1300-100,560,.7); hills(c,1010,40,off*.3,'#a9c9b8'); firs(c,1130,off*.6,'#4f8f7a',.62); firs(c,1195,off,'#2f6b5a',.8,5); ground(c,1180,off*1.5,'#8fb85f','#5f8f45','#dff0b0')
def soil(c,y=1200):
    c.rectangle(0,y,W,H-y); fill(c,'#8a5638'); c.rectangle(0,y,W,14); fill(c,'#5f3826')
    for j in range(3): [oval(c,60+i*200+j*90,y+70+j*110,80,12,'#6f4330') for i in range(6)]
def star(c,x,y,r,col,n=12,rot=0,q=.62): poly(c,[((x+(r if i%2 else r*q)*math.cos(rot+i*math.pi/n)),(y+(r if i%2 else r*q)*math.sin(rot+i*math.pi/n))) for i in range(2*n)],col,12)
def s_hook(c,t,d,p):
    if p<.56:
        sky(c,'#f07a5a','#ffe2a8'); rays(c,540,900,t*2,'#fff3cf',.35); firs(c,1130,0,'#8a5a5a',.8); ground(c,1130,0,'#8fb85f','#5f8f45')
        flag(c,70,330,330,'uk',t,900); flag(c,1010,330,-330,'us',t,900)
        q=.5+.5*math.sin(t*14); oval(c,540,1330,420,150,'#a3c96f'); pig(c,520,1215,1.3,t=t,chew=1,face='happy' if p<.3 else 'shock'); potato(c,765,1027+10*math.sin(t*16),1.1,.3*q)
        cannon(c,120+10*math.sin(t*20),1350,1.15,1,-.5); cannon(c,960-10*math.sin(t*20),1350,1.15,-1,-.5)
    else:
        q=(p-.56)/.44; c.rectangle(0,0,540,H); fill(c,NV); c.rectangle(540,0,540,H); fill(c,RD); rays(c,540,900,t*1.5,'#fff3d6',.14)
        s=lerp(500,0,ease(q*4)); flag(c,60-s,380,420,'uk',t); flag(c,1020+s,380,-420,'us',t)
        trooper(c,190-s,1335,1.5,'uk',arms=((.2,.4),(.6,1.9)),face='pain',tache=True); trooper(c,890+s,1335,1.5,'us',flip=-1,arms=((.2,.4),(.6,1.9)),face='pain',tache=True)
        star(c,540,880,235*pop(q*4),'#ffd45a',14,t*.6,.8); pig(c,520,990,.86*pop(q*4),t=t,face='shock',r=.05*math.sin(t*22))
def s_spud(c,t,d,p):
    if p<.36:
        off=0; meadow(c,t); soil(c,1210)
        for i in range(4): spudplant(c,120+i*290,1240,1.15,.05*math.sin(t*4+i))
        for i in range(6):
            q=(t*1.3+i/6)%1; potato(c,740-560*q+i*20,1230-1350*q+1400*q*q,.9,t*7+i)
        dv=math.sin(t*13); pig(c,430,1345,1.35,ph=t*13,run=.35,t=t,chew=1,face='happy',r=.1+.05*dv)
    else:
        q=(p-.36)/.64; c.set_source_rgba(*rgb('#3f93a5')); c.paint(); sea(c,0,t,'#3f93a5','#6fbccb')
        z=1+.12*q; island(c,540,830,1.5*z,0)
        for a,b,k in((430,600,.32),(520,690,.3),(410,790,.32),(690,1010,.3)): fir(c,a,b,k)
        house=(500,970); rrect(c,430,900,140,100,4,'#d9a868',7); poly(c,[(410,905),(500,835),(590,905)],'#8a4632',7); [spudplant(c,620+i*66,985-i*8,.32,0) for i in range(3)]; pig(c,640,930,.34,ph=t*12,run=.4,t=t)
        u=ease((q-.42)/.2); v=ease((q-.55)/.2)
        flag(c,lerp(-380,110,u),420,300,'uk',t,330); flag(c,lerp(1460,970,v),420,-300,'us',t,330)
        if q>.5: sign(c,'MINE!',250,820,300,120,NV,CR,pop((q-.5)/.1),-.08)
        if q>.66: sign(c,'MINE!',850,820,300,120,RD,CR,pop((q-.66)/.1),.08)
def s_bang(c,t,d,p):
    if p<.42:
        q=p/.42; c.set_source_rgba(*rgb('#c4372f')); c.paint(); rays(c,760,800,t*3,'#ffd45a',.6); A=((1.35,1.5),(1.45,1.6)); rec=18*max(0,1-q*3)
        settler(c,250-rec,1500,2.1,face='pain',arms=A); hx,hy=hand_at(A[1],2.1,250-rec,1500); musket(c,hx-90,hy-24,1.6,-.05)
        star(c,770,700,300*pop(q*3)*(1+.05*math.sin(t*50)),'#fff3d6',13,.2); 
        with P(c,770,700,pop(q*3),-.1): text(c,'BANG!',0,60,170,RD,outline=6)
    else:
        q=(p-.42)/.58; meadow(c,t); soil(c,1210); [spudplant(c,150+i*260,1245,1.1,.04*math.sin(t*4+i)) for i in range(4)]
        for i in range(7): a=i*.9; circ(c,540+200*math.cos(a)*(.5+q),1190+60*math.sin(a),70*(1-q)+1,'#fff6e0',a=.8*(1-q))
        for w,al in((260,.25),(150,.3)): poly(c,[(540-w*.4,0),(540+w*.4,0),(540+w,1250),(540-w,1250)],'#fffbe0',a=al)
        pig(c,540+30*math.sin(t*4),lerp(1220,840,ease(q)),1.15,t=t,ghost=1,face='happy'); potato(c,770+30*math.sin(t*4),lerp(1110,730,ease(q)),.9,t)
def s_pay(c,t,d,p):
    c.set_source_rgba(*rgb('#3f7f72')); c.paint(); firs(c,1180,t*20,'#356b60',1.1); ground(c,1190,0,'#8fb85f','#5f8f45')
    A=(1.45+.08*math.sin(t*18),1.75) if p<.55 else(.5,1.2); gent(c,230,1335,1.65,1,'pain' if p<.55 else 'shock',((.3,.7),A))
    no=p>.55; B=((.9,2.6),(1.1,2.7+.2*math.sin(t*16))) if no else((.3,.7),(.4,1.0)); settler(c,850+(8*math.sin(t*22) if no else 0),1335,1.65,flip=-1,face='pain' if no else 'shock',arms=B)
    with P(c,280,400,.85*pop((p-.2)/.08),-.05): poly(c,[(-60,120),(-40,200),(20,120)],CR,9); rrect(c,-250,-130,500,260,40,CR,9); text(c,'$100!',0,70,200,NV)
    if no: 
        with P(c,810,400,.85*pop((p-.55)/.08),.06): poly(c,[(-10,110),(30,185),(70,110)],RD,9); rrect(c,-200,-120,400,240,40,RD,9); text(c,'NO!',0,72,200,CR)
def s_troops(c,t,d,p):
    if p<.48:
        q=p/.48; c.set_source_rgba(*rgb('#e0b26a')); c.paint(); rays(c,540,820,t,'#fff3cf',.3)
        with P(c,540,830,pop(q*3),.03*math.sin(t*5)):
            rrect(c,-340,-470,680,930,10,CR,11); text(c,'WANTED?',0,-300,150,RD); rrect(c,-230,-260,460,470,8,'#c9dfe0',8); c.save(); c.rectangle(-226,-256,452,462); c.clip(); settler(c,-10,620,1.6,face='shock'); c.restore(); text(c,'PIG SHOOTER',0,340,120,NV); flag(c,-60,365,130,'uk',t)
    else:
        off=t*170; meadow(c,t,off,top='#f2b98a',bot='#fff0cf')
        for i in range(4): x=((i*330+t*120)%1380)-200; trooper(c,x,1335,1.35,'us',ph=t*9+i*.6,pose='walk',tache=i%2,face='pain'); dust(c,x-60,1335,t+i,4)
        sign(c,'U.S. ARMY',540,400,560,130,'#2f4a7f',CR,pop((p-.48)/.08))
def s_ships(c,t,d,p):
    if p<.5:
        sky(c,'#6a86b0','#ffd9b0',900); hills(c,860,30,0,'#8a9ab0'); sea(c,900,t,'#2f6f8a','#5aa0b5')
        for i,(x,y,k,v) in enumerate(((840,880,.42,24),(330,900,.44,26),(880,1080,.56,34),(230,1110,.6,38),(600,1310,.78,46))): 
            u=clamp((p-i*.05)/.08); warship(c,x+(1-ease(u))*-700+(p-.25)*v*2,y,k,t,1,i)
        sign(c,'5 WARSHIPS',540,350,740,140,CR,NV,pop((p-.2)/.06))
    else:
        q=(p-.5)/.5; sky(c,'#6a86b0','#ffd9b0',900); sea(c,820,t,'#2f6f8a','#5aa0b5'); warship(c,790,960,.62,t,-1,1); 
        c.new_path(); c.move_to(0,1010); c.curve_to(400,1010,620,1100,700,1250); c.line_to(760,H); c.line_to(0,H); c.close_path(); fill(c,'#8fb85f',1,10)
        for i in range(7): x=70+(i%4)*165+(i//4)*80; trooper(c,x,1180+(i//4)*165,.92,'us',arms=((.2,.4),(.5,1.9)),face='shock' if (int(t*2)+i)%4==0 else 'pain',tache=i%2)
        cannon(c,640,1345,.8,1,-.25); sign(c,'461 SOLDIERS',540,350,740,140,'#2f4a7f',CR,pop(q/.1))
        if q>.45: sign(c,'1859',880,520,280,120,CR,NV,pop((q-.45)/.12),.05)
def s_admiral(c,t,d,p):
    sky(c,'#8fc4d0','#fff0cf',1000); sea(c,900,t,'#2f7f93','#58a9b5'); c.rectangle(0,1200,W,H); fill(c,'#c98d55'); [stroke(c,[(0,1200+i*60),(W,1200+i*60)],'#8a5a3a',7) for i in range(12)]
    for x in range(-20,1100,150): rrect(c,x,1060,30,150,6,'#fff3d6',7)
    rrect(c,-20,1035,1120,36,10,'#8a5a3a',8)
    warship(c,860,960,.4,t,-1,2)
    no=p>.42; A=((.9,2.5),(1.2,2.75+.22*math.sin(t*15))) if no else((.2,.4),(.4,1.1))
    if not no: 
        q=p/.42; gent(c,lerp(1250,880,ease(q*3)),1345,1.55,-1,'pain',((.3,.6),(1.5+.1*math.sin(t*20),1.6)),'#7a3f4f'); sign(c,'SEND TROOPS!',750,390,580,100,RD,CR,pop((q-.25)/.1),.05)
        admiral(c,300,1345,1.7,1,'ok',A)
    else:
        admiral(c,300,1345,1.7,1,'pain',A); q=(p-.42)/.58
        with P(c,730,600,pop(q*6),.02*math.sin(t*4)):
            for i,(a,b,r) in enumerate(((-150,20,130),(0,-70,160),(150,0,140),(40,80,150),(-90,90,120))): circ(c,a,b,r,CR,10)
            for a,b,r in((-150,20,126),(0,-70,156),(150,0,136),(40,80,146),(-90,90,116)): circ(c,a,b,r,CR)
            pig(c,-10,175,.6,t=t,face='happy',chew=1); text(c,'WAR',0,-55,130,RD)
        for i in range(2): circ(c,520-i*50,830+i*50,28-i*8,CR,7)
        if q>.3: stroke(c,[(600,545),(600+260*ease((q-.3)*5),545-95*ease((q-.3)*5))],INK,34); stroke(c,[(600,545),(600+260*ease((q-.3)*5),545-95*ease((q-.3)*5))],NV,20)
def s_party(c,t,d,p):
    if p<.4:
        q=p/.4; meadow(c,t,60,top='#b7a4d8',bot='#ffe6c0'); tent(c,200,1250,1.05); tent(c,880,1250,1.05); flag(c,60,560,220,'uk',t,680); flag(c,1020,560,-220,'us',t,680)
        trooper(c,330,1335,1.2,'uk',face='sleep' if q>.5 else 'ok',arms=((.2,.4),(.4,1.5))); trooper(c,750,1335,1.2,'us',flip=-1,face='sleep' if q>.7 else 'ok',arms=((.2,.4),(.4,1.5)))
        n=min(12,1+int(q*13))
        with P(c,540,430,1+.06*abs(math.sin(q*13*math.pi))): rrect(c,-240,-130,480,260,24,CR,10); rrect(c,-240,-130,480,54,20,RD,9); text(c,'YEAR %d'%n,0,80,140,NV)
    else:
        off=t*150; meadow(c,t,off,top='#ffb870',bot='#fff3cf')
        for i in range(9): x=i*135; yy=360+70*math.sin((i%4)/4*math.pi); poly(c,[(x,yy),(x+100,yy),(x+50,yy+100+8*math.sin(t*8+i))],[RD,CR,'#2f4a7f'][i%3],7)
        for i,(x,s,f) in enumerate(((200,'uk','smile'),(530,'us','smile'),(860,'uk','shock'))):
            h=abs(math.sin(t*7+i*1.1)); y=1335-110*h; trooper(c,x+20*math.sin(t*2+i),y,1.35,s,gun=0,face=f,arms=((.5,1.5),(.6,1.6)),tache=i==1)
            with P(c,x+20*math.sin(t*2+i),y,1.35,.05*math.sin(t*7+i)): poly(c,[(-62,-210),(66,-210),(84,-10),(50,12),(-50,12),(-80,-10)],'#d9b070',9); stroke(c,[(-56,-190),(60,-190)],'#a87a40',9); text(c,'SPUDS',0,-70,46,'#8a5a30')
            oval(c,x,1350,90*(1-.4*h),14,'#4f7a38',a=.5)
def s_kaiser(c,t,d,p):
    c.set_source_rgba(*rgb('#5a2f4a')); c.paint(); rays(c,540,700,t,'#c98ab0',.15); rrect(c,430,440,610,830,16,'#8fc9d0',12); [arcline(c,480+(i*137)%500,520+(i*211)%700,24,3.6,5.8,'#5f9fab',7) for i in range(12)]
    island(c,740,860,1.15,.05*math.sin(t*2)*0)
    u=ease((p-.5)/.16); A=(lerp(.7,1.6,u),lerp(1.5,1.75,u)); emperor(c,220,1560,2.15,1,'ok' if p<.5 else 'smile',((.2,.5),A)); hx,hy=hand_at(A,2.15,220,1560)
    if p<.5:
        b=math.sin(t*5); flag(c,475,480+18*b,190,'uk',t,150); flag(c,1005,480-18*b,-190,'us',t,150); text(c,'?',740,880+8*b,260,CR,outline=9)
    else: 
        z=pop((p-.52)/.12); flag(c,730,lerp(420,600,ease((p-.5)/.12)),260*max(.2,z),'us',t,270); [circ(c,730+d*60*z,880,16*(1-p)*2,CR,a=.7) for d in(-1,1)]
    if p<.5: sign(c,'1872',240,360,360,150,CR,NV,pop(p/.08))
def s_end(c,t,d,p):
    sky(c,'#8a7fc0','#ffc9a0'); circ(c,540,760,300,'#fff0c0',a=.6); firs(c,1150,0,'#5a5a8a',.8); ground(c,1160,0,'#6f9a55','#4f7a45')
    trooper(c,140,1335,1.4,'uk',arms=((.1,.2),(.5,2.7)),gun=0,face='sleep'); trooper(c,940,1335,1.4,'us',flip=-1,arms=((.1,.2),(.5,2.7)),gun=0,face='sleep')
    with P(c,540,1310,pop(p*5+.4)): 
        c.new_path(); c.arc(0,-300,190,math.pi,0); c.line_to(190,0); c.line_to(-190,0); c.close_path(); fill(c,'#c9ccd6',1,11); text(c,'R.I.P.',0,-300,130,NV); text(c,'PIG',0,-120,170,NV)
    for i in range(5): potato(c,400+i*70,1320,.75,i)
    pig(c,520+22*math.sin(t*3),770+22*math.sin(t*5),1.05,t=t,ghost=1,face='happy',chew=1); potato(c,735+22*math.sin(t*3),640+22*math.sin(t*5),.85,.3)
SCENES=[
("This pig almost started a war between Britain and America.",s_hook),
("He just wanted potatoes. But they grew in an American's garden, on an island both countries claimed.",s_spud),
("One shot. No more pig.",s_bang),
("The British company that owned him demanded 100 dollars. The farmer refused.",s_pay),
("Britain threatened to arrest him. So America sent soldiers.",s_troops),
("Then came five British warships. By August 1859, 461 Americans were facing them.",s_ships),
("The governor wanted troops ashore. His admiral refused to start a war over a pig.",s_admiral),
("So both sides stayed for 12 years, and threw parties together.",s_party),
("In 1872, Germany's emperor was asked to settle it. He picked America.",s_kaiser),
("The only casualty? This pig.",s_end)]
SFX=[(0,0,'whoosh',.5),(0,.56,'thud',.8),(1,.36,'whoosh',.5),(1,.68,'pop',.6),(1,.78,'pop',.6),(2,0,'thud',1),(2,.42,'whoosh',.5),(3,.2,'pop',.6),(3,.55,'thud',.7),(4,0,'thud',.5),(4,.48,'whoosh',.4),(5,.2,'pop',.5),(5,.5,'whoosh',.5),(6,.1,'pop',.5),(6,.42,'pop',.6),(6,.6,'whoosh',.6),(7,.4,'cheer',.35),(8,.52,'thud',.8),(9,.02,'thud',.6)]
