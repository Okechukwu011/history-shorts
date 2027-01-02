from art import *
TITLE='The Chess Robot That Beat Napoleon #shorts'
DESCRIPTION='''Vienna, 1809: a chess-playing machine called the Turk, built by Wolfgang von Kempelen around 1770 for Empress Maria Theresa, beat Napoleon Bonaparte. It toured Europe and America for decades before its secret was told in full.

Series: Great hoaxes in history.
Sources: History.com, American Heritage, Jefferson Magazine (Thomas Jefferson University), Linda Hall Library, JSTOR Daily.
Script, voice and animation made with AI.

#history #chess #shorts'''
TAGS=['history','chess','napoleon','mechanical turk','automaton','hoax','benjamin franklin','history facts']
SOURCES=['https://www.history.com/articles/how-a-phony-18th-century-chess-robot-fooled-the-world','https://americanheritage.com/echec','https://magazine.jefferson.edu/issues/summer-2022/automaton-chess-player.html','https://www.lindahall.org/about/news/scientist-of-the-day/wolfgang-von-kempelen','https://daily.jstor.org/before-deep-blue-the-automaton-chess-player','https://en.wikipedia.org/wiki/Mechanical_Turk']
VOICE='bf_emma'; SPEED=1.17; MOOD='tense'; SEED=1770; HI='#8ff0c0'
SAY={'1809':'eighteen oh nine','1857':'eighteen fifty-seven'}
CR,RD,GD,DG,LT='#fbeecb','#c4372f','#f2b632','#1f4a44','#fbeecb'
def sign(c,s,x,y,w,size,bg=CR,fg=INK,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,9); text(c,s,0,size*.37,size,fg)
def room(c,t): hall(c,'#1f4a44','#275a52','#d9a441','#e8d3a4','#a86a48')
def cogs(c,t,dim=0):
    c.rectangle(-320,-300,640,300); fill(c,'#3a2018')
    for x,y,r,s in((-230,-190,66,1),(-130,-110,58,-1),(-40,-210,62,1),(50,-110,66,-1),(150,-205,62,1),(240,-105,64,-1)): cog(c,x,y,r,t*1.6*s+x,'#e0a93a' if s>0 else '#c9763a')
def sitter(c,x,y,k,t,face='ok',arms=((1.2,1.9),(1.3,1.7)),flip=1,wave=None):
    """Chess player squeezed into the box, on a sliding seat. x,y = floor of the box."""
    with P(c,x,y,k,0,flip):
        rrect(c,-62,-66,110,26,8,'#c98d35',7); [circ(c,d,-28,15,'#8a8f96',6) for d in(-44,30)]
        person(c,0,130,1,0,'sit',face=face,arms=arms,shirt='#e8703a',shorts='#3f4a7a',hair='#5a2f1c',trousers=True,tache=True,wave=wave)
def s_hook(c,t,d,p):
    room(c,t); rays(c,430,700,t*2,'#ffd98a',.16)
    q=clamp((p-.12)/.16); q2=ease(q); hit=max(0,1-abs(p-.28)/.08)
    hx,hy=lerp(150,60,q2),lerp(-640,-440,q*q); pcs=[z for z in SETUP if z[2]!='king' ]
    chessbox(c,400,1345+6*math.sin(t*50)*hit,1.18,t,(hx,hy),('queen','#3a2a3c'),head=.05*math.sin(t*6),look=1,brow=1,glow=.6+.4*math.sin(t*12),jaw=5*abs(math.sin(t*9)),pieces=pcs)
    if p>.28: star=pop((p-.28)/.1); [stroke(c,[(470+80*math.cos(a)*star,880+50*math.sin(a)*star),(470+150*math.cos(a)*star,880+95*math.sin(a)*star)],'#ffe27a',12) for a in [i*.628+.3 for i in range(10)]] if p<.5 else None
    j=8*math.sin(t*26) if p>.28 else 0; u=ease((p-.28)/.12); napoleon(c,925+j,1400,1.42,-1,'shock' if p>.2 else 'ok',((-1.2*u-.2,-2.5*u-.3),(1.3*u+.2,2.6*u+.3+.15*math.sin(t*14)*u)),hatup=36*abs(math.sin(t*7))*u,tilt=.12*math.sin(t*9)*u)
    a=ease((p-.3)/.1)*1.5; chessman(c,800,1000+(190*ease((p-.3)/.25)),1.1,'king',CR,a*1.2)
    sign(c,'NAPOLEON',855,455,380,92,RD,CR,pop(p/.14+.3),.04)
