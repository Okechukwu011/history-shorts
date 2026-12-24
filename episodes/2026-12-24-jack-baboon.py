from art import *
TITLE='The Railway Signalman Who Was a Baboon #shorts'
DESCRIPTION='''Jack the baboon worked the railway signals at Uitenhage, South Africa, in the 1880s for signalman James Wide, who had lost both legs. Witnesses said he never failed.

Series: Animals with jobs.
Sources: Nature (1990 letter by E. G. Nisbet), Taihape Daily Times (1920), Mental Floss, TheCollector. The market, test and pay details come from later accounts.
Script, voice and animation made with AI.

#history #southafrica #shorts'''
TAGS=['history','jack the baboon','south africa','railway history','animals with jobs','history facts','weird history']
SOURCES=['https://www.nature.com/articles/347704a0.pdf','https://dynamic-rsnz.natlib.govt.nz/newspapers/TAIDT19200520.2.29','https://www.mentalfloss.com/article/559031/signalman-jack-baboon-worked-railroad-south-africa','https://www.thecollector.com/jack-baboon-signalman-railway/']
VOICE='bm_george'; SPEED=1.23; MOOD='playful'; SEED=11; HI='#7dffd0'
SAY={'1880s':'eighteen eighties'}
WIDE=dict(peg=True,shirt='#34506e',shorts='#4a4038',hair='#7a4a2a',tache=True,cap='#1f2f45')
R,B,Y,G='#cf3a2b','#2f7fb5','#f2b632','#4fa36b'
def veld(c,t,off=0,top='#3f8fa6',bot='#ffd9b0',gy=1180,sun=(820,430)):
    sky(c,top,bot); circ(c,*sun,95,'#fff3cf',a=.95); cloud(c,(200-t*16)%1500-200,420,1,'#ffece0'); cloud(c,(900-t*22)%1500-200,560,.75,'#ffece0')
    q=(off*.06)%1500
    for d in(0,1500): poly(c,[(d-q-100,1100),(d-q+60,830),(d-q+430,820),(d-q+560,960),(d-q+800,900),(d-q+1010,780),(d-q+1230,790),(d-q+1420,1100)],'#8b7fa3')
    hills(c,1040,24,off*.3,'#a9a06a',560); hills(c,1110,16,off*.5+200,'#8d9355',430)
    for i in range(3): aloe(c,(120+i*500-off*.8)%1500-200,gy+10,.62+.12*(i%2),.03*math.sin(t*2+i))
    ground(c,gy,off,'#d99a6c','#b06e47')
def sign(c,s,x,y,w,size,bg='#fff3d6',fg='#1f2f45',k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,16,bg,8); text(c,s,0,size*.37,size,fg)
def levers(c,x,y,act,p,cols=(R,B,Y),gap=130,L=330):
    """act = index of the lever being pulled, p = 0..1. Returns handles."""
    h=[lever(c,x+i*gap,y,lerp(.3,-.38,p if i==act else 0),q,L) for i,q in enumerate(cols)]
    frame_box(c,x-80,y-30,gap*(len(cols)-1)+160); return h
def s_hook(c,t,d,p):
    if p<.62:
        veld(c,t); track(c,1120,0,.8); x=lerp(140,1500,p/.62); 
        for i in range(2): carriage(c,x-470-i*440,1112,.75,t,None,'#8e2f28')
        loco(c,x,1112,.85,t)
        q=ease((t-.15)/.45); semaphore(c,120,1250,1.0,.75*q)
        pts=(R,B,Y); hp=(620+330*math.sin(lerp(.3,-.38,q)),1290-330*math.cos(lerp(.3,-.38,q)))
        h=levers(c,620,1290,0,q); baboon(c,390+14*(1-q),1320,1.75,hands=(h[0],h[0]),t=t,face='grin' if q>.8 else 'ok',look=-.05)
    else:
        u=(p-.62)/.38; sky(c,'#1f6f78','#7fc8b4'); rays(c,540,900,t,'#fff3cf',.22)
        baboon(c,430,1880,3.6,t=t,face='ok' if u<.45 else 'grin',look=.08*math.sin(t*3)); sign(c,'ANY GOOD?',540,420,680,140,R,'#fff3d6',pop(u/.2))
