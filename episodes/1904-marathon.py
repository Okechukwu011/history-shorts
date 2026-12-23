from art import *
TITLE='He Finished the Olympic Marathon First... by Car #shorts'
DESCRIPTION='''The 1904 Olympic marathon in St. Louis had a hitchhiker, bad apples, wild dogs and a winner who was given poison.

Sources: International Olympic Committee, Smithsonian Magazine.
Script, voice and animation made with AI.

#history #olympics #shorts'''
TAGS=['history','olympics','1904 olympics','marathon','history facts','weird history']
SOURCES=['https://www.olympics.com/ioc/news/the-strange-case-of-the-st-louis-1904-marathon','https://www.smithsonianmag.com/history/how-the-1904-marathon-became-one-of-the-weirdest-olympic-events-of-all-time-14910747/']
VOICE='am_michael'; SPEED=1.12; MOOD='playful'; SEED=4
SAY={'1904':'nineteen oh four','Lorz':'Lorts','Félix Carvajal':'Fay-leex Carva-hall','Taunyane':'Town-yah-nay','30th':'thirtieth'}
G=1160
LORZ=dict(num=31,shorts='#2f5d62',hair='#6b4327'); FEL=dict(skin='#d79d6c',shirt='#fffaf0',shorts='#4c4a6b',tache=True,cap='#7a5230',hair='#22140d')
LEN=dict(skin='#6d4329',shirt='#e8b23a',shorts='#a8322a',hair='#1a100b',num=35); HICKS=dict(num=20,shirt='#fffaf0',shorts='#a8322a',hair='#22140d',tache=True)
def road(c,t,v=520,top='#f0a35a',bot='#fbe3b0',trees=True):
    sky(c,top,bot); circ(c,830,400,110,'#fff1c4',a=.9); cloud(c,(260-t*22)%1500-200,430,1.1); cloud(c,(980-t*30)%1500-200,640,.8)
    hills(c,960,46,t*v*.15,'#c98a4b'); hills(c,1045,34,t*v*.35+300,'#a77b3c',520)
    if trees:
        for i in range(4): tree(c,(i*430-t*v*.7)%1720-220,G+4,.95,sway=.03*math.sin(t*3+i))
    ground(c,G,t*v,'#d8a766','#a87440')
def stadium(c,t,cheer=1):
    sky(c,'#5fa3a3','#f4e2b5'); cloud(c,250+t*12,400,1); cloud(c,840-t*12,330,.8)
    for i in range(7):
        x=80+i*155; stroke(c,[(x,640),(x,500)],INK,8); w=12*math.sin(t*5+i); poly(c,[(x,500),(x+84,522+w),(x,548)],['#a8322a','#f2b632','#2f5d62'][i%3],5)
    c.rectangle(0,640,W,400); fill(c,'#b98a55')
    for y,s,k in((720,1,.8),(840,2,.9),(960,3,1)): c.rectangle(0,y+40,W,14); fill(c,'#7a5230'); crowd(c,y,t,12,cheer,s,k)
    c.rectangle(0,1040,W,30); fill(c,'#7a5230'); ground(c,1070,0,'#c9683f','#96452a')
    for y in(1200,1500): c.rectangle(0,y,W,7); fill(c,'#fff3d6',.6)
def s_hook(c,t,d,p):
    if p<.62:
        stadium(c,t); x=lerp(-150,560,ease(p/.55))
        for q in(-1,1): stroke(c,[(700+q*150,1270),(700+q*150,820)],INK,22); stroke(c,[(700+q*150,1270),(700+q*150,820)],'#fff3d6',12)
        rrect(c,540,770,320,96,8,'#a8322a',8); text(c,'FINISH',700,848,72,'#fff3d6')
        person(c,x,1290,1.45,t*13,face='smile',**LORZ)
    else:
        u=t-d*.62; sky(c,'#f2b632','#f7d57c'); rays(c,540,900,t,'#fff1c4',.5); ground(c,G,t*900,'#d8a766','#a87440'); dust(c,250,1190,t,8)
        x=lerp(-500,540,ease(u/.45)); car(c,x,1190,1.55,t,[lambda:person(c,-95,-10,1.0,pose='sit',face='smile',wave=t,**LORZ)])