def s_cheat(c,t,d,p):
    room(c,t)
    if p<.56:
        q=p/.56; u=ease((q*3)%1*1.6); n=int(q*3); tgt=[(-20,-372),(70,-378),(-60,-360)][min(n,2)]
        px,py=lerp(200,tgt[0],u),lerp(-350,tgt[1],u)-90*math.sin(u*3.14)
        chessbox(c,360,1345,1.2,t,(160,-470),head=.13*math.sin(t*15),look=1,brow=1,pieces=[z for z in SETUP if z[2]!='knight']+[(px,py,'knight',CR)])
        gx,gy=360+1.2*px,1345+1.2*(py-60)
        X,Y,K=900,1400,1.42; (ex,ey),(mx,my)=reach(0,-333,(X-gx)/K,(gy-Y)/K,62,58,1)
        arm2=(math.atan2(ex,ey+333),math.atan2(mx-ex,my-ey)); napoleon(c,X,Y,K,-1,'smile',((.2,.4),arm2),tilt=.04*math.sin(t*6))
        sign(c,'ILLEGAL MOVE!',540,190,820,130,RD,CR,pop((q*3%1)/.25),-.03)
    else:
        q=(p-.56)/.44; u=ease(q*2.4); hx=lerp(-170,290,u); hy=-420+20*math.sin(u*3)
        chessbox(c,360,1345+8*math.sin(t*45)*(1-q),1.2,t,(hx,hy),head=.06,look=1,brow=1,glow=1,pieces=[])
        napoleon(c,920,1400,1.42,-1,'shock',((-1.2,-2.4),(1.2,2.5+.2*math.sin(t*14))),hatup=60*q,tilt=.2)
        kinds=['king','knight','rook','pawn','queen','pawn','pawn','rook','knight','pawn']
        for i,z in enumerate(kinds):
            v=clamp(q*1.5-i*.035); 
            if v<=0: continue
            x=300+40*i+v*(90+((i*97)%7)*120-250*(i%3==0)); y=880-900*v*(1+.1*(i%4))+1250*v*v; chessman(c,x,y,1+1.3*v,z,CR if i%2 else '#3a2a3c',v*(5+i%4)*(1 if i%2 else -1))
def s_1809(c,t,d,p):
    sky(c,'#f2a65a','#ffe9c0',1100); cloud(c,250+t*20,520,1); cloud(c,860+t*14,640,.7); schloss(c,540,1120,1.0); ground(c,1110,0,'#8fae62','#5f8045'); rrect(c,0,1230,W,200,0,'#e6cf9c')
    x=lerp(430,640,p); j=4*abs(math.sin(t*16)); chessbox(c,x,1400-j,.78,t,head=.06*math.sin(t*8),look=-1); courtier(c,x-345,1420,1.12,1,'pain',((1.2,1.6),(1.3,1.6)),ph=t*9,pose='walk')
    sign(c,'1809',540,360,520,230,CR,RD,pop(p/.25+.2),-.04)
def s_vienna(c,t,d,p):
    hall(c,'#a8486a','#b85a7c','#f2c766','#f0dcb4','#c98a7a')
    q=ease((p-.3)/.3); chessbox(c,470,1330,.95,t,(150+20*math.sin(t*4),-470),head=.1*math.sin(t*3),look=-1 if p<.75 else 1)
    with P(c,470+620*q,1330-620*q*(1-q)*1.6,.95,.5*q):
        if q<1:
            w=14*math.sin(t*8); c.new_path(); c.move_to(-90,-850); c.curve_to(0,-900,60,-880,100,-840); c.curve_to(190,-560,250,-440,370+w,-20); c.line_to(250,-44); c.line_to(120+w,-10); c.line_to(0,-44); c.line_to(-130+w,-10); c.line_to(-250,-44); c.line_to(-370+w,-20); c.curve_to(-250,-440,-190,-560,-90,-850); c.close_path(); fill(c,'#e9dfee',1,10); [stroke(c,[(a*.35,-760),(a+w,-60)],'#bfaecb',8) for a in(-230,-90,60,210)]
    empress(c,880,1400,1.25,-1,t,'shock' if p>.42 else 'ok',1)
    courtier(c,130,1400,1.3,1,'smile',((.3,.6),(1.4+.5*q,1.7+.8*q)),'#2f6f8a')
    sign(c,'VIENNA, 1770',540,310,720,130,CR,RD,pop(p/.14),-.03)
