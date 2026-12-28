from art import *
TITLE='The King Who Made Gold Cheap #shorts'
DESCRIPTION='''Cairo, Egypt, 1324: Mansa Musa, ruler of the Mali Empire in West Africa, gave away and spent so much gold that its price fell. On the way home he had to borrow from the city's merchants.

Series: Money gone wrong in history.
Sources: the 14th-century writer al-Umari (Boston University African Studies Center; Digital History, University of Houston), World History Encyclopedia, National Geographic, South African History Online, the British Library. Historians still debate how big the price drop was.
Script, voice and animation made with AI.

#history #africa #shorts'''
TAGS=['history','mansa musa','mali empire','african history','gold','cairo','1324','history facts']
SOURCES=['https://www.bu.edu/africa/outreach/teachingresources/history/ancient-to-medieval-history/k_o_mali','https://www.digitalhistory.uh.edu/active_learning/explorations/1492/mansa_musa_visit.cfm','https://www.worldhistory.org/Mansa_Musa_I/','https://education.nationalgeographic.org/resource/mansa-musa-musa-i-mali/','https://sahistory.org.za/article/summary-kingdom-mali-and-city-timbuktu-14th-century','https://www.bl.uk/stories/blogs/posts/african-kings-on-medieval-and-renaissance-maps','https://en.wikipedia.org/wiki/Mansa_Musa']
VOICE='am_michael'; SPEED=1.17; MOOD='wonder'; SEED=1324; HI='#7ff0d8'
SAY={'1375':'thirteen seventy-five','1324':'thirteen twenty-four','Mansa Musa':'Mahnsa Moosa','Musa':'Moosa','Mali':'Mahlee'}
CR,NV,RD,TL='#fff3d6','#23304a','#c4372f','#1f7f7a'
def sign(c,s,x,y,w,size,bg=CR,fg=NV,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def musa(c,x,y,k,**kw): robed(c,x,y,k,skin='#8f5a3a',robe='#fdf6e3',trim='#e8a321',head='crown',beard='#241812',**kw)
def day(c,t,off=0,gy=1190,top='#3fb0b8',bot='#ffe6b0'):
    sky(c,top,bot); circ(c,860,360,85,'#fff6cf'); cairo_city(c,gy,off); ground(c,gy,off*1.6,'#e0ac6a','#b98246')
def rain(c,t,n,x0,x1,y1,seed=1,v=1.1,r0=30):
    r=random.Random(seed)
    for i in range(n):
        q=(t*v+r.random())%1; x=r.uniform(x0,x1); dinar(c,x,lerp(-60,y1,q*q*.6+q*.4),r0*r.uniform(.8,1.3),t*8+i,i)
def s_hook(c,t,d,p):
    if p<.58:
        sky(c,'#157a80','#ffd98a'); rays(c,540,820,t*2,'#fff3cf',.25); cairo_city(c,1190,60); ground(c,1190,0,'#e0ac6a','#b98246')
        goldpile(c,540,1420,1250,480,t); a=1.45+.55*math.sin(t*9); b=1.45-.55*math.sin(t*9)
        musa(c,540,1130,1.55,face='smile',arms=((-b,-b-.5),(a,a+.5)))
        r=random.Random(4)
        for i in range(26):
            q=(t*1.0+r.random())%1; s=r.choice([-1,1]); vx=r.uniform(120,620)*s; dinar(c,540+s*130+vx*q,680-r.uniform(500,900)*q*1.6+1500*q*q,34*r.uniform(.8,1.3),t*9+i,i)
    else:
        q=(p-.58)/.42; c.set_source_rgba(*rgb(TL)); c.paint(); rays(c,540,800,t,'#7ff0d8',.16); goldpile(c,540,1330,980,560,t,9)
        with P(c,560,560,pop(q/.2),.09*math.sin(t*9)):
            poly(c,[(-370,0),(-270,-130),(370,-130),(370,130),(-270,130)],RD,12); circ(c,-275,0,24,TL,8); text(c,'CHEAP!',55,72,195,CR)
        stroke(c,[(285,555),(200,700),(330,860)],INK,9)
def s_camels(c,t,d,p):
    off=t*230; day(c,t,off*.5); 
    for i in range(4):
        x=(i*560+t*150)%2240-420; camel(c,x,1335,1.12,t*8+i*1.3,rug=['#c4372f','#7a3f8f','#1f7f7a','#c4372f'][i])
    dust(c,200,1335,t,7); dust(c,760,1335,t+.5,7); sign(c,'CAIRO',540,350,430,150,CR,NV,pop(p/.1))
def s_gift(c,t,d,p):
    c.set_source_rgba(*rgb('#3d3a78')); c.paint()
    for i in range(4): x=135+i*270; rrect(c,x-105,330,210,870,105,'#5a55a0',9); rrect(c,x-70,400,140,800,70,'#2c2a5c',6)
    ground(c,1190,0,'#b96a4a','#8a4632')
    for i,(x,ro,hc) in enumerate(((150,'#c4372f','#fff3d6'),(480,'#2f8f6a','#ffd9a0'),(810,'#d9862f','#e8f0f0'))):
        h=.12+i*.23; u=(p-h)/.14; got=u>=1; sq=18*math.sin(clamp((p-h-.14)/.1)*math.pi)
        A=(.75,1.6) if got else (.8,1.9); robed(c,x,1335+sq,1.4,face='smile' if got else ('shock' if u>0 else 'ok'),arms=(A,A),robe=ro,hcol=hc)
        f=1; hx,hy=hand_at(A,1.4,x,1335,f)
        if u>0: sack(c,hx-f*40,lerp(150,hy+70+sq,min(1,u)**2),1.1,.06*math.sin(t*20) if not got else 0)
        if got and u<2.6: [dinar(c,hx+40*(j-2)*(u-1)*2,hy-120-190*math.sin((u-1)/1.6*math.pi)+j*8,24,t*9+j) for j in range(5)]
def s_shop(c,t,d,p):
    day(c,t,300,top='#f0a35a',bot='#ffe9b8')
    A=(1.5+.25*math.sin(t*10),2.2+.3*math.sin(t*10)); robed(c,800,1290,1.55,flip=-1,face='smile',arms=((.5,1.2),A),robe='#7a3f8f',hcol='#ffd45a')
    rrect(c,560,1060,520,290,8,'#a8653a',9); [stroke(c,[(560+i*104,1064),(560+i*104,1346)],'#7a4528',7) for i in range(1,5)]
    goldpile(c,860,1066,360*min(1,.35+p),lerp(60,250,p),t,3)
    for x in(560,1062): rrect(c,x-13,560,26,800,6,'#8a5a3a',7)
    for i in range(6): x=520+i*98; poly(c,[(x,500),(x+98,500),(x+98,610),(x+49,650),(x,610)],[TL,CR][i%2],7)
    robed(c,270,1335,1.55,face='smile',arms=((.9,1.5),(.9,1.5)),skin='#7a4a2e',robe='#e0b040',trim='#7a3f8f',head='cap',hcol='#7a3f8f',beard='#241812')
    hx,hy=hand_at((.9,1.5),1.55,270,1335); n=1+int(p*6)
    for i in range(n): rrect(c,hx-105+5*math.sin(t*6+i)*i*.5,hy-40-i*46,190,44,12,['#c4372f','#1f7f7a','#fff3d6','#d9862f','#7a3f8f','#3f6fae','#c4372f'][i],7)
    for i in range(5): q=(t*1.3+i/5)%1; dinar(c,lerp(440,800,q),1000-420*math.sin(q*math.pi)*.8,30,t*9+i)
def s_price(c,t,d,p):
    c.set_source_rgba(*rgb('#8f2430')); c.paint(); rays(c,900,1200,t,'#d43d4a',.4)
    X=[0,230,430,630,830,1090]; Y=[560,740,920,1100,1270,1270]
    for i in range(5): c.rectangle(X[i],Y[i],X[i+1]-X[i]+2,H-Y[i]); fill(c,'#5e1522' if i%2 else '#6e1b28'); stroke(c,[(X[i],Y[i]),(X[i+1],Y[i])],'#ffb3a0',10)
    u=clamp(p/.9)*4; i=min(3,int(u)); q=u-i; cx=[115,330,530,730,935]; x=lerp(cx[i],cx[i+1],q); y=lerp(Y[i],Y[i+1],q)-150*4*q*(1-q)*.8-88
    dinar(c,x,y,88,0,x/88); sign(c,'GOLD PRICE',670,380,720,150,CR,NV,pop(p/.12))
def s_who(c,t,d,p):
    if p<.56:
        c.set_source_rgba(*rgb('#c9641f')); c.paint(); rays(c,540,900,t,'#ffd45a',.4); 
        A=(1.2,2.3); x,y=500,1790+8*math.sin(t*5); musa(c,x,y,2.35,face='smile',arms=((.3,.9),A)); hx,hy=hand_at(A,2.35,x,y); g=80+4*math.sin(t*8); circ(c,hx+20,hy-70,g,'#f2b632',9); circ(c,hx-8,hy-98,20,'#fff3c0')
        sign(c,'MANSA MUSA',540,300,860,150,CR,NV,pop((p-.16)/.08)); 
        if p>.36: sign(c,'RULER OF MALI',560,455,600,96,TL,CR,pop((p-.36)/.08),.03)
        if p<.17: sign(c,'1324',540,300,420,190,NV,'#ffd45a',pop(p/.04))
    else:
        off=t*200; sky(c,'#f07a4a','#ffe0a0'); circ(c,300,560,120,'#fff0b8'); dunes(c,980,off); ground(c,1200,off*1.5,'#d48f45','#b0702f')
        camel(c,230,1330,1.1,t*8); musa(c,720,1335,1.3,ph=t*8,pose='walk',face='smile',arms=((.3,.7),(1.4,1.6))); dust(c,150,1335,t,6)
        q=(p-.56)/.44; x=lerp(1000,860,q); rrect(c,x-12,520,24,320,6,'#8a5a3a',7); poly(c,[(x-250,430),(x+70,430),(x+150,505),(x+70,580),(x-250,580)],CR,9); text(c,'MECCA',x-60,545,115,NV)
def s_years(c,t,d,p):
    day(c,t,520,top='#7a6fc0',bot='#ffd0a0'); yr=1324+min(12,int(p/.62*13)); goldpile(c,330,1335,620,330,t,6)
    robed(c,790,1335,1.65,flip=-1,face='ok' if p<.5 else 'sleep',arms=((.2,.5),(.35,1.3)),robe='#3f6fae',hcol='#fff3d6',long=lerp(0,150,clamp(p/.62)),beard='#3a2417' if p<.3 else '#a8a0a0')
    with P(c,540,380,1+.06*abs(math.sin(p/.62*13*math.pi)) if p<.62 else 1): rrect(c,-230,-120,460,230,24,CR,10); rrect(c,-230,-120,460,50,20,RD,9); text(c,str(yr),0,88,165,NV)
    if p>.6: sign(c,'STILL CHEAP',330,900,560,120,RD,CR,pop((p-.6)/.1),-.07)
def moth(c,x,y,t,k=1):
    f=abs(math.sin(t*22))
    with P(c,x,y,k,.2*math.sin(t*5)): [oval(c,d*26*max(.3,f),-8,30*max(.3,f),24,'#d9cbb0',5) for d in(-1,1)]; oval(c,0,0,9,24,'#8a7a66',4)
def s_broke(c,t,d,p):
    off=max(0,.45-p)*d*260; day(c,t,900-off,top='#8fb0c0',bot='#ffe6c0'); w=p<.4
    camel(c,210-off*.3,1335,1.12,t*7 if w else 0,load=0,walk=1 if w else 0,face='sad')
    x=690-off*.3
    if p<.5: musa(c,x,1335,1.6,ph=t*7 if w else 0,pose='walk' if w else 'stand',face='pain',arms=((.1,.3),(.3,.6)))
    else:
        A=(1.2,1.6); musa(c,x,1335,1.6,face='shock',arms=((.6,1.2),A)); hx,hy=hand_at(A,1.6,x,1335); sh=.12*math.sin(t*26)
        sack(c,hx+10,hy-60,1.25,math.pi+sh,0); q=(p-.5)/.5; moth(c,hx+40+30*math.sin(t*6),hy+190-520*q,t,1.6)
    if p>.5: sign(c,'OUT OF GOLD',540,350,680,140,RD,CR,pop((p-.5)/.08))
def s_borrow(c,t,d,p):
    if p<.55:
        q=p/.55; day(c,t,1100,top='#3f8fb0',bot='#ffe0b0'); u=ease((q-.45)/.25)
        A=(1.1,1.75); robed(c,860,1335,1.65,flip=-1,face='smile',arms=((.3,.6),(lerp(.5,1.35,u),lerp(1.3,1.6,u))),robe='#7a3f8f',hcol='#ffd45a'); musa(c,240,1335,1.65,face='ok',arms=((1.1,1.8),A))
        hx,hy=hand_at((1.35,1.6),1.65,860,1335,-1); sack(c,lerp(hx+190,hx-30,u),lerp(hy+150,hy+40,u),.72,.08*math.sin(t*8))
        sign(c,'KING',240,350,280,110,CR,NV,pop(q/.1)); sign(c,'LENDER',850,350,380,110,NV,'#ffd45a',pop((q-.1)/.1),.03)
    else:
        q=(p-.55)/.45; c.set_source_rgba(*rgb('#4b2a5e')); c.paint(); rays(c,540,700,t,'#c98af0',.14); L=lerp(120,900,ease(q*1.4))
        rrect(c,170,390,520,L,6,CR,10); 
        c.save(); c.rectangle(160,390,540,L-20); c.clip(); text(c,'I.O.U.',430,570,170,RD); text(c,'INTEREST',430,690,100,NV); [stroke(c,[(230,760+i*62),(630-(i*83)%170,760+i*62)],'#b8a684',15) for i in range(9)]; c.restore()
        rrect(c,130,350,600,64,30,'#e3c98f',9); rrect(c,130,390+L-30,600,60,28,'#e3c98f',9)
        musa(c,895,1550,1.9,flip=-1,face='shock',arms=((1.0,2.7),(1.0,2.7+.05*math.sin(t*20))))
def mapbg(c,t):
    c.set_source_rgba(*rgb('#6b4a35')); c.paint(); rrect(c,40,240,1000,1240,20,'#f0dcae',12)
    c.save(); c.rectangle(50,250,980,1220); c.clip()
    c.new_path(); c.move_to(40,240); c.line_to(1040,240); c.line_to(1040,470); c.curve_to(860,560,760,430,600,520); c.curve_to(420,600,330,480,230,640); c.curve_to(150,800,170,1000,40,1100); c.close_path(); fill(c,'#7fbfc4',1,8)
    for i in range(12): x=90+(i*173)%880; y=290+(i*61)%190; arcline(c,x+5*math.sin(t*3+i),y,20,3.5,5.9,'#4f959c',6)
    for i in range(8): a=i*math.pi/4; stroke(c,[(860,1330),(860+1500*math.cos(a+.2),1330+1500*math.sin(a+.2))],'#c9a86a',3)
    for x,y in((880,640),(960,700),(330,720),(170,1290),(930,1010)): poly(c,[(x-40,y),(x-40,y-50),(x,y-90),(x+40,y-50),(x+40,y)],'#d9705a',6); rrect(c,x-10,y-34,20,34,8,INK)
    c.restore()
def mapking(c,t,x,y,k,face='smile',back=(.5,1.1)):
    oval(c,x,y+4*k,190*k,40*k,RD,8); A=(1.35,1.9); musa(c,x,y,k,face=face,arms=(back,A),lap=True); hx,hy=hand_at(A,k,x,y+150*k); circ(c,hx+10*k,hy-62*k,50*k,'#f2b632',9); circ(c,hx-8*k,hy-78*k,13*k,'#fff6cf'); arcline(c,hx+10*k,hy-62*k,(66+6*math.sin(t*6))*k,3.6,5.8,'#fff3c0',6)
def s_map(c,t,d,p):
    z=1+.28*ease(p)
    with P(c,540-540*z,900-900*z,z): mapbg(c,t); mapking(c,t,520,1200,1.45)
    if p<.45: sign(c,'1375',540,360,420,130,NV,'#ffd45a',pop(p/.08))
def s_end(c,t,d,p):
    c.set_source_rgba(*rgb('#f0dcae')); c.paint(); [stroke(c,[(540,900),(540+1500*math.cos(i*.785+.2),900+1500*math.sin(i*.785+.2))],'#dcc088',5) for i in range(8)]
    q=ease((p-.12)/.35); mapking(c,t,560,1310,2.0,'ok' if p<.4 else 'smile',(-.9,-1.5))
    with P(c,lerp(420,205,q),900,.6+.4*q,-.12+.05*math.sin(t*12)): rrect(c,-150,-100,300,200,8,'#ffffff',10); text(c,'I.O.U.',0,48,130,RD)
SCENES=[
("This king gave away so much gold, gold got cheaper.",s_hook),
("Dozens of camels hauled it into Cairo.",s_camels),
("Reportedly, every royal official got a load of it.",s_gift),
("His people went shopping, and the traders made a fortune.",s_shop),
("With gold everywhere, its price sank.",s_price),
("This was 1324. He was Mansa Musa, ruler of Mali, just passing through on his way to Mecca.",s_who),
("But on his way home, Musa stopped in Cairo again. His gold had run out.",s_broke),
("So the king who flooded the city with gold had to borrow from its merchants, at painful interest.",s_borrow),
("Twelve years later, gold was reportedly still cheap.",s_years),
("By 1375, a famous map showed him holding a big golden ball.",s_map),
("It left out the loan.",s_end)]
SFX=[(0,.0,'whoosh',.5),(0,.58,'pop',.7),(1,.02,'pop',.5),(2,.26,'thud',.8),(2,.49,'thud',.8),(2,.72,'thud',.8),(3,.05,'whoosh',.4),(4,.22,'thud',.6),(4,.45,'thud',.7),(4,.67,'thud',.8),(4,.9,'thud',1),(5,.01,'pop',.5),(5,.16,'pop',.5),(5,.56,'whoosh',.4),(6,.5,'whoosh',.5),(6,.51,'thud',.6),(7,.3,'pop',.4),(7,.55,'whoosh',.6),(8,.6,'thud',.8),(9,.02,'pop',.5),(10,.2,'whoosh',.6)]