def s_wide(c,t,d,p):
    veld(c,t); track(c,1140,0,.9); loco(c,lerp(1500,960,ease(p*1.2)),1132,.8,t,-1,1-ease(p*1.2)*.9)
    rrect(c,70,300,22,900,4,'#6b4a35',6); rrect(c,548,300,22,900,4,'#6b4a35',6); rrect(c,40,250,560,150,12,'#fff3d6',9); text(c,'UITENHAGE',320,358,104,'#1f2f45')
    x=lerp(330,520,ease(p*1.1)); w=p<.85
    person(c,x,1310,1.75,t*6,'walk' if w else 'stand',arms=((.2,.4),(.75,.35)),**WIDE)
    hx=x+150+(8*math.sin(t*6) if w else 0); stroke(c,[(hx-32,1010),(hx,1308)],INK,24); stroke(c,[(hx-32,1010),(hx,1308)],'#8a5a35',13)
    if p<.42: sign(c,'1880s',830,560,360,150,'#1f2f45','#ffd23f',pop(p/.08),.04)
def s_market(c,t,d,p):
    sky(c,'#e98f6b','#ffe7b8'); hills(c,1040,30,300,'#c08a5a'); 
    for i,(x,q) in enumerate(((60,R),(400,'#2f7f7a'),(760,'#7a5a9a'))):
        for xx in(x,x+270): stroke(c,[(xx,1190),(xx,800)],'#6b4a35',16)
        for j in range(6): poly(c,[(x-20+j*52,740),(x+32+j*52,740),(x+34+j*52,840+8*math.sin(t*3+j)),(x-22+j*52,840+8*math.sin(t*3+j+1))],q if j%2 else '#fff3d6',5)
        rrect(c,x,1030,275,60,6,'#a8713f',7)
        for j in range(5): circ(c,x+35+j*50,1020,26,['#e2562f','#f2b632','#6f9a4b'][(i+j)%3],5)
    ground(c,1180,0,'#d9ab72','#b07b47'); X=lerp(-120,200,ease(p*1.15)); mv=1 if p<.8 else 0; ph=t*7*mv
    # cart, ox, then the leader in front
    with P(c,X-190,1290,1.0):
        rrect(c,-180,-250,330,130,8,'#a8713f',8); stroke(c,[(140,-140),(330,-170)],INK,20)
        circ(c,-20,-90,90,INK); circ(c,-20,-90,70,'#d9ab72')
        for i in range(8): a=X*.012+i*.785; stroke(c,[(-20,-90),(-20+74*math.cos(a),-90+74*math.sin(a))],'#6b4a35',11)
        circ(c,-20,-90,18,'#6b4a35',5)
    ox(c,X+90,1295,.85,ph); bx=X+500; hand=(bx-70,1060)
    stroke(c,[(X+330,1085),hand],INK,9); baboon(c,bx,1320,1.35,ph,mv,hands=(hand,None),t=t,face='ok')
    person(c,985,1320,1.4,flip=-1,pose='stand',face='shock' if p<.45 else 'smile',arms=((.2,.4),(.2,.4) if p<.45 else (1.2,1.9+.2*math.sin(t*9))),**WIDE)
    if p>.62: sign(c,'SOLD!',540,470,440,170,R,'#fff3d6',pop((p-.62)/.07),-.08)
def s_push(c,t,d,p):
    veld(c,t,t*620,'#f08f7a','#ffe3b0',1190,(260,470)); track(c,1300,t*620,1.1); x=600+18*math.sin(t*2)
    trolley(c,x,1290,1.4,t*13); 0
    with P(c,x-20,1172): person(c,0,236,1.35,pose='sit',face='smile',wave=t if p>.35 else None,arms=None if p>.35 else ((.6,1.2),(.6,1.2)),**WIDE)
    h=(x-206*1.4,1290-215*1.4); baboon(c,x-420,1305,1.5,t*11,1,hands=(h,(h[0]+6,h[1]+14)),t=t); dust(c,x-520,1295,t,6,'#ffe9cf')