def s_doors(c,t,d,p):
    room(c,t); rays(c,540,1000,t,'#ffd98a',.12); z=1.24
    dr=tuple(clamp((p-.08-i*.17)/.12) for i in range(3))
    chessbox(c,560,1345,z,t,(170,-400),head=.03*math.sin(t*3),look=math.sin(t*2),doors=dr,inside=lambda c:cogs(c,t))
    courtier(c,105,1440,1.3,1,'smile',((.3,.6),(1.3,1.9+.1*math.sin(t*5))),'#8a3f5c'); hx,hy=hand_at((1.3,1.9+.1*math.sin(t*5)),1.3,105,1440); candle(c,hx+4,hy+6,.95,t)
    if p>.55: sign(c,'JUST CLOCKWORK?',540,180,800,110,CR,RD,pop((p-.55)/.08),-.02)
def s_tour(c,t,d,p):
    if p<.52:
        q=p/.52; off=t*260; i=min(2,int(q*3)); sky(c,['#7fb7c9','#a9b4c4','#f0a070'][i],'#fdf0cf',1150)
        r=random.Random(7+i)
        for j in range(8):
            h=r.randint(260,520); x=((j*190-off*.5)%1520)-220; rrect(c,x,1180-h,170,h,4,['#e3c9a0','#b98a70','#a86a5a'][i],8); poly(c,[(x-12,1180-h),(x+85,1080-h),(x+182,1180-h)],['#5f7a9a','#4a4a5a','#6b3a30'][i],8); [rrect(c,x+28+a*62,1210-h+b*100,44,60,4,'#ffe9a8',5) for a in(0,1) for b in range(2)]
        ground(c,1180,off,'#cdb68a','#9a8258')
        b=4*math.sin(t*22); chessbox(c,330,1255+b,.72,t,head=.1*math.sin(t*9),look=1); rrect(c,60,1250+b,540,40,8,'#8a5a34',9); stroke(c,[(600,1270+b),(720,1230)],INK,20)
        for x in(160,490):
            circ(c,x,1310,68,INK); circ(c,x,1310,50,'#e9d3a1'); [stroke(c,[(x,1310),(x+48*math.cos(t*5+a*1.05),1310+48*math.sin(t*5+a*1.05))],'#8a5a34',10) for a in range(6)]; circ(c,x,1310,14,GD,5)
        horse(c,850,1372,.85,t*12); sign(c,['PARIS','LONDON','NEW YORK'][i],540,360,560,160,CR,RD,pop((q*3%1)/.2),-.03)
    else:
        q=(p-.52)/.48; hall(c,'#3f5f8a','#4a6d9a','#f2c766','#f0dcb4','#9a7a6a')
        chessbox(c,370,1345,1.12,t,(lerp(200,60,ease(q*3)),lerp(-560,-440,ease(q*3))),('queen','#3a2a3c'),head=.05*math.sin(t*7),look=1,brow=1)
        s=q>.3; courtier(c,905,1400,1.42,-1,'shock' if s else 'ok',((-.9,-2.4),(1.1,2.5+.15*math.sin(t*12))) if s else ((.2,.4),(1.2,1.5)),'#7a4f34',bald=True,glasses=True,hair='#c9c4bb')
        sign(c,'FRANKLIN',840,640,370,92,CR,RD,pop(q/.15),.04)
def s_think(c,t,d,p):
    c.set_source_rgba(*rgb('#c4572f')); c.paint(); rays(c,540,800,t*2,'#e07a45',.7)
    z=3.5+.25*p; woodface(c,540,1010,z,.04*math.sin(t*3),t,math.sin(t*5),brow=.5+.5*math.sin(t*4),glow=.5)
    for x,y,r,s in((250,360,120,1),(440,300,95,-1),(660,350,125,1),(860,290,90,-1)): cog(c,x,y+8*math.sin(t*5+x),r,t*2.4*s,'#f2c04a' if s>0 else '#fbeecb',hole='#7a3420')
    for i in range(3): text(c,'?',[110,985,960][i],[820,760,1150][i]+20*math.sin(t*5+i*2),230,CR,outline=12)
