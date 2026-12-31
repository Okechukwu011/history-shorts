from art import *
TITLE='The Spy Who Got Medals From Both Sides #shorts'
DESCRIPTION='''Juan Pujol, code name Garbo, was a Spanish double agent in World War II. From Lisbon he fooled German intelligence into thinking he was spying in London, then worked for Britain's MI5 and helped to protect the D-Day landings in 1944. Germany gave him the Iron Cross and Britain gave him an MBE.

Series: Great bluffs in history.
Sources: MI5 (the Security Service), English Heritage, History.com, London Review of Books, Barcelona Metropolitan, Wikipedia.
Script, voice and animation made with AI.

#history #ww2 #shorts'''
TAGS=['history','agent garbo','juan pujol','double agent','d-day','ww2 history','spy','history facts']
SOURCES=['https://www.mi5.gov.uk/agent-garbo','https://english-heritage.org.uk/visit/blue-plaques/juan-pujol-garcia','https://www.history.com/articles/spy-double-agent-death-hoax-world-war-2','https://www.lrb.co.uk/v34/n14/bee-wilson/spending-hitlers-money','https://www.barcelona-metropolitan.com/features/a-master-of-disguise/','https://en.wikipedia.org/wiki/Arabel','https://www.agentgarbo.com/juan-pujol-a-brief-biography/']
VOICE='bm_george'; SPEED=1.24; MOOD='tense'; SEED=1944; HI='#ffc93c'
SAY={'1942':'nineteen forty-two','MBE':'M. B. E.','27':'twenty-seven','D-Day':'Dee Day'}
CR,NV,RD,GR='#fff3d6','#1d2b3f','#c4382f','#46554e'
def sign(c,s,x,y,w,size,bg=CR,fg=NV,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def book(c,x,y,k,r=0):
    with P(c,x,y,k,r): rrect(c,-120,-160,240,320,12,'#2f6fa8',9); rrect(c,-104,-160,18,320,2,'#1f4a76'); text(c,'GUIDE',14,-50,78,CR); text(c,'TO',14,10,44,'#ffd45a'); text(c,'BRITAIN',14,84,62,CR)
def table(c,y,col='#8a5433',top='#b5743f'):
    c.rectangle(0,y,W,H-y); fill(c,col); rrect(c,-30,y-30,W+60,60,8,top,9)
def bottle1(c,x,y,k,r=0):
    with P(c,x,y,k,r):
        rrect(c,-26,-300,52,130,10,'#3f7a4a',9); c.new_path(); c.move_to(-26,-190); c.curve_to(-80,-160,-80,-140,-80,-110); c.line_to(-80,60); c.line_to(80,60); c.line_to(80,-110); c.curve_to(80,-140,80,-160,26,-190); c.close_path(); fill(c,'#3f7a4a',1,10)
        rrect(c,-30,-326,60,44,8,'#a8322a',8); rrect(c,-72,-90,144,110,6,CR,7); text(c,'WINE',0,-34,54,'#8f2430'); text(c,'1 LITRE',0,8,34,NV); stroke(c,[(-54,-130),(-46,-150)],'#a9d6a0',9)
def s_hook(c,t,d,p):
    c.set_source_rgba(*rgb('#53675f')); c.paint(); poly(c,[(570,0),(W,0),(W,H),(510,H)],'#2f5f96'); 
    c.save(); c.new_path(); c.move_to(0,0); c.line_to(570,0); c.line_to(510,H); c.line_to(0,H); c.close_path(); c.clip(); rays(c,540,800,t,'#6b8278',.6); c.restore()
    c.save(); c.new_path(); c.move_to(570,0); c.line_to(W,0); c.line_to(W,H); c.line_to(510,H); c.close_path(); c.clip(); rays(c,540,800,t,'#4479b5',.6); c.restore()
    ground(c,1230,0,'#2a2f3d','#171b26'); q=ease(p*2.6); s=.05*math.sin(t*7)
    A=((1.3,1.45+s),(1.35,1.5+s)); xl=lerp(20,140,q); xr=lerp(1060,940,q)
    ww2officer(c,xl,1345,1.35,'de',1,'smile',arms=((.1,.3),(1.4,1.55+s))); ww2officer(c,xr,1345,1.35,'uk',-1,'smile',arms=((.1,.3),(1.4,1.55-s)))
    j=8*abs(math.sin(t*6)); spy(c,530,1345-j,1.62,face='smile' if p>.35 else 'ok',arms=((-.5,-.2),(.5,.2)))
    hx,hy=hand_at((1.4,1.55+s),1.35,xl,1345); ironcross(c,hx+38,hy+165,62)
    hx,hy=hand_at((1.4,1.55-s),1.35,xr,1345,-1); britmedal(c,hx-38,hy+165,62)
    sign(c,'GERMANY',250,350,430,104,GR,CR,1,-.04); sign(c,'BRITAIN',830,350,400,104,RD,CR,1,.04)
def clocktower(c,x,y,k):
    with P(c,x,y,k):
        rrect(c,-60,-520,120,520,4,'#d9b06a',8); rrect(c,-76,-600,152,120,4,'#e6c27c',8); circ(c,0,-540,44,CR,8); stroke(c,[(0,-540),(0,-570)],INK,8); stroke(c,[(0,-540),(20,-530)],INK,8); poly(c,[(-80,-600),(0,-760),(80,-600)],'#4f6a5f',8)
        for i in range(5): stroke(c,[(-26,-440+i*84),(-26,-396+i*84)],'#8a6a34',12); stroke(c,[(26,-440+i*84),(26,-396+i*84)],'#8a6a34',12)
def s_lisbon(c,t,d,p):
    if p<.47:
        c.set_source_rgba(*rgb('#3f4f49')); c.paint(); rays(c,800,600,t,'#51655d',.7); ground(c,1210,0,'#2f3a36','#20292a')
        ww2officer(c,240,1345,1.5,'de',1,'smile',arms=((.5,1.0),(1.2+.05*math.sin(t*9),2.5+.08*math.sin(t*9))))
        for x,y,r in((400,800,20),(455,740,30)): circ(c,x,y,r,CR,8)
        for l in(9,0): [circ(c,a,b,r+l,INK if l else '#bcd8de') for a,b,r in((560,560,150),(740,450,190),(900,560,170),(860,800,180),(680,820,190),(600,680,150))]
        c.save(); c.new_path(); c.arc(745,630,265,0,7); c.clip(); clocktower(c,860,950,.72); c.restore()
        spy(c,680,925,.86,t*9,'walk',face='ok'); sign(c,'LONDON',745,350,320,100,RD,CR,pop(p/.1))
    else:
        q=(p-.47)/.53; c.set_source_rgba(*rgb('#e8a34a')); c.paint()
        c.save(); c.rectangle(470,330,540,640); c.clip(); sky(c,'#49b0c9','#fff0c0',900); circ(c,900,440,60,CR); hills(c,830,30,200,'#8fb56a',500)
        r=random.Random(8)
        for j in range(3):
            for i in range(6): x=450+i*105+j*40; y=760+j*85; rrect(c,x,y,88,130,3,r.choice(['#fff3d6','#f7c9a0','#f0dd9a']),6); poly(c,[(x-10,y+4),(x+44,y-44),(x+98,y+4)],'#c4562f',6); rrect(c,x+30,y+30,26,36,3,'#3f6f86',4)
        x=lerp(420,900,q); rrect(c,x-90,880,180,84,12,'#ffd02e',8); [rrect(c,x-74+i*54,894,40,32,4,'#dff2f2',5) for i in range(3)]; c.restore()
        c.new_path(); c.rectangle(470,330,540,640); c.set_source_rgba(*rgb(INK)); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgba(*rgb('#8a5433')); c.set_line_width(22); c.stroke()
        w=.12*math.sin(t*16); spy(c,250,1420,1.55,hat=False,face='smile',arms=((.7,1.3),(1.0,1.25+w)))
        table(c,1190); poly(c,[(400,1160),(640,1160),(690,1190),(380,1190)],CR,6); hx,hy=hand_at((1.0,1.25+w),1.55,250,1420); stroke(c,[(hx,hy),(hx+44,min(1172,hy+88))],INK,20); stroke(c,[(hx,hy),(hx+44,min(1172,hy+88))],'#ffd45a',10)
        book(c,850,1030,.95,.05); sign(c,'LISBON, 1941',330,370,520,104,CR,RD,pop(q/.12))
def tenement(c,x,y,col):
    rrect(c,x,y-640,330,660,4,col,8); [rrect(c,x+30+i*150,y-120-i*0,110,140,4,'#5b3a34',7) for i in range(2)]
    for j in range(3):
        for i in range(3): rrect(c,x+30+i*98,y-600+j*150,70,100,4,'#ffe3a0' if (i+j)%2 else '#6f8a9a',7)
    for i in range(3): rrect(c,x+40+i*90,y-690,40,54,3,'#8a4a34',6)
def flatcap(c,x,y,k,ph,col,j):
    person(c,x,y,k,ph,'run',shirt=col,shorts='#3d4657',trousers=True,sleeve=col,hair='#a8522a' if j%2 else '#4a3024',face='smile',arms=((1.4,1.7+.2*math.sin(ph)),(1.5,1.9+.2*math.cos(ph))),tache=j==1)
    b=-abs(math.cos(ph))*18.7*k; c.new_path(); c.save(); c.translate(x+8*k,y+(-440)*k+b); c.scale(k,k); c.arc(0,0,58,math.pi,0); c.close_path(); fill(c,'#7a7466',1,7); rrect(c,26,-10,60,16,8,'#7a7466',6); c.restore()
def s_wine(c,t,d,p):
    off=t*330; sky(c,'#7f9fb0','#e6d9c0'); 
    for i in range(6): tenement(c,(i*345-off*.6)%2070-400,1130,['#b5694a','#9a5a48','#c98a5a'][i%3])
    ground(c,1130,off,'#6f6a70','#4f4a55')
    for i in range(9):
        q=(i*137-t*900)%1300-100; stroke(c,[(q,320+i*85),(q-40,400+i*85)],'#dfe9ee',6,.7)
    for j,(x,cc) in enumerate(((110,'#3f7a6a'),(320,'#c98a2a'),(535,'#8f3f4a'))): flatcap(c,x+22*math.sin(t*3+j),1345-j*6,1.12,t*13+j*2,cc,j); dust(c,x-60,1345,t+j,4,'#d9d3cf')
    bx=880+25*math.sin(t*4); by=960+26*math.sin(t*7); stroke(c,[(bx,260),(bx,by-330)],INK,9); bottle1(c,bx,by,1.05,.13*math.sin(t*5))
    sign(c,'GLASGOW?',350,350,560,124,CR,NV,pop(p/.1))
def s_believe(c,t,d,p):
    c.set_source_rgba(*rgb('#8f9f6a')); c.paint(); rays(c,540,700,t,'#a8b880',.5)
    u=clamp((p-.25)/.15); a=lerp(2.6,1.0,ease(u)); ww2officer(c,330,1440,1.75,'de',1,'smile' if p>.4 else 'ok',arms=((.6,1.1),(a,a+.1))); table(c,1200,'#5b4334','#7a5a44')
    with P(c,740,900,1,.05):
        rrect(c,-230,-330,460,560,8,CR,9); text(c,'SECRET REPORT',0,-250,62,NV); [stroke(c,[(-180,-190+i*48),(180-(i%3)*50,-190+i*48)],'#b9a888',10) for i in range(8)]
        if p>.38: 
            with P(c,0,-20,pop((p-.38)/.16),-.2): rrect(c,-190,-90,380,180,16,RD,0); rrect(c,-172,-72,344,144,10,CR,0); text(c,'TRUE!',0,52,140,RD)
    hx,hy=hand_at((a,a+.1),1.75,330,1440)
    with P(c,hx+10,hy+20,1.1,-.2): rrect(c,-16,-60,32,70,8,'#8a4a24',7); rrect(c,-60,4,120,36,8,'#8a4a24',7)
def s_hire(c,t,d,p):
    c.set_source_rgba(*rgb('#31557a')); c.paint(); rays(c,540,760,t,'#3f6a94',.6); ground(c,1200,0,'#5a3f34','#3d2a24')
    q=ease(p*3); sh=.1*math.sin(t*14); A=((.1,.3),(1.05,1.35+sh))
    spy(c,lerp(80,425,q),1345,1.25,t*8,'walk' if q<1 else 'stand',face='smile',arms=A); ww2officer(c,lerp(1000,722,q),1345,1.25,'uk',-1,'smile',arms=A)
    if p>.55:
        with P(c,540,455,pop((p-.55)/.1),-.04):
            rrect(c,-390,-170,780,340,22,CR,10); rrect(c,-360,-140,220,280,8,'#9fc0cf',7); c.save(); c.rectangle(-356,-136,212,272); c.clip(); spy(c,-255,370,.98); c.restore()
            text(c,'CODE NAME',125,-66,66,NV); text(c,'GARBO',125,92,158,RD)
    else: sign(c,'1942',540,460,360,150,'#ffd45a',NV,pop(p/.08))
def s_agents(c,t,d,p):
    c.set_source_rgba(*rgb('#1f3a4a')); c.paint(); rays(c,540,900,t,'#29506a',.6); n=int(clamp(p*1.25)*27+.999)
    for i in range(27):
        if i<n: 
            j,k=divmod(i,7); x=135+k*135 if j<3 else 200+k*136; y=390+j*150
            ghostman(c,x if j<3 else 135+k*162,y,.6*pop((p*1.25*27-i)/2.2),i,['#ffd45a','#9fe0e6','#ffffff','#f7a08a'][i%4],t)
    ground(c,1240,0,'#142833','#0f1f28'); spy(c,270,1350,.86,face='smile',arms=((.3,.6),(1.9,2.4+.3*math.sin(t*10)))); ww2officer(c,810,1350,.86,'uk',-1,'smile',arms=((.3,.6),(1.9,2.4+.3*math.cos(t*10))))
    with P(c,540,1140,1+.05*math.sin(t*12)): rrect(c,-105,-100,210,180,20,RD,10); text(c,str(min(n,27)),0,42,150,CR)
def s_widow(c,t,d,p):
    sky(c,'#5d6f94','#d9c9d0'); circ(c,860,430,90,CR); hills(c,1090,40,300,'#5f7f6a',800); ground(c,1180,0,'#4a6a50','#36523d')
    with P(c,190,1230,1.2): c.new_path(); c.arc(0,-250,110,math.pi,0); c.line_to(110,0); c.line_to(-110,0); c.close_path(); fill(c,'#b9bcc4',1,10); text(c,'AGENT',0,-215,62,NV); text(c,'(FAKE)',0,-140,58,RD); stroke(c,[(-60,-90),(60,-90)],'#8a8d98',8)
    for i in range(4): x=90+i*66; stroke(c,[(x,1240),(x+6*math.sin(t*3+i),1190)],'#36523d',8); circ(c,x+6*math.sin(t*3+i),1185,15,['#ffd45a','#f7a08a'][i%2],5)
    s=.06*math.sin(t*8); A=((.1,.3),(1.25,1.45+s)); X=890 if p<.05 else 890; ww2officer(c,X,1345,1.35,'de',-1,'ok' if p<.72 else 'shock',arms=A)
    hx,hy=hand_at(A[1],1.35,X,1345,-1); gone=clamp((p-.72)/.08)
    if p>.3 or 1:
        c.push_group(); 
        with P(c,515,1345,1.0): 
            for col,w,ds in(('#ffffff',9,[20,13]),):
                c.new_path(); c.move_to(-120,0); c.curve_to(-70,-160,-80,-330,-40,-360); c.line_to(40,-360); c.curve_to(80,-330,70,-160,120,0); c.close_path(); c.set_source_rgba(*rgb(col,.25)); c.fill_preserve(); c.set_source_rgba(*rgb(col)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_dash(ds,t*30); c.stroke()
                c.new_path(); c.arc(0,-420,60,0,7); c.set_source_rgba(*rgb(col,.25)); c.fill_preserve(); c.set_source_rgba(*rgb(col)); c.stroke(); c.new_path(); c.move_to(-90,-330); c.curve_to(-110,-540,110,-540,90,-330); c.set_source_rgba(*rgb(col)); c.stroke(); c.set_dash([])
            text(c,'WIDOW',0,-170,76,'#ffffff',outline=7,oc=NV)
        c.pop_group_to_source(); c.paint_with_alpha(1-gone)
    fall=ease((p-.78)/.12); by=lerp(hy+60,1310,fall)
    with P(c,hx-25,by,1.0): c.new_path(); c.move_to(-30,-70); c.curve_to(-100,0,-90,70,0,70); c.curve_to(90,70,100,0,30,-70); c.close_path(); fill(c,'#c98d55',1,9); stroke(c,[(-34,-62),(34,-62)],'#8f2430',14); circ(c,0,14,34,'#ffd45a',7); [circ(c,(i-2)*52*fall,60-abs(i-2)*6*fall,18,'#ffd45a',5) for i in range(5) if fall>.6]
    if .12<p<.72: sign(c,'PENSION',560,400,440,130,'#ffd45a',NV,pop((p-.12)/.07))
    elif p>=.72: sign(c,'NO WIDOW!',540,400,680,144,RD,CR,pop((p-.72)/.06),-.05)
def s_dday(c,t,d,p):
    if p<.62:
        q=p/.62; c.set_source_rgba(*rgb('#4f9fb5')); c.paint()
        for i in range(24): arcline(c,(i*211)%1080+8*math.sin(t*2+i),560+(i*97)%520,24,3.6,5.8,'#3f879c',7)
        blob(c,[(-80,200),(-80,560),(120,600),(300,570),(480,610),(640,560),(800,560),(930,500),(900,400),(1000,300),(980,150)],'#8fc07a',11)
        blob(c,[(-80,1160),(60,1120),(150,1150),(180,980),(260,990),(270,1100),(420,1120),(560,1060),(700,980),(790,900),(860,720),(960,650),(1180,600),(1180,2000),(-80,2000)],'#e8c98a',11)
        text(c,'ENGLAND',420,500,110,NV); text(c,'FRANCE',800,1210,110,NV); circ(c,860,745,20,RD,7); text(c,'CALAIS',960,850,78,RD); text(c,'NORMANDY',330,1230,70,NV)
        for i in range(3):
            u=ease(clamp(q*3-.1*i)); x=300+i*75; stroke(c,[(x,640),(x,lerp(640,1040,u))],INK,38); stroke(c,[(x,640),(x,lerp(640,1040,u))],CR,20); y=lerp(640,1040,u); poly(c,[(x-36,y-6),(x+36,y-6),(x,y+46)],CR,8)
        if q>.4:
            u=ease((q-.4)*3); g=1+.05*math.sin(t*12); c.save(); c.set_dash([44,26],-t*90); c.set_line_cap(cairo.LINE_CAP_BUTT); c.new_path(); c.move_to(730,470); c.line_to(lerp(730,835,u),lerp(470,655,u)); c.set_source_rgba(*rgb(RD)); c.set_line_width(60); c.stroke(); c.restore()
            if q>.6: 
                with P(c,700,690,pop((q-.6)/.1)*g,-.1): circ(c,0,0,86,RD,10); text(c,'?!',0,46,124,CR)
        sign(c,'JUNE 1944',330,250,460,96,CR,RD,pop(p/.06))
    else:
        q=(p-.62)/.38; sky(c,'#f0b07a','#ffe9c0',900); circ(c,800,560,110,CR); c.rectangle(0,760,W,300); fill(c,'#5f9fae'); [arcline(c,(i*170)%1100,810+(i%4)*56+5*math.sin(t*2+i),34,3.6,5.8,'#8fc4cc',8) for i in range(14)]
        ground(c,1040,0,'#e6c88a','#c9a35f')
        halftrack(c,300,1200,1.0,t); halftrack(c,850,1170,.8,t)
        for i,x in enumerate((130,430,720)): ww2officer(c,x,1360,.98,'de',1,'ok' if i!=1 else 'sleep',arms=((.2,.4),(1.5,2.75) if i==0 else (.2,1.9+.1*math.sin(t*2))))
        hx,hy=hand_at((1.5,2.75),.98,130,1360); rrect(c,hx-18,hy-26,64,34,8,'#2b2f3f',6)
        with P(c,960,1290,1): oval(c,8*math.sin(t*3),40,70,14,'#c98d55',6); circ(c,-10,0,42,'#b5694a',8); arcline(c,-10,0,22,0,5,INK,6); [stroke(c,[(54,34),(66+d*8,0)],INK,6) for d in(-1,1)]
        sign(c,'STILL WAITING...',540,400,740,120,CR,GR,pop(q/.15)); 
        for i in range(3): u=(t*.6+i/3)%1; text(c,'Z',470+60*u,880-130*u,40+40*u,NV)
def s_medals(c,t,d,p):
    q=p>.52; c.set_source_rgba(*rgb('#53675f' if not q else '#2f5f96')); c.paint(); rays(c,540,820,t,'#73897f' if not q else '#4f86c4',.65)
    u=(p if not q else p-.52)/.5; dy=lerp(-900,0,pop(u/.3)); 
    with P(c,540,300+dy,1,.16*math.sin(t*5)*(1-u*.6)): (britmedal if q else ironcross)(c,0,600,215)
    for i in range(6): a=i*1.047+t; x,y=540+400*math.cos(a),880+330*math.sin(a); g=22+12*math.sin(t*8+i); poly(c,[(x,y-g*2),(x+g*.4,y-g*.4),(x+g*2,y),(x+g*.4,y+g*.4),(x,y+g*2),(x-g*.4,y+g*.4),(x-g*2,y),(x-g*.4,y-g*.4)],'#fff6d0',5)
    sign(c,'FROM BRITAIN' if q else 'FROM GERMANY',540,1215,680,100,RD if q else GR,CR,1,.02); sign(c,'DECEMBER 1944' if q else 'JULY 1944',320,330,560,84,CR,NV)
def s_news(c,t,d,p):
    c.set_source_rgba(*rgb('#6a4a6a')); c.paint(); rays(c,540,780,t,'#825e80',.6); q=ease(p*3.2)
    rrect(c,-20,1235,1120,700,8,'#4a3248',10)
    for x,cc in((130,'#ffd45a'),(950,'#ffd45a')):
        rrect(c,x-32,1040,64,200,8,CR,8); f=8*math.sin(t*15+x); circ(c,x,990,80+4*math.sin(t*12+x),cc,a=.2); poly(c,[(x-20,1024),(x-22,985),(x+f,925),(x+22,985),(x+20,1024)],'#ffb52e',6)
    with P(c,540,lerp(300,790,q),lerp(.5,1,q),.02*math.sin(t*3)):
        rrect(c,-300,-400,600,800,14,'#c98a2a',12); rrect(c,-250,-350,500,700,6,'#b9c9c4',9)
        c.save(); c.rectangle(-246,-346,492,692); c.clip(); spy(c,-10,690,1.75,face='smile' if p>.6 else 'ok',arms=((.2,.4),(.4,.9))); c.restore()
        c.save(); c.rectangle(-306,-406,612,812); c.clip(); stroke(c,[(80,-480),(380,-180)],INK,86); stroke(c,[(80,-480),(380,-180)],'#2b2430',66); c.restore()
        rrect(c,-230,290,460,150,14,CR,9); text(c,'1912 - 1949',0,400,92,NV)
    sign(c,'MALARIA',290,340,460,120,RD,CR,pop((p-.6)/.1)) if p>.6 else None
    x,y=540+430*math.sin(t*2.3),620+260*math.sin(t*3.7)
    with P(c,x,y,1.5,.3*math.sin(t*5)):
        for d_ in(-1,1): oval(c,-8,-26,14,30+10*math.sin(t*60)*d_,'#dff2f2',5); [stroke(c,[(i*14,6),(i*20-8,34),(i*22,58)],INK,5) for i in(-1,0,1)]
        oval(c,0,0,34,13,'#5b4a5a',6); circ(c,38,2,13,'#5b4a5a',5); stroke(c,[(48,6),(84,26)],INK,6)
def s_alive(c,t,d,p):
    sky(c,'#38b6c4','#fff0b8',1000); circ(c,240,480,100,CR); sea(c,900,t,'#2a93a8','#6fcad4'); ground(c,1120,0,'#f2d590','#d9b05f')
    palm(c,120,1330,1.75,.02*math.sin(t*2)); palm(c,1000,1330,1.6,-.03+.02*math.sin(t*2))
    s=.05*math.sin(t*2.4)
    with P(c,545,1395,1.5): spy(c,0,0,1,hat=True,beard=True,glasses=True,coat='#e8644a',face='smile',arms=((.5,1.1),(.8+s,1.75+s)))
    hx,hy=hand_at((.8+s,1.75+s),1.5,545,1395); poly(c,[(hx-26,hy-120),(hx+34,hy-120),(hx+20,hy),(hx-10,hy)],'#ffd45a',8); stroke(c,[(hx+10,hy-110),(hx+44,hy-180)],RD,10)
    with P(c,500,950,.32,s): ironcross(c,0,150,100)
    with P(c,590,950,.32,s): britmedal(c,0,150,100)
    sign(c,'VENEZUELA',600,400,600,124,'#ffd45a',RD,pop((p-.45)/.09)) if p>.45 else sign(c,'ANOTHER LIE!',600,400,680,124,RD,CR,pop(p/.08),-.05)
SCENES=[
("This spy got medals from both sides of the same war.",s_hook),
("Germany thought he was its man in London. He was in Lisbon, with a guidebook.",s_lisbon),
("He wrote that men in Glasgow would do anything for a litre of wine.",s_wine),
("Germany believed him.",s_believe),
("In 1942, Britain took him on. Code name, Garbo.",s_hire),
("Together, they made up 27 secret agents.",s_agents),
("When one died, Germany agreed to pay his widow a pension. There was no widow.",s_widow),
("After D-Day, he said the real attack was still coming. So German divisions sat and waited.",s_dday),
("Germany gave him the Iron Cross. Britain gave him an MBE.",s_medals),
("Then came the news: he had died of malaria.",s_news),
("Another lie. He was alive, in Venezuela.",s_alive)]
SAY['Calais']='Callay'
SFX=[(0,0,'whoosh',.5),(0,.35,'pop',.6),(1,.03,'pop',.5),(1,.47,'whoosh',.6),(2,.02,'pop',.5),(3,.38,'thud',1),(4,.55,'thud',.8),(5,.1,'pop',.4),(5,.4,'pop',.4),(5,.7,'pop',.5),(6,.12,'pop',.5),(6,.72,'thud',.9),(7,.38,'whoosh',.5),(7,.62,'pop',.6),(8,.02,'whoosh',.7),(8,.52,'whoosh',.7),(9,.02,'whoosh',.7),(9,.3,'thud',.8),(10,.02,'pop',.6),(10,.45,'cheer',.4)]