def s_code(c,t,d,p):
    veld(c,t,0,'#2f7f9a','#ffe0b8'); track(c,1010,0,.8)
    loco(c,300+4*math.sin(t*9),1002,1.0,t,1,.15,whistle=1)
    q=p*3; n=min(2,int(q)); f=q-n; cols=(R,B,Y)
    for i in range(n+1):
        if f*(n+2)>i*.8: 
            with P(c,540+(i-n/2)*250,430,pop((f*(n+2)-i*.8)/.35),-.05+.05*i): rrect(c,-108,-62,216,124,60,'#ffffff',9); text(c,'TOOT',0,32,86,cols[n])
    a=ease((f-.45)/.3); h=levers(c,640,1300,n,a); tg=h[n]
    baboon(c,440+n*110,1330,1.5,hands=(tg,tg) if n<2 else (tg,tg),t=t,face='ok' if a<.9 else 'grin',look=-.12*(f<.4))
def s_panic(c,t,d,p):
    if p<.42:
        sky(c,'#d8574a','#ffd0a0'); rays(c,540,800,t,'#fff3cf',.2); ground(c,1230,0,'#d99a6c','#b06e47'); track(c,1250,0,1.2)
        def who(i,wx):
            b=8*math.sin(t*22+i*2); s=['#e8b48a','#8a5a3a','#f0c9a4'][i]
            circ(c,wx+b,-216,44,s,6); rrect(c,wx+b-50,-172,100,60,16,['#34506e','#7a5a9a','#2f7f7a'][i],6)
            for e in(-16,16): circ(c,wx+b+e,-224,12,'#fff',4); circ(c,wx+b+e,-224,4,INK)
            oval(c,wx+b,-192,10,13,INK)
            if i==1: rrect(c,wx+b-58,-262,116,14,6,'#2a2f36',4); rrect(c,wx+b-32,-300,64,42,4,'#2a2f36',4)
            else: oval(c,wx+b,-256,46,20,'#4a2a1c',5); circ(c,wx+b,-280,18,'#4a2a1c',5)
        carriage(c,540,1242,1.8,t,who,'#2f6b4f')
        for i in range(3): text(c,'!',210+i*325,560-14*abs(math.sin(t*9+i)),190,'#fff3d6',outline=10)
    else:
        u=(p-.42)/.58; veld(c,t); q=0
        h=levers(c,560,1300,9,0); baboon(c,330,1330,1.5,hands=(None,None),t=t,face='ok',look=.06*math.sin(t*4))
        for i,x in enumerate((840,985)):
            x=x+lerp(300,0,ease(u*3)); person(c,x,1320+i*8-0,1.45,t*8,'walk' if u<.3 else 'stand',flip=-1,face='ok',tache=i==0,trousers=True,shirt=['#3a3f52','#6a4638'][i],shorts=['#2b2f3d','#4a332a'][i],hair=['#8d8d8d','#2a1a12'][i],arms=((.3,.6),(.6,1.9+.12*math.sin(t*10+i))))
            bowler(c,x-11,1320+i*8-1.45*445,1.4,['#2a2f36','#4a332a'][i]); rrect(c,x-172,790+i*70,80,104,6,'#fff3d6',6); [stroke(c,[(x-158,816+i*70+j*22),(x-108,816+i*70+j*22)],INK,5) for j in range(3)]
        sign(c,'THE TEST',540,440,620,150,'#1f2f45','#ffd23f',pop((u-.15)/.1))
def s_test(c,t,d,p):
    q=p*4; n=min(3,int(q)); f=q-n; i=[1,0,2,1][n]; cols=(R,B,Y); sky(c,['#24566e','#5c3a66','#24666a','#6a4a2a'][n],['#7fc0c8','#e09ab0','#a0dcb0','#ffcf80'][n]); rays(c,540,850,t,'#fff3cf',.14)
    ground(c,1200,0,'#8a5f45','#5f3f2e'); a=ease((f-.2)/.3)
    h=levers(c,560,1300,i,a,gap=170,L=400); tg=h[i]; baboon(c,[430,320,600,430][n],1330,1.75,hands=(tg,tg),t=t,face='grin' if f>.5 else 'ok')
    if f<.5: 
        with P(c,540,430,pop(f/.15),.04*math.sin(t*30)): rrect(c,-190,-85,380,170,80,'#ffffff',10); text(c,'TOOT!',0,46,124,cols[i])
    for j in range(4):
        x=240+j*200; circ(c,x,640,58,'#fff3d6',8)
        if j<n or(j==n and f>.5): 
            with P(c,x,640,pop((f-.5)/.15) if j==n else 1): stroke(c,[(-28,2),(-6,26),(32,-24)],'#2f9a5a',18)