def innards(c,t,x=-30,face='smile',wave=None,cog_=True):
    c.rectangle(-320,-300,640,300); fill(c,'#5a3424'); circ(c,110,-150,240,'#ffcf7a',a=.3)
    if cog_: cog(c,-245,-205,52,t*1.5); cog(c,-235,-95,56,-t*1.5,'#c9763a')
    candle(c,200,-28,.95,t); sitter(c,x,-22,.64,t,face,wave=wave)
def s_reveal(c,t,d,p):
    room(c,t); rays(c,540,1100,t*2,'#ffd98a',.25); z=1.28
    wob=.1*math.sin(t*30)*(1 if p<.28 else 0); q=ease((p-.3)/.22)
    chessbox(c,540,1345,z,t,(190,-410+20*math.sin(t*8)),head=wob+(.18 if p>.35 else 0),look=0 if p<.35 else .6,front=0,inside=lambda c:innards(c,t,-40,'smile' if p>.5 else 'shock',wave=t if p>.5 else None))
    if q<1:
        with P(c,540,1345+900*q*q,z,.5*q):
            for a,w in((-300,190),(-102,200),(106,194)): rrect(c,a,-290,w,264,6,'#9a4f2c',7); rrect(c,a+22,-266,w-44,216,6,'#6b3420',5); circ(c,a+w-16,-158,9,GD,5)
    sign(c,'A REAL PERSON!',540,170,800,120,RD,CR,pop((p-.5)/.08),-.03) if p>.5 else None
def s_slide(c,t,d,p):
    room(c,t); z=1.3; u=ease((p-.42)/.2); x=lerp(130,-165,u); sp=abs(u-.5)<.49
    def ins(c):
        c.rectangle(-320,-300,640,300); fill(c,'#5a3424')
        for xx,yy,r,s in((-230,-205,50,1),(-150,-110,54,-1),(-215,-70,36,1)): cog(c,xx,lerp(yy,yy-330,u),r,t*1.6*s)
        for xx,yy,r,s in((110,-200,50,1),(200,-120,58,-1),(110,-80,42,1)): cog(c,xx,lerp(yy-330,yy,u),r,t*1.6*s,'#c9763a')
        rrect(c,-290,-44,580,14,4,'#c98d35',5); sitter(c,x,-36,.62,t,'shock' if sp else 'ok',((1.0,2.0),(1.1,2.2)))
        if sp: [stroke(c,[(x+110,-90-i*55),(x+210,-90-i*55)],'#fff3d6',8) for i in range(3)]
    chessbox(c,540,1345,z,t,(190,-400),head=.02*math.sin(t*3),look=lerp(-1,1,u),front=0,inside=ins)
    L=clamp(1-u*1.3); R=clamp(u*1.5-.5)
    with P(c,540,1345,z):
        if u>.55: k=pop((u-.55)/.45); rrect(c,-300,-290,190*k,264,6,'#9a4f2c',7,a=.55)
        if u<.45: rrect(c,300-290*(1-u*2.2),-290,290*(1-u*2.2),264,6,'#9a4f2c',7,a=.5)
    sign(c,'OPEN',lerp(0,0,u)+(250 if u<.5 else 800),800,230,88,'#8ff0c0',INK,1,-.05); stroke(c,[(250 if u<.5 else 800,868),(250 if u<.5 else 800,905+10*math.sin(t*9))],'#8ff0c0',16)
    sign(c,'SLIDING SEAT',540,165,720,120,CR,RD,pop(p/.1),-.03)
