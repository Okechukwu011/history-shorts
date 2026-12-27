from art import *
TITLE='The Thief Who Squashed the Royal Crown #shorts'
DESCRIPTION='''London, 9 May 1671: Thomas Blood tried to steal the Crown Jewels from the Tower of London. King Charles II pardoned him and gave him land in Ireland.

Series: Daring heists in history.
Sources: The National Archives (UK), World History Encyclopedia, History.com, History Hit, Historic UK.
Script, voice and animation made with AI.

#history #london #shorts'''
TAGS=['history','colonel thomas blood','crown jewels','tower of london','charles ii','1671','history facts','heist']
SOURCES=['https://www.nationalarchives.gov.uk/education/resources/the-king-the-crown-the-colonel/','https://www.worldhistory.org/article/1953/colonel-blood--the-theft-of-the-crown-jewels/','https://www.history.com/articles/the-man-who-stole-the-crown-jewels','https://www.historyhit.com/facts-about-thomas-bloods-attempt-to-steal-crown-jewels/','https://www.historic-uk.com/HistoryUK/HistoryofEngland/The-Theft-of-the-Crown-Jewels/','https://en.wikipedia.org/wiki/Thomas_Blood']
VOICE='bm_george'; SPEED=1.27; MOOD='tense'; SEED=1671; HI='#ffd23f'
SAY={'1671':'sixteen seventy-one','9th':'ninth','500':'five hundred','Charles II':'Charles the Second'}
CR,NV,RD,GD='#fff3d6','#241f33','#c4372f','#f2b632'
KEEP=dict(coat='#3f6f73',cloak=None,hat=False,bands=False,hair='#cfcbd2',breech='#5a4a3a',robe=False)
def sign(c,s,x,y,w,size,bg=CR,fg=NV,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def vault(c,t,a='#3b3556',b='#4b456c',fl='#5a4652'):
    stonewall(c,a,b); torch(c,110,560,t); torch(c,970,560,t+1); ground(c,1230,0,fl,'#3a2c3a')
def table(c,x,y,w,col='#8a5a3a'):
    for d in(-1,1): rrect(c,x+d*(w/2-50)-22,y+20,44,1330-y,4,'#6b4029',8)
    rrect(c,x-w/2,y,w,44,8,col,9)
def sparks(c,x,y,q,n=9,col='#ffe07a'):
    if 0<q<1:
        for i in range(n):
            a=-math.pi*(i+.5)/n; r0,r1=90+q*170,130+q*250; stroke(c,[(x+r0*math.cos(a),y+r0*.7*math.sin(a)),(x+r1*math.cos(a),y+r1*.7*math.sin(a))],col,12*(1-q)+1)
def s_hook(c,t,d,p):
    if p<.56:
        vault(c,t); table(c,680,1080,620)
        u=t/(.56*d); hits=((.22,.62,1.75),(.5,.36,2.15),(.78,.15,2.42)); s=1; th=-.45; arm=(2.5,2.9); prev=0; q9=9
        for h,ns,ang in hits:
            if u>=h: s=ns; prev=h; q9=(u-h)/.14
        nx=[h for h in hits if h[0]>u]
        if nx:
            h,ns,ang=nx[0]; w=ease((u-(h-.09))/.09); th=lerp(-.45,ang,w); arm=(lerp(2.5,1.35,w),lerp(2.9,1.25,w))
        if prev and u-prev<.1: ang=[h for h in hits if h[0]==prev][0][2]; th=ang; arm=(1.35,1.25)
        if not nx and u-prev>=.1: w=ease((u-prev-.1)/.12); th=lerp(2.42,.2,w); arm=(lerp(1.35,1.0,w),lerp(1.25,2.2,w))
        crown(c,700,1080,1.55,s+(.05*math.sin(t*50) if q9<1 else 0),wob=.1); sparks(c,700,1020-200*s,q9)
        rogue(c,270,1330,1.85,face='smile' if s<.2 else 'ok',arms=((.3,.6),arm),t=t); mallet(c,*hand_at(arm,1.85,270,1330),1.75,th)
    else:
        q=(p-.56)/.44; c.set_source_rgba(*rgb('#8f2f45')); c.paint(); rays(c,540,900,t,'#ffcf6a',.28); ground(c,1230,0,'#c98a3f','#8a5a35')
        A=(1.35,1.6); king(c,250,1340,1.75,1,'smile',((.3,.6),A),t); B=(1.3,1.6+.1*math.sin(t*12)); rogue(c,850,1340,1.65,flip=-1,face='smile',arms=((1.0,2.6),B),t=t)
        for i in range(9):
            z=(t*1.5+i/9)%1; x=500+(i*67)%190; yy=lerp(420,1290,z*z); oval(c,x,yy,30*abs(math.cos(t*7+i))+6,30,GD,6)
        hx,hy=hand_at(A,1.75,250,1340); rrect(c,hx-10,hy-20,120,110,40,'#8a5a3a',8); stroke(c,[(hx+20,hy-14),(hx+80,hy-14)],GD,12)
def s_cloak(c,t,d,p):
    vault(c,t,'#2f4a55','#3d5c68','#4a4a52'); q=ease((p-.08)/.42); sh=ease((p-.52)/.2)
    x,y,k=470,1560,2.7
    rogue(c,x,y,k,face='smile' if p>.5 else 'ok',arms=((.2,.4),(lerp(1.3,.35,sh),lerp(1.7,1.2,sh))),t=t)
    crown(c,lerp(900,515,q),lerp(860,960,q),lerp(1.25,.9,q),.15,-.12*(1-q)+.02*math.sin(t*8))
    # cloak flap swings shut over it
    e=lerp(330,700,sh); poly(c,[(400,640),(560,640),(e,900),(e+30*sh,1400),(300,1420)],'#5b2436',10); stroke(c,[(430,680),(lerp(330,560,sh),1380)],'#7d3a4d',9)
    if sh>.95:
        for d_ in(-1,1): stroke(c,[(545+d_*200,850+30*d_),(545+d_*245,830+26*d_)],'#ffe07a',11)
        for i in range(2): text(c,'♪',830+i*90,600-40*math.sin(t*4+i),130,'#ffe07a',font='DejaVu Sans')
def s_loot(c,t,d,p):
    if p<.55:
        q=p/.55; vault(c,t,'#6a3f3a','#7d4e47','#5a3a35'); x,y,k=520,1640,2.9; dr=ease((q-.15)/.45); oy=lerp(560,1300,dr); ox=lerp(760,580,dr)
        A=(lerp(1.7,.55,dr),lerp(2.0,.9,dr)); person(c,x,y,k,0,'stand',shirt='#d8a13a',shorts='#3f5f86',hair='#2a1a12',face='shock' if dr>.9 else 'ok',tache=False,trousers=True,arms=((.3,.5),A)); 
        wy=y-231*k
        c.save(); c.rectangle(0,0,W,wy+4); c.clip(); orb(c,ox-20,oy-90,88); c.restore()
        if dr>.45: zz=wy+lerp(20,225,ease((dr-.45)/.55)); circ(c,565,zz,98,'#3f5f86',10); arcline(c,565,zz,66,.4,1.4,'#5f82ab',8)
        rrect(c,x-44*k,wy-6,92*k,34,8,'#6b4029',8); rrect(c,x+4,wy-12,54,46,6,GD,7)
        widehat(c,x+6*k,y-452*k,k,'#4a3a2a','#a8432f')
    else:
        q=(p-.55)/.45; vault(c,t,'#3b3556','#4b456c'); table(c,560,1060,860); sx=70*math.sin(t*16); g=20*ease((q-.6)/.3)
        sceptre(c,560,1030,1.15,0,g); x=130+sx*.45; A=(.75,.85); rogue(c,x,1330,1.75,coat='#46603f',cloak=None,bands=False,robe=False,hair='#c98a3f',breech='#4a3a2a',face='ok',arms=((.6,.8),A),t=t,tache=False)
        dp=lerp(960,1035,ease(q*1.2))
        with P(c,575+sx*.45,dp,1,.27): poly(c,[(-250,-58),(75,-34),(75,0),(-250,0)],'#cdd6da',8); [poly(c,[(-245+i*36,0),(-209+i*36,0),(-227+i*36,20)],'#cdd6da',4) for i in range(9)]; rrect(c,-330,-84,100,96,26,'#8a5a3a',9)
        for i in range(10): z=(t*2+i/10)%1; circ(c,560+(i-5)*22*z,1070+230*z,8,'#ffe07a',a=1-z)
def s_priest(c,t,d,p):
    if p<.34:
        sky(c,'#6fb7c4','#ffe3b0'); cloud(c,(200+t*40)%1400-150,380,1); cloud(c,(850+t*30)%1400-150,540,.7); hills(c,1120,14,0,'#8fae6a'); fortress(c,540,1190,.98,t=t); ground(c,1180,0,'#a9b26a','#7f8a4a')
        sign(c,'TOWER OF LONDON',540,320,780,110); x=lerp(-60,330,p/.34); rogue(c,x,1330,.8,t*9,'walk',t=t)
        text(c,'HOW?',540,890+12*math.sin(t*8),220,GD,outline=12)
    else:
        q=(p-.34)/.66; sky(c,'#8fc7c0','#ffe9c0'); c.set_source_rgba(*rgb('#d9c9a8')); c.paint(); stonewall(c,'#d9c9a8','#e9dcc0'); rrect(c,390,480,300,760,140,'#6b4a35',10); [stroke(c,[(460+i*80,520),(460+i*80,1230)],'#4f3526',7) for i in range(3)]; ground(c,1230,0,'#9a7a5a','#6b4a35')
        sh=.12*math.sin(t*14); A=(1.25,1.65+sh); x=lerp(60,300,ease(q*4)); rogue(c,x,1330,1.75,t*8,'walk' if q<.22 else 'stand',face='smile',arms=((.2,.4),A),t=t); rogue(c,800,1330,1.65,flip=-1,face='smile',arms=((.2,.4),(1.2,1.65+sh)),t=t,**KEEP)
        circ(c,838,1015,26,CR,6) ; stroke(c,[(838,1040),(838,1090)],GD,13); stroke(c,[(838,1088),(816,1088)],GD,12)
        if q>.3: sign(c,'NOT A PRIEST',330,310,520,100,RD,CR,pop((q-.3)/.12),-.05)
        if q>.5: sign(c,'THE KEEPER',800,465,400,84,CR,NV,pop((q-.5)/.12),.04)
def s_wife(c,t,d,p):
    c.set_source_rgba(*rgb('#c9787a')); c.paint(); [rrect(c,i*180-20,0,90,1230,0,'#d48a88') for i in range(7)]; rrect(c,330,380,420,330,10,'#8fc7d8',14,1); stroke(c,[(540,390),(540,700)],INK,12); stroke(c,[(340,545),(740,545)],INK,12); ground(c,1230,0,'#7a4a3a','#5a3428')
    sw=ease((p-.4)/.15); tilt=-.22*sw-.03*math.sin(t*5)*sw
    with P(c,600,1335,1.6,tilt*.7):
        curls(c,-34,-430,'#b5552f',6,28,30,t)
        villager(c,0,0,1,0,'stand',hat='bonnet',skirt='#4f6fae',face='ok' if sw<.5 else 'pain',arms=((.2,.4),(lerp(.6,2.3,sw),lerp(1.2,3.5,sw))),shirt='#4f6fae',hair='#b5552f')
    rogue(c,135,1340,1.5,face='smile',arms=((.3,.5),(1.1,1.5)),t=t); rogue(c,940,1340,1.5,flip=-1,face='shock' if sw>.3 else 'smile',arms=((1.0,2.5),(1.2,2.4+.2*math.sin(t*12))),t=t,**KEEP)
    sign(c,'FAKE WIFE',540,290,470,110,NV,GD,pop(p/.12))
    if sw>.1: sign(c,'FAKE ILLNESS',540,435,580,110,RD,CR,pop((p-.42)/.12),.04)
def s_tied(c,t,d,p):
    vault(c,t); x=560; sh=6*math.sin(t*22)
    for d_ in(-1,1): stroke(c,[(x+d_*95,1330),(x+d_*95,1010)],INK,30); stroke(c,[(x+d_*95,1330),(x+d_*95,1010)],'#8a5a3a',17)
    rrect(c,x-150,700,40,420,8,'#8a5a3a',8); rrect(c,x-140,1040,270,40,8,'#8a5a3a',8)
    person(c,x+sh,1335,1.75,0,'sit',shirt='#3f6f73',shorts='#5a4a3a',hair='#cfcbd2',face='shock',tache=False,trousers=True,arms=((.1,.3),(.1,.4)))
    n=int(lerp(0,5,clamp(p*2.2)))
    for i in range(n): rrect(c,x-90+sh,785+i*44,180,24,10,'#e3c07a',6)
    with P(c,x+sh+14+24*1.75-18,1335-1.75*387,1,0): rrect(c,-60,-22,118,44,14,CR,7)
    a=t*7; rogue(c,130+15*math.sin(a),1345,1.55,a,'stand',face='smile',arms=((.6,1.4),(1.3,1.5+.3*math.sin(a))),t=t)
    with P(c,950,1345,1.5,0,-1): person(c,0,0,1,0,'stand',shirt='#d8a13a',shorts='#3f5f86',hair='#2a1a12',face='smile',trousers=True,arms=((.6,1.4),(1.3,1.5-.3*math.sin(a)))); widehat(c,6,-452,1,'#4a3a2a','#a8432f')
    sign(c,'MAY 9, 1671',540,375,560,120,CR,NV,pop(p/.12))
def s_yell(c,t,d,p):
    y=p>.36; c.set_source_rgba(*rgb('#d8432f' if y else '#4b456c')); c.paint(); rays(c,430,1000,t*(4 if y else 1),'#ffcf6a',.4 if y else .1)
    j=8*math.sin(t*45) if y else 3*math.sin(t*20); x,yy,k=330+j,2160,3.6
    person(c,x,yy,k,0,'stand',shirt='#3f6f73',shorts='#5a4a3a',hair='#cfcbd2',face='shock',trousers=True,arms=((.1,.3),(.1,.4)))
    [rrect(c,x-180,yy-330*k+190+i*80,350,42,18,'#e3c07a',8) for i in range(4)]
    mx,my=x+(8+30)*k,yy-(417-30)*k
    if y:
        o=.7+.3*abs(math.sin(t*20)); oval(c,mx-8,my,58,76*o,'#5a1420',9); oval(c,mx-4,my+34*o,32,24*o,'#e2707a')
        for i in range(5): z=(t*2.2+i/5)%1; arcline(c,mx+20,my,90+z*620,-.42,.42,'#fff3d6',16*(1-z)+2)
    u=clamp((p-.3)/.3)
    with P(c,mx+u*900,my-600*u+900*u*u,1,u*9): rrect(c,-120,-46,230,92,28,CR,10); stroke(c,[(-80,-10),(70,8)],'#cbbd9c',7)
    if y: 
        with P(c,570+6*math.sin(t*50),420,pop((p-.36)/.08),-.06): text(c,'TREASON!',0,0,235,'#ffe07a',outline=14)
def s_caught(c,t,d,p):
    q=ease(clamp(p/.55)); off=q*900; sky(c,'#f2a05a','#ffe6b8'); circ(c,820,470,90,'#fff3cf'); fortress(c,240-off*.25,1190,.85,t=t); hills(c,1130,12,off*.3,'#9aa86a'); ground(c,1190,off,'#c9a26a','#94703f')
    stop=p>.55; hx=lerp(1700,905,q); 
    with P(c,hx+75,1330,1,0,-1): horse(c,0,0,.95,t*3,run=.12)
    if not stop:
        dust(c,330,1320,t,7); warder(c,95,1330,1.35,t*15,'run',pike=.9,t=t,face='pain'); rogue(c,480,1330,1.5,t*16,'run',face='shock',arms=((1.6,2.0),(1.5,1.9)),t=t,robe=False)
    else:
        u=(p-.55)/.45; k=pop(u/.25); rogue(c,430,1330,1.5,face='shock',arms=((2.4,2.9),(2.5,3.0+.1*math.sin(t*14))),t=t)
        x=lerp(-150,205,ease(u*5)); warder(c,x-0,1335,1.5,face='smile',arms=((.3,.6),(1.5,1.55)),t=t)
        b=clamp(u*2.2); crown(c,lerp(500,560,b),lerp(1050,1338,b*b),.75,.15,.3*(1-b)); sign(c,'CAUGHT!',540,340,540,170,RD,CR,k)
def s_king(c,t,d,p):
    if p<.52:
        q=p/.52; stonewall(c,'#34424f','#435361'); ground(c,1230,0,'#4a4650','#2f2b36'); rrect(c,680,330,250,300,20,'#9fd0dc',12); [stroke(c,[(740+i*62,335),(740+i*62,625)],INK,16) for i in range(3)]
        warder(c,900,1335,1.55,flip=-1,face='pain',arms=((.3,.5),(1.2,2.0+.2*math.sin(t*10))),t=t)
        x,y,k=370,1335,1.75; B=(.7,1.3); rogue(c,x,y,k,face='ok',arms=((.6,1.2),B),t=t,hat=False)
        h=hand_at(B,k,x,y); [oval(c,h[0]-14+i*4,h[1]+34+i*34+3*math.sin(t*6+i),13 if i%2 else 20,22,'#aab4ba',6) for i in range(7)]; rrect(c,h[0]-44,h[1]-16,70,36,14,'#aab4ba',7)
        with P(c,430,400,pop(q/.15),.04*math.sin(t*16)): rrect(c,-240,-100,430,190,60,'#ffffff',10); poly(c,[(-90,82),(-20,82),(-80,150)],'#ffffff',9); rrect(c,-95,70,85,22,2,'#ffffff'); text(c,'KING ONLY',-25,38,100,RD)
    else:
        q=(p-.52)/.48; c.set_source_rgba(*rgb('#7a2338')); c.paint(); [rrect(c,i*230-40,0,120,1240,0,'#8f2f45') for i in range(6)]; 
        for i in range(4): arcline(c,i*360,150,185,0,math.pi,GD,20)
        ground(c,1230,0,'#e0b56a','#a87a3a'); rrect(c,620,560,370,760,60,'#b8842f',12); rrect(c,665,610,280,600,40,'#5b2a7a',9); king(c,800,1335,1.75,-1,'ok',((.3,.6),(.8,1.7+.12*math.sin(t*5))),t)
        x=lerp(-150,270,ease(q*3)); rogue(c,x,1335,1.6,t*8,'walk' if q<.3 else 'stand',face='ok',arms=((.5,1.0),(.8,1.6)),t=t,hat=False)
def s_pardon(c,t,d,p):
    if p<.42:
        q=p/.42; c.set_source_rgba(*rgb('#2f7f7a')); c.paint(); rays(c,540,850,t,'#fff3cf',.18)
        with P(c,540,760,1,.02*math.sin(t*4)):
            rrect(c,-330,-400,660,780,8,CR,10); [rrect(c,-370,yy,740,64,32,'#e3c98f',9) for yy in(-430,350)]; text(c,'BY ORDER OF THE KING',0,-250,66,NV)
            for i in range(5): stroke(c,[(-250,-170+i*110),(-250+(500-(i*70)%160)*clamp(q*5-i*.4),-170+i*110)],'#a8987a',14) if q*5>i*.4 else 0
            if q>.5:
                with P(c,0,60,1+1.6*(1-ease((q-.5)/.12)),-.16): rrect(c,-300,-110,600,220,18,'#2f9a5a',12); text(c,'PARDONED',0,54,142,CR)
    elif p<.76:
        q=(p-.42)/.34; sky(c,'#5fb3cf','#eaf6cf'); circ(c,840,400,85,'#fff3b0'); cloud(c,(250+t*30)%1400-150,430,1); hills(c,960,60,100,'#7fbf6a',900); hills(c,1070,40,400,'#5fa85a',700); ground(c,1190,0,'#4f9a4f','#3a7a3f')
        cottage(c,800,1120,1.0,smoke=t); [tree(c,xx,1130,.55,'#3f8a4a',sway=.03*math.sin(t*2+xx)) for xx in(80,560)]
        hop=60*abs(math.sin(t*7)); rogue(c,330,1330-hop,1.55,face='smile',arms=((2.3,2.8),(2.4,2.8+.2*math.sin(t*14))),t=t); sign(c,'£500 A YEAR',540,320,760,140,NV,GD,pop(q/.15))
    else:
        q=(p-.76)/.24; c.set_source_rgba(*rgb('#5b2a7a')); c.paint(); rays(c,540,900,t,'#c98af0',.15); u=12*math.sin(t*7); king(c,390,1660+u*.4,2.6,1,'ok',((1.3,2.2),(1.2,2.3+.1*math.sin(t*7))),t); text(c,'WHY?',820,560+u,190,GD,outline=12)
def s_end(c,t,d,p):
    vault(c,t,'#4a3552','#5c4566'); table(c,560,1080,780); q=clamp((p-.12)/.6); n=int(q*4); f=ease((q*4-n)/.5); hs=(.15,.36,.58,.8,.94); s=lerp(hs[min(n,4)],hs[min(n+1,4)],f) if n<4 else .94
    crown(c,560,1080,1.5,s,0,wob=.35); top=1080-1.5*262*s
    for d_,x in((1,170),(-1,950)):
        tx=560-d_*45; hy=top+10
        kw=dict(shirt='#a8653a',shorts='#4a3a2a',hair='#3a2417') if d_>0 else dict(shirt='#4f7f8a',shorts='#4a3a2a',hair='#8a5a35')
        th=clamp((1330-1.6*333-hy)/300+1.2,.9,2.5); A=(th,th); person(c,x,1335,1.6,0,'stand',flip=d_,face='pain',trousers=True,arms=((.4,.8),A),**kw)
        h=hand_at(A,1.6,x,1335,d_); stroke(c,[h,(tx,hy)],INK,26); stroke(c,[h,(tx,hy)],'#aab4ba',13)
    if p>.72: sparks(c,560,900,(p-.72)/.28,11); sign(c,'GOOD AS NEW?',540,420,740,130,CR,NV,pop((p-.72)/.08))
SCENES=[
("This man smashed the king's crown flat. And the king rewarded him!",s_hook),
("Flat, it could hide under his cloak.",s_cloak),
("His partner stuffed the golden orb down his trousers. Another man sawed at the sceptre.",s_loot),
("How did they get in? Thomas Blood had dressed as a priest, and befriended the keeper.",s_priest),
("He even brought a fake wife, with a fake illness.",s_wife),
("Then, on May 9th, 1671, they tied the keeper up.",s_tied),
("But he got his gag off and yelled. Treason!",s_yell),
("Blood was caught before he reached his horse.",s_caught),
("He would only talk to the king. So they met.",s_king),
("Charles II gave him a full pardon, and land worth £500 a year. Nobody is sure why.",s_pardon),
("As for the crown? Somebody had to un-squash it.",s_end)]
SAY['£500']='five hundred pounds'; del SAY['500']
SFX=[(0,.123,'thud',.9),(0,.28,'thud',.9),(0,.437,'thud',1),(0,.57,'pop',.5),(1,.5,'whoosh',.5),(2,.25,'pop',.7),(2,.55,'whoosh',.4),(3,.34,'whoosh',.4),(3,.54,'pop',.4),(4,.02,'pop',.4),(4,.42,'pop',.5),(5,.02,'thud',.6),(5,.2,'whoosh',.4),(6,.32,'pop',.8),(6,.38,'cheer',.35),(7,.02,'whoosh',.5),(7,.56,'thud',.9),(8,.04,'pop',.4),(8,.52,'whoosh',.4),(9,.21,'thud',.9),(9,.43,'pop',.5),(9,.77,'pop',.4),(10,.72,'pop',.7)]