def s_pay(c,t,d,p):
    sky(c,'#f2b84a','#ffe9b0'); rays(c,540,850,t,'#fff7d8',.5); ground(c,1230,0,'#2f7f7a','#1f5a58')
    baboon(c,470,1330,2.0,t=t,face='grin' if p>.12 else 'ok',cap='#1f2f45',badge='No.',look=.05*math.sin(t*4),hands=(None,(610,1000)))
    if p>.4:
        for i in range(5):
            q=clamp((p-.4)*9-i*.35); y=lerp(300,1290-i*34,q*q); oval(c,190+6*math.sin(i*2),y,74,24,'#f2b632',7) if q>0 else 0
    if p>.66:
        k=pop((p-.66)/.06)
        with P(c,850,1300,2.1*k,.04*math.sin(t*5)):
            rrect(c,-24,-250,48,100,10,'#cfe6d8',8); rrect(c,-60,-170,120,190,24,'#cfe6d8',8); rrect(c,-54,-78,108,92,18,'#b8651e'); w=5*math.sin(t*6); poly(c,[(-54,-78+w),(54,-78-w),(54,-40),(-54,-40)],'#b8651e'); rrect(c,-54,-88,108,16,8,'#fff6e0'); text(c,'BEER',0,-10,44,'#fff3d6')
def s_end(c,t,d,p):
    veld(c,t,0,'#4a3f7a','#ff9f6a',1180,(540,lerp(820,900,p))); track(c,1110,0,.8); x=lerp(1500,-900,clamp((p-.05)/.85))
    loco(c,x,1102,.85,t,-1); [carriage(c,x+470+i*440,1102,.75,t) for i in range(2)]
    semaphore(c,95,1270,1.0,.75*ease(p*6)); trolley(c,400,1310,1.35,0)
    with P(c,400,1192): person(c,0,227,1.3,pose='sit',face='smile',arms=((.5,1.1),(1.0,1.9)),**WIDE)
    baboon(c,835,1330,1.55,t=t,face='grin' if p>.6 else 'ok',cap='#1f2f45',flip=-1,look=.04*math.sin(t*3),talk=0)
    if p>.42: sign(c,'0 FAILURES',500,430,760,170,'#1f2f45','#7dffd0',pop((p-.42)/.06))
SCENES=[
("A baboon once ran the signals on a real railway. But was he any good?",s_hook),
("In 1880s South Africa, signalman James Wide had lost both legs.",s_wide),
("The story goes, he saw a baboon leading an ox cart at a market, and bought him.",s_market),
("Every day, Jack the baboon pushed him to work.",s_push),
("Drivers whistled a code for each signal. Jack learned it, and started pulling the levers himself.",s_code),
("Passengers were horrified! So the bosses gave him a test.",s_panic),
("Whistle, right lever. Whistle, right lever. Every time.",s_test),
("He reportedly got a staff number, a small wage, and half a bottle of beer a week.",s_pay),
("He did it for years. Witnesses said he never failed. So, yes.",s_end)]
SFX=[(0,.08,'thud',.5),(0,.62,'pop',.4),(1,.02,'whoosh',.3),(2,.62,'thud',.5),(3,.05,'whoosh',.4),(4,.02,'honk',.2),(4,.35,'honk',.2),(4,.68,'honk',.2),(5,.02,'honk',.3),(5,.5,'pop',.4),(6,.1,'thud',.5),(6,.35,'thud',.5),(6,.6,'thud',.5),(6,.85,'thud',.5),(7,.4,'pop',.4),(7,.66,'pop',.4),(8,.42,'pop',.45),(8,.6,'cheer',.2)]