def s_candle(c,t,d,p):
    c.set_source_rgba(*rgb('#3a2018')); c.paint(); circ(c,820,960,620,'#ffb04a',a=.16); circ(c,820,960,420,'#ffc86a',a=.2)
    c.rectangle(0,0,W,560); fill(c,DG)
    mv=int(t*1.6)%2; s=ease((t*1.6%1)*2)
    for i in range(6): c.rectangle(i*180,540,180,60); fill(c,CR if i%2 else '#7a3d28')
    c.rectangle(0,536,W,10); fill(c,INK); c.rectangle(0,598,W,16); fill(c,INK)
    K=['rook','knight','king','queen','pawn','pawn']; lift=[0]*6; lift[3 if mv else 1]=math.sin(s*3.14)
    for i,z in enumerate(K): chessman(c,90+i*180,540-95*lift[i],1.75,z,CR if i%2 else '#3a2a3c')
    for i in range(6):
        x=90+i*180; y=lerp(660,740,lift[i])+4*math.sin(t*20+i)*lift[i]; stroke(c,[(x,612),(x,y)],'#d9d2c4',5); oval(c,x,y+12,36,15,'#ffd45a' if lift[i]>.1 else '#9aa3ad',7)
        if lift[i]>.1: [arcline(c,x,y+12,56+a*20,.5,2.6,'#8ff0c0',7) for a in(0,1)]
    sign(c,'MAGNETS',540,330,430,110,'#8ff0c0',INK,pop(p/.12),-.03)
    a=.1*math.sin(t*6); rrect(c,540,1130,320,30,6,'#8a5a34',8); [poly(c,[(552+i*48,1130),(600+i*48,1130),(594+i*44,1100),(552+i*44,1100)],CR if i%2 else '#7a3d28',3) for i in range(6)]; [chessman(c,590+i*70,1112,.75,z,CR if i%2 else '#3a2a3c') for i,z in enumerate(('rook','king','pawn'))]
    candle(c,930,1160,1.7,t,90)
    c.rectangle(0,1300,W,620); fill(c,'#2a1610')
    sitter(c,290,1320,1.5,t,'ok' if lift[1]+lift[3]<.3 else 'shock',((1.2,1.7),(1.25,1.75+a)))
def flame(c,x,y,k,t,s=0):
    for q,col,w in((1,'#e8502a',9),(.66,'#ff9d2e',0),(.34,'#ffe27a',0)):
        h=260*q*(1+.15*math.sin(t*11+s)); z=18*math.sin(t*9+s); 
        with P(c,x,y,k): c.new_path(); c.move_to(z,-h); c.curve_to(30*q,-h*.7,95*q,-h*.45,70*q,0); c.line_to(-70*q,0); c.curve_to(-95*q,-h*.45,-20*q,-h*.55,z,-h); c.close_path(); fill(c,col,1,w)
def s_fire(c,t,d,p):
    if p<.5:
        q=p/.5; c.set_source_rgba(*rgb('#3a2a4a')); c.paint(); rays(c,540,700,t,'#5a3a5a',.5); c.rectangle(0,1180,W,800); fill(c,'#6b4a3a'); c.rectangle(0,1180,W,10); fill(c,INK)
        with P(c,540,830,pop(q/.3),-.04+6*(1-ease(q/.3))+.02*math.sin(t*4)):
            rrect(c,-340,-450,680,900,8,'#fbf3df',11); text(c,'SECRET REVEALED!',0,-325,88,RD); [stroke(c,[(-300,yy),(300,yy)],INK,6) for yy in(-292,372)]
            c.save(); c.rectangle(-300,-284,600,590); c.clip(); c.set_source_rgba(*rgb('#d9c49a')); c.paint(); chessbox(c,0,290,.66,t,(190,-400),head=.1*math.sin(t*5),front=0,inside=lambda c:innards(c,t,-40,'shock',wave=t)); c.restore()
            [stroke(c,[(-300+i*310,340),(-20+i*310,340)],'#a89878',9) for i in(0,1)]
        poly(c,[(0,0),(200,0),(70,1420),(0,1420)],RD,9); poly(c,[(W,0),(880,0),(1010,1420),(W,1420)],RD,9)
        sign(c,'1857',540,235,400,170,CR,RD,pop(q/.15),-.04)
    else:
        q=(p-.5)/.5; c.set_source_rgba(*rgb('#8a2a22')); c.paint(); rays(c,540,1000,t*3,'#c4472a',.6); ground(c,1230,0,'#4a2018','#2f140f')
        [flame(c,90+i*180,1290,2.1+.3*(i%2),t,i*1.7) for i in range(6)]
        chessbox(c,540,1345,1.15,t,(190,-400),head=.1*math.sin(t*9),brow=-1,wood='#5a2f1f',robe='#3f4a3a')
        [flame(c,40+i*200,1420,1.15+.3*((i+1)%2),t*1.2,i*2.3) for i in range(6)]
        for i in range(18): u=(t*.7+i/18)%1; circ(c,(i*211)%1080+30*math.sin(t*3+i),1300-u*1100,8*(1-u)+3,'#ffe27a')
        sign(c,'3 YEARS EARLIER',540,300,800,120,CR,RD,pop(q/.14),-.03)