def s_start(c,t,d,p):
    road(c,t,430); circ(c,830,400,110+8*math.sin(t*5),'#fff1c4')
    for i,(x,y,k) in enumerate(((130,1175,.88),(330,1185,.92),(540,1180,.9),(760,1190,.94),(960,1178,.9))):
        o=[HICKS,LEN,FEL,LORZ,HICKS][i]; o=dict(o); dust(c,x-20,y-8,t+i*.3,4); person(c,x+14*math.sin(t*2+i),y,k,t*12+i*1.7,**o)
    for i,(x,k) in enumerate(((230,1.25),(560,1.3),(900,1.22))): dust(c,x-20,1290,t+i*.2,5); person(c,x+18*math.sin(t*1.7+i),1300,k,t*12+i*2.1,**[LEN,LORZ,FEL][i])
    if p>.42:
        with P(c,540,520,pop((p-.42)/.09),-.04): rrect(c,-330,-125,660,190,16,'#2b1d16'); text(c,'32 RUNNERS',0,28,140,'#ffd23f')
    else:
        with P(c,540,520,pop(p/.08),.03): rrect(c,-330,-125,660,190,16,'#fff3d6',8); text(c,'ST. LOUIS, 1904',0,18,96,'#a8322a')
def s_lorz(c,t,d,p):
    if p<.36:
        road(c,0,trees=True); s=clamp((t-.5)/.4)
        poly(c,[(890,1160),(890,940),(910,940),(910,1160)],'#6b4327',6); rrect(c,780,820,240,130,10,'#fff3d6',8); text(c,'9 MILES',900,914,76,INK)
        person(c,430+min(t,.5)*120,1290,1.55,t*9 if t<.5 else 0,'run' if t<.5 else 'stand',face='pain',lean=.42*s,arms=None if t<.5 else ((.5,1.5),(.35,1.7)),**LORZ)
        for i in range(3):
            q=(t*1.3+i/3)%1; oval(c,640+60*q,850-120*q+i*20,9,15,'#5fa3a3',4,)
    else:
        road(c,t,900); dust(c,260,1290,t,9)
        for i in range(2):
            x=1300-((t-d*.36)*520+i*650)%1500; person(c,x,1185,.95,t*12,face='shock',**[HICKS,FEL][i])
        car(c,540+20*math.sin(t*2),1300,1.5,t,[lambda:person(c,-95,-10,1.0,pose='sit',face='smile',wave=t,**LORZ)])
        if p>.5:
            with P(c,540,410,pop((p-.5)/.07),-.05): rrect(c,-300,-130,600,190,16,'#a8322a',8); text(c,'+11 MILES',0,26,136,'#fff3d6')
def s_cheer(c,t,d,p):
    stadium(c,t,1.3); r=random.Random(5)
    person(c,lerp(100,560,ease(p*1.5)),1300,1.7,t*10,'walk' if p>.66 else 'run',face='smile',wave=t,**LORZ)
    for i in range(60): x=r.uniform(0,W)+30*math.sin(t*3+i); y=(r.uniform(-1200,900)+t*430); (y<1500) and rrect(c,x,y,20,28,3,['#a8322a','#f2b632','#2f5d62','#fff3d6'][i%4])
def s_apple(c,t,d,p):
    sky(c,'#8fb9a0','#f7e6b8'); cloud(c,240+t*10,420,1); hills(c,980,40,100,'#8a9a4b'); hills(c,1060,26,400,'#75883c',500); ground(c,G,0,'#9aa552','#6f7d35')
    tree(c,790,1210,2.1,fruit='#d43d2a',sway=.02*math.sin(t*2)); tree(c,90,1165,1.1,fruit='#d43d2a')
    if p<.5:
        b=math.sin(t*8)*.2; person(c,430,1300,1.6,pose='stand',face='smile',arms=((.2,.5),(1.25,2.5+b)),**FEL); apple(c,548,1000+b*70,1.15)
    elif p<.62:
        c.set_source_rgba(*rgb('#c9d36a',.35)); c.paint(); person(c,400,1300,1.6,pose='stand',face='shock',lean=.15,arms=((.6,1.6),(.5,1.7)),**FEL)
        apple(c,690,900,3.2*pop((p-.5)/.05),.12*math.sin(t*20),bad=True)
    else:
        with P(c,770,1262,1.5,-1.5): person(c,0,0,1,pose='stand',face='sleep',**FEL)
        for i in range(3):
            q=(t*.45+i/3)%1; text(c,'Z',330+110*q+30*math.sin(q*6),1080-420*q,60+70*q,'#fff3d6',outline=7)
        if p>.8:
            with P(c,540,440,pop((p-.8)/.06),-.04): rrect(c,-320,-130,640,190,16,'#2b1d16'); text(c,'4TH PLACE',0,26,136,'#ffd23f')