def s_end(c,t,d,p):
    c.set_source_rgba(*rgb('#2f6f9a')); c.paint(); rays(c,540,800,t,'#3f82ae',.6); ground(c,1240,0,'#d9e3e6','#9ab0b8')
    o=ease((p-.5)/.18); hd=.07*math.sin(t*4); M='#e9eef0'
    with P(c,420,1340,1.25):
        for s in(-1,1): stroke(c,[(s*70,-130),(s*80,-20)],INK,62); stroke(c,[(s*70,-130),(s*80,-20)],'#9ab0b8',44); rrect(c,s*80-55,-34,110,40,16,M,8)
        for s in(-1,1):
            hx,hy=(s*235,-430-40*math.sin(t*6)) if s>0 else (-235,-230); stroke(c,[(s*150,-410),(s*225,-330),(hx,hy)],INK,52); stroke(c,[(s*150,-410),(s*225,-330),(hx,hy)],'#9ab0b8',35); circ(c,hx,hy,30,M,8)
        rrect(c,-170,-460,340,345,46,M,10); rrect(c,-30,-500,60,50,8,'#9ab0b8',8)
        with P(c,0,-590,1,hd): 
            stroke(c,[(0,-90),(0,-140)],INK,12); circ(c,0,-146,17,RD,7); rrect(c,-130,-95,260,190,46,M,10); rrect(c,-104,-62,208,116,34,'#1f3a4a',7)
            for s in(-1,1): circ(c,s*48,-14,20,'#8ff0c0'); 
            arcline(c,0,4,34,.5,2.6,'#8ff0c0',8)
        rrect(c,-122,-420,244,262,14,'#4a2c1e',8)
        c.save(); c.rectangle(-117,-415,234,252); c.clip(); circ(c,50,-290,170,'#ffcf7a',a=.4); sitter(c,-20,-160,.56,t,'shock',((1.2,2.0),(1.3,2.3)),wave=t if p>.68 else None); c.restore()
        if o<1:
            w=244*(1-o*.9); rrect(c,-122,-420,w,262,10,'#c9d5da',8); circ(c,-122+w-24,-290,10,RD,5)
        else: poly(c,[(-122,-420),(-160,-445),(-160,-140),(-122,-158)],'#c9d5da',8)
    person(c,920,1400,1.45,flip=-1,pose='stand',face='shock' if p>.55 else 'ok',shirt='#f2b632',shorts='#3f4a7a',hair='#1f1712',skin='#8a5a3a',trousers=True,arms=((.2,.4),(1.35,1.75) if p<.6 else (1.3,2.6+.15*math.sin(t*12))))
    sign(c,'CHECK INSIDE',540,300,840,150,CR,RD,pop((p-.5)/.08),-.03) if p>.5 else None
SCENES=[
("This chess robot beat Napoleon.",s_hook),
("He reportedly tried illegal moves, until it swept the pieces off the board.",s_cheat),
("And this was 1809.",s_1809),
("An inventor in Vienna had built it to impress an empress.",s_vienna),
("Before each game, its doors were opened. People saw only clockwork.",s_doors),
("It toured Europe and America, and beat Benjamin Franklin too.",s_tour),
("So how could clockwork think?",s_think),
("It couldn't. A chess master was hiding inside.",s_reveal),
("As the doors opened, he slid out of sight on a moving seat.",s_slide),
("Then he played by candlelight, watching magnets under the board.",s_candle),
("The full secret came out in 1857, three years after the machine burned.",s_fire),
("So if a robot ever seems too clever, check inside the box.",s_end)]
SFX=[(0,.26,'thud',.9),(0,.32,'whoosh',.4),(1,.02,'pop',.5),(1,.2,'pop',.5),(1,.39,'pop',.5),(1,.57,'whoosh',.9),(1,.68,'thud',.7),(2,.03,'thud',.6),(3,.32,'whoosh',.7),(3,.45,'cheer',.25),(4,.1,'pop',.5),(4,.27,'pop',.5),(4,.44,'pop',.5),(5,.02,'pop',.5),(5,.18,'pop',.5),(5,.35,'pop',.5),(5,.6,'thud',.7),(6,.05,'whoosh',.5),(7,.3,'whoosh',.7),(7,.42,'thud',.9),(8,.42,'whoosh',.9),(9,.05,'pop',.5),(10,.5,'whoosh',.8),(11,.5,'pop',.7),(11,.62,'thud',.5)]