def s_dogs(c,t,d,p):
    road(c,t,1150,'#6d8fa8','#f3dcae'); x=lerp(620,720,p)
    dust(c,x-30,1290,t,8); person(c,x+15*math.sin(t*4),1300,1.5,t*19,face='shock',lean=.18,**LEN)
    for i,(o,k,cl) in enumerate(((-300,1.15,'#7a5230'),(-470,1.0,'#4a3a33'),(-610,1.1,'#a9793f'))): dust(c,x+o-60,1290,t+i,3); dog(c,x+o+30*math.sin(t*3+i*2)+50*p,1300+i%2*24,k,t*17+i*1.4,cl)
    with P(c,540,400,pop(p/.12),.04): poly(c,[(-330,-110),(270,-110),(380,-20),(270,70),(-330,70)],'#fff3d6',9); text(c,'WRONG WAY',-30,22,118,'#a8322a')
def s_hicks(c,t,d,p):
    if p<.72:
        sky(c,'#7a2e2a','#d9763f'); rays(c,540,830,t,'#f2b632',.16); ground(c,G,0,'#8a3f2a','#5e281b')
        person(c,540,1310,1.75,pose='stand',face='ok' if p<.3 else 'shock' if p<.55 else 'dizzy',lean=.07*math.sin(t*4)*(p>.3),**HICKS)
        for i,(at,x) in enumerate(((.34,190),(.45,880),(.53,540))):
            if p<at: continue
            k=pop((p-at)/.05); w=.05*math.sin(t*5+i)
            if i==0: bottle(c,x,960,1.3*k,'#9b5a1e','BRANDY',w)
            elif i==1:
                for a,b in((-60,0),(60,10),(0,-90)): oval(c,x+a*k,900+b,50*k,64*k,'#fffaf0',8)
            else: bottle(c,x,690,1.45*k,'#4c6b4a','skull',w*2)
    else:
        stadium(c,t); q=(p-.72)/.28; x=lerp(260,600,q)
        person(c,x,1310,1.6,t*5,'walk',face='dizzy',lean=.28*math.sin(t*3.2),medal=q>.5,**HICKS)
        for i in range(4): a=t*4+i*1.57; circ(c,x+30+95*math.cos(a),575+24*math.sin(a),13,'#ffd23f',5)
def s_end(c,t,d,p):
    if p<.42:
        sky(c,'#2f5d62','#e9d3a1'); hills(c,1040,30,200,'#a77b3c'); ground(c,G,0,'#d8a766','#a87440')
        for i in range(32):
            r,q=divmod(i,8); out=i>=14; f=clamp((t-.25-(i-14)*.05)/.25) if out else 0
            with P(c,120+q*117-(20*f),700+r*150,.4,1.5*ease(f)): person(c,0,0,1,pose='stand',face='dizzy' if f>.5 else 'ok',**{**[HICKS,LEN,FEL,LORZ][i*7%4],'num':None})
        text(c,'18 OUT OF 32',540,420,130,'#ffd23f',outline=10)
    else:
        stadium(c,t); u=(p-.42)/.58
        person(c,lerp(-60,540,ease(u*1.7)),1310,1.7,t*12 if u<.6 else t*3,'run' if u<.6 else 'stand',face='smile',medal=u>.6,wave=t if u>.6 else None,**LORZ)
        with P(c,540,370,pop((u-.12)/.08),-.03): rrect(c,-370,-140,740,200,16,'#2b1d16'); text(c,'BOSTON 1905',0,24,140,'#ffd23f')
SCENES=[
("The first man to finish the 1904 Olympic marathon did it by taking a car.",s_hook),
("St. Louis, August 30th. 32 runners set off on hot, dusty roads.",s_start),
("At nine miles, Fred Lorz got cramps. So he hitched a ride for the next eleven, waving at the runners he passed.",s_lorz),
("Then he jogged into the stadium, and the crowd cheered him as the champion.",s_cheer),
("Cuba's Félix Carvajal stopped to eat some apples. They were bad. He lay down for a nap, and still came fourth.",s_apple),
("South Africa's Len Taunyane was chased a mile off course by wild dogs.",s_dogs),
("And the real winner, Thomas Hicks? His trainers gave him brandy, egg whites, and strychnine. That's rat poison. He could barely stand, but he took the gold.",s_hicks),
("18 runners never finished. And Lorz? He won the Boston Marathon the next year. On foot.",s_end)]
SFX=[(0,.62,'honk',.5),(1,.42,'pop',.4),(2,.4,'honk',.35),(2,.5,'pop',.4),(3,.1,'cheer',.35),(4,.5,'thud',.6),(4,.8,'pop',.4),(5,.05,'bark',.5),(5,.55,'bark',.45),(6,.34,'pop',.4),(6,.45,'pop',.4),(6,.53,'thud',.7),(7,.1,'whoosh',.4),(7,.6,'cheer',.3)]
