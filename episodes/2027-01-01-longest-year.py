from art import *
TITLE='The Year That Lasted 445 Days #shorts'
DESCRIPTION='''Ancient Rome, 46 BC: the calendar had drifted about three months out of step with the seasons, so Julius Caesar added three extra months. The year ran to 445 days, the longest in recorded history. His new calendar began on 1 January 45 BC.

Series: Great fixes that went wrong.
Sources: Encyclopaedia Romana (University of Chicago), Suetonius (Life of Julius Caesar, 40), University of Houston, University of Amsterdam, History.com.
Script, voice and animation made with AI.

#history #ancientrome #shorts'''
TAGS=['history','julius caesar','ancient rome','calendar','new year','leap year','46 bc','history facts']
SOURCES=['https://penelope.uchicago.edu/encyclopaedia_Romana/calendar/romancalendar.html','https://penelope.uchicago.edu/encyclopaedia_Romana/calendar/confusionis.html','https://lexundria.com/suet_jul/40/r','https://engines.egr.uh.edu/episode/2364','https://www.livedtime.humanities.uva.nl/?p=364','https://www.history.com/this-day-in-history/january-1/new-years-day','https://www.amusingplanet.com/2021/07/46-bc-445-day-year.html','https://obliquity.com/calendar/rome.html','https://en.wikipedia.org/wiki/46_BC']
VOICE='am_michael'; SPEED=1.23; MOOD='playful'; SEED=445; HI='#ffcf3f'
SAY={'445':'four hundred and forty-five','46 BC':'forty-six B.C.','365':'three hundred sixty-five','1st':'first'}
MB,RD,PU,GD='#f7eeda','#b8322e','#6b3a86','#f2b632'
def tile(c,x,y,n,k=1,r=0,hot=False):
    with P(c,x,y,k,r): rrect(c,-58,-58,116,116,10,'#ffd45a' if hot else MB,8); rrect(c,-58,-58,116,26,8,RD,6); text(c,str(n),0,42,62,INK)
def snake(t,u):
    """S-shaped path for the endless ribbon of days, u in 0..1."""
    y=lerp(-80,1420,u); return 540+430*math.sin(u*9.2+.5+.12*math.sin(t*2)),y
def ribbon(c,t,a,b,base,n=34,sp=.05):
    for i in range(n):
        u=((i/n)+t*sp)%1
        if a<=u<b:
            x,y=snake(t,u); x2,y2=snake(t,u+.01); r=math.atan2(y2-y,x2-x)-math.pi/2; tile(c,x,y,base-i*3%445,.98,clamp(-r*.35,-.5,.5))
def s_hook(c,t,d,p):
    c.set_source_rgba(*rgb('#e0603a')); c.paint(); rays(c,540,900,t,'#f08a4a',.7); ribbon(c,t,0,.62,445)
    j=10*math.sin(t*16); roman(c,540+j,1480,1.65,face='shock',arms=((-1.5,-2.6+.2*math.sin(t*14)),(1.5,2.6+.2*math.cos(t*14))),head='laurel')
    for i in range(7): tile(c,120+i*142,1215+22*math.sin(i*2+t*3),431+i,1.12,.12*math.sin(i*3+t*4))
    for i in range(7): tile(c,70+i*160,1330+16*math.sin(i*1.4+t*3),438+i,1.2,.1*math.sin(i*5+t*4),hot=i==6)
    n=int(lerp(355,445,ease(p*1.5))); k=1+.05*math.sin(t*10); tablet(c,540,360,620,270,str(n),230,k,-.04,sub=None); text(c,'DAYS',540,605,120,MB,outline=9)
def s_harvest(c,t,d,p):
    sky(c,'#6cc0cf','#fdf0c4',1000); circ(c,880,430,70,'#ffe27a'); cloud(c,250+t*18,560,1.0); hills(c,930,34,60,'#8fbf62',600); temple(c,800,975,.52)
    ground(c,980,0,'#9a6a3f','#7a4f2c')
    for j in range(4):
        for i in range(8): wheat(c,70+i*140+(j%2)*60,1060+j*95,.85+.12*j,.12*math.sin(t*3+i+j),0)
    b=abs(math.sin(t*7))*26
    roman(c,210,1300-b,1.15,face='smile',arms=((-1.6,-2.7),(1.6,2.7+.3*math.sin(t*9))),toga='#f4c95a',sash='#3f7a4a',hair='#5a2f1c')
    roman(c,905,1300-abs(math.cos(t*7))*26,1.15,flip=-1,face='smile',arms=((-1.6,-2.7),(1.6,2.7+.3*math.cos(t*9))),toga='#e98a5a',sash='#fff3d6')
    look=p>.45; roman(c,560,1330,1.3,face='shock' if look else 'ok',arms=((.2,.4),(1.2,1.0+.1*math.sin(t*5))),sash='#3f6fa0')
    hx,hy=hand_at((1.2,1.0+.1*math.sin(t*5)),1.3,560,1330)
    wheat(c,hx+14,hy-6,1.1,.1*math.sin(t*6),0)
    if look: 
        with P(c,730,700,pop((p-.45)/.12),.1): text(c,'?',0,0,210,RD,outline=12,oc=MB)
    tablet(c,540,330,820,150,'HARVEST FESTIVAL',104,pop(p/.1),.02*math.sin(t*4))
NUM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
def s_priests(c,t,d,p):
    c.set_source_rgba(*rgb('#4b2f5c')); c.paint(); rays(c,540,620,t,'#5f3f74',.6); ground(c,1230,0,'#b79a78','#8f7454')
    for x in(40,1040): column(c,x,1240,960,1.0)
    for i,s in enumerate(NUM):
        q=pop((p*9-i*.18)/.8); tablet(c,232+(i%4)*205,320+(i//4)*145,180,122,s,78,q)
    n=ease((p-.5)/.2); hx,hy=hand_at((1.9,2.5),1.25,330,1360)
    if p<=.5: tablet(c,hx+10,hy-70,190,140,'XIII?',76,1,.06*math.sin(t*8),bg='#ffd45a')
    else: tablet(c,lerp(hx+10,565,n),lerp(hy-70,765,n),190,140,'XIII?',76,1+.25*math.sin(n*3.14),.06*math.sin(t*8),bg='#ffd45a')
    roman(c,330,1360,1.25,face='smile',arms=((.3,.7),(1.9,2.5)),head='veil'); roman(c,800,1360,1.25,flip=-1,face='ok',arms=((.3,.7),(1.1+.1*math.sin(t*6),2.0)),head='veil',sash=PU,beard=True)
def s_stretch(c,t,d,p):
    sky(c,'#e39a4f','#ffe7b0',1100); temple(c,540,1150,1.25,col='#f0dcb4'); ground(c,1140,0,'#d9b98a','#b08f60')
    q=ease(p*1.25); w=.03*math.sin(t*22)*q; X=lerp(640,915,q)
    with P(c,265,1330,1.0):
        rrect(c,-130,-190,260,40,10,GD,9); [stroke(c,[(-d_*105,-160),(d_*105,0)],INK,34) for d_ in(-1,1)]; [stroke(c,[(-d_*105,-160),(d_*105,0)],GD,19) for d_ in(-1,1)]
        c.save(); c.rectangle(-300,-800,600,640); c.clip(); roman(c,0,20,1.15,face='smile',arms=((-.4,.3),(.3,1.5)),head='laurel',sash=PU,hair='#8a8078'); c.restore()
        rrect(c,-96,-206,192,34,16,MB,8)
    roman(c,X,1345,1.3,ph=t*8,pose='walk' if q<1 else 'stand',flip=-1,face='pain' if p>.3 else 'ok',arms=((.7,1.3),(.75,1.35)),head='veil',lean=.16)
    x0,x1=375,X-120; y0=1075; n=7
    c.new_path(); c.move_to(x0,y0-95); c.curve_to(lerp(x0,x1,.35),y0-95+70*q,lerp(x0,x1,.65),y0-95+70*q,x1,y0-95); c.line_to(x1,y0+95); c.curve_to(lerp(x0,x1,.65),y0+95-70*q,lerp(x0,x1,.35),y0+95-70*q,x0,y0+95); c.close_path(); fill(c,MB,1,10)
    for i in range(1,n): xx=lerp(x0,x1,i/n); s=70*q*math.sin(i/n*3.14)*.75; stroke(c,[(xx,y0-88+s),(xx,y0+88-s)],RD,8)
    with P(c,(x0+x1)/2,y0,1,0,1): 
        c.save(); c.scale((x1-x0)/330,1); text(c,'1 YEAR',0,34+6*w,96,INK); c.restore()
    for xx in(x0,x1): rrect(c,xx-20,y0-112,40,224,14,GD,8)
    tablet(c,540,330,760,150,'STILL IN POWER!',100,pop((p-.35)/.1),-.03) if p>.35 else None
def caesar(c,x,y,k,**kw): kw.setdefault('sash',RD); roman(c,x,y,k,head='laurel',hair='#7a6a5a',**kw)
def s_cram(c,t,d,p):
    c.set_source_rgba(*rgb('#2f8f8a')); c.paint(); rays(c,620,800,t,'#45a8a0',.6); ground(c,1250,0,'#e0c89a','#b59a68')
    n=0; hit=0
    for i in range(3):
        a=.22+i*.24; u=clamp((p-a+.16)/.16); 
        if p>=a: n+=1; hit=max(hit,1-clamp((p-a)/.08))
    bl=min(1,n/3+.12*hit)
    for i in range(3):
        a=.22+i*.24; u=(p-a+.16)/.16
        if 0<u<1: tablet(c,lerp(330,690,ease(u)),lerp(760,840,u)-330*math.sin(u*3.14),250,130,'+1 MONTH',62,1,.5*math.sin(u*6),bg='#ffd45a')
    for i in range(5):
        if n>i*.7: tile(c,610+i*40,805-abs(i-2)*-14,[9,3,27,14,6][i],.7,-.4+i*.2)
    amphora(c,690,1345,1.05,bl,'46 BC','' if n<3 else '445 DAYS',.03*math.sin(t*40)*(hit+(.5 if n==3 else 0)))
    th=1.5+.9*math.sin(p*3.14*2/.24*1.0); caesar(c,260,1365,1.45,face='pain' if n<3 else 'smile',arms=((.3,.7),(1.5,2.5-.5*hit)))
    if n: 
        with P(c,690,500,1+.25*hit,-.05): text(c,f'+{n}',0,0,230,MB,outline=14)
def s_conf(c,t,d,p):
    c.set_source_rgba(*rgb('#f0b43c')); c.paint(); rays(c,540,820,t*3,'#f7cd6a',.8)
    for i in range(7):
        a=i*.9+t*1.4; tile(c,540+440*math.cos(a),850+300*math.sin(a),[12,1,29,7,445,31,3][i],1,a)
    for i,(x,f) in enumerate(((210,1),(540,-1),(870,1))):
        with P(c,x,1350,1.15,.1*math.sin(t*7+i*2)): roman(c,0,0,1,flip=f,face='dizzy',arms=((-.9,-2.6),(.9,2.6+.2*math.sin(t*9+i))),sash=[RD,PU,'#3f7a4a'][i],toga=[MB,'#dfe9ee','#fbe0b8'][i],hair=['#3a2417','#8a4a24','#9a948a'][i])
        for j in range(3): q=t*5+j*2.1; text(c,'?',x+f*8+75*math.cos(q),785+18*math.sin(q),70,RD,outline=6,oc=MB)
    with P(c,540,500+lerp(-500,0,pop(p/.16)),1,-.02): rrect(c,-430,-180,860,330,14,'#d8c59b',11); rrect(c,-415,-168,830,298,10,MB); text(c,'THE LAST YEAR',0,-30,128,RD); text(c,'OF CONFUSION',0,105,128,RD)
def s_new(c,t,d,p):
    if p<.42:
        q=p/.42; sky(c,'#f0785a','#ffe9a8',1000); rays(c,540,820,t,'#fff0b8',.5); circ(c,540,lerp(960,740,ease(q)),150,'#ffe27a',8); temple(c,190,1130,.72); temple(c,890,1130,.72); ground(c,1120,0,'#e3c793','#b99b66')
        caesar(c,540,1230,1.3,face='smile',arms=((-1.3,-2.5),(1.3,2.5+.1*math.sin(t*8))))
        for i in range(6): roman(c,90+i*180,1500-abs(math.sin(t*7+i*1.3))*26,.85,flip=1 if i<3 else -1,face='smile',arms=((-1.5,-2.7),(1.5,2.7)),toga=[MB,'#dfe9ee','#f4c95a','#fbe0b8','#e98a5a',MB][i],sash=[PU,RD,'#3f7a4a','#3f6fa0',MB,RD][i],hair=['#3a2417','#8a4a24','#1f1712'][i%3],skin=['#dfa67a','#b97a50','#8a5a3a'][i%3])
        with P(c,540,420,pop(q/.2),.02*math.sin(t*5)): rrect(c,-330,-160,660,320,14,'#d8c59b',11); rrect(c,-316,-148,632,288,10,MB); text(c,'JANUARY 1',0,-4,150,RD); text(c,'45 BC',0,112,92,INK)
    else:
        q=(p-.42)/.58; c.set_source_rgba(*rgb('#3f6fa0')); c.paint(); rays(c,540,820,t,'#5385b8',.6); ground(c,1000,0,'#e3c793','#b99b66')
        text(c,'365 DAYS',540,430,190,MB,outline=13)
        for i in range(4):
            x=165+i*250; l=i==3; h=abs(math.sin(t*6))*120*(q>.45) if l else 0
            tablet(c,x,1170,216,230,f'YEAR {i+1}',66,pop((q*6-i*.5)/.7))
            if l and q>.4: tablet(c,x,965-h,216,150,'+1 DAY',74,pop((q-.4)/.1),.12*math.sin(t*6),bg='#ffd45a')
        roman(c,420,1045,1.05,head='laurel',hair='#7a6a5a',face='smile',arms=((-.5,-1.2),(1.3,2.1+.1*math.sin(t*7))))
def s_miscount(c,t,d,p):
    c.set_source_rgba(*rgb('#4b2f5c')); c.paint(); rays(c,540,800,t,'#5f3f74',.6); ground(c,1230,0,'#b79a78','#8f7454')
    for x in(40,1040): column(c,x,1240,960,1.0)
    for i in range(3):
        a=.3+i*.14
        if p>a-.02: tablet(c,265+i*275,560,240,180,str(i+1),140,pop((p-a+.02)/.07))
    if p>.66:
        u=(p-.66)/.1; tablet(c,815,lerp(200,725,pop(u)),270,140,'+1 DAY',88,1,.1*math.sin(t*8),bg='#ffd45a')
    roman(c,300,1365,1.08,face='smile' if p>.3 else 'shock',arms=((.3,.7),(1.5,2.5+.25*math.sin(t*10))),head='veil'); roman(c,790,1365,1.08,flip=-1,face='ok' if p<.78 else 'shock',arms=((.3,.7),(1.1,2.2+.2*math.sin(t*9))),head='veil',sash=PU,beard=True)
    tablet(c,540,340,800,150,'TOO EARLY!' if p>.84 else 'EVERY 3 YEARS?' if p>.6 else 'STILL CONFUSED',104,pop(p/.1) if p<.6 else pop((p-.6)/.08),-.02)
def s_aug(c,t,d,p):
    sky(c,'#57a5c4','#f6ecd0',1100); temple(c,560,1160,1.1,roof='#8f5fae'); ground(c,1150,0,'#e3c793','#b99b66')
    sw=.5*math.sin(t*9); a=(1.0+.25*math.sin(t*9),1.1+.25*math.sin(t*9)); roman(c,330,1360,1.5,face='ok',arms=((.6,1.2),a),head='laurel',toga='#a06bc0',sash=GD,hair='#b98a4a')
    hx,hy=hand_at(a,1.5,330,1360); bx,by=hx+150+50*math.sin(t*9),1340
    for w,q in((26,INK),(14,'#a8713f')): stroke(c,[(hx-50,hy-190),(bx,by-60)],q,w)
    poly(c,[(bx-24,by-80),(bx+30,by-80),(bx+80,by+14),(bx-50,by+14)],'#e8c468',8); [stroke(c,[(bx-20+i*22,by-50),(bx-30+i*30,by+6)],'#a8843a',5) for i in range(4)]
    for i in range(4):
        u=clamp((p*4.4-i)/1.1); x=lerp(760+i*20,1260,u*u); y=1290-i*30-260*math.sin(u*3.1)
        if u<1: tablet(c,x,y if u>0 else 1290-i*112,250,110,'LEAP DAY',66,1,u*5,bg='#ffd45a')
    dust(c,bx+60,1340,t,5,'#fff0cf')
    with P(c,540,350,pop((p-.25)/.1),-.05): 
        if p>.25: rrect(c,-390,-95,780,190,16,RD,10); rrect(c,-372,-77,744,154,10,MB); text(c,'CANCELLED',0,62,170,RD)
def s_july(c,t,d,p):
    c.set_source_rgba(*rgb('#e0603a')); c.paint(); rays(c,540,800,t,'#f08a4a',.7); ground(c,1250,0,'#7a3a34','#5a2824')
    rrect(c,190,1120,300,190,8,'#d8c59b',10); text(c,'CAESAR',340,1235,76,INK)
    roman(c,340,1130,1.35,head='laurel',toga='#ece8dc',sash='#c9c2ae',skin='#ddd6c4',hair='#bdb5a0',face='smile',arms=((-.5,-.3),(1.3,2.3)))
    fl=clamp((p-.35)/.2); kx=abs(math.cos(fl*math.pi)); new=fl>.5
    with P(c,770,800,1,.03*math.sin(t*4),max(.03,kx)): rrect(c,-235,-250,470,500,18,MB,11); rrect(c,-235,-250,470,110,14,RD,9); text(c,'JULY' if new else 'QUINTILIS',0,50 if new else 30,210 if new else 104,INK); [circ(c,-165+i*55,120+j*55,16,'#ffd45a' if (i+j)%3==0 else '#d8c59b',4) for i in range(7) for j in range(2)]
    if new:
        for i in range(16): u=(t*.7+i/16)%1; a=i*2.4; tile_c=['#ffd45a','#7db35c','#fff3d6','#6fb6d9'][i%4]; rrect(c,770+340*math.cos(a)*u-9,760+340*math.sin(a)*u+220*u*u-9,20,20,4,tile_c,4)
def s_end(c,t,d,p):
    c.set_source_rgba(*rgb('#9fc7c4')); c.paint(); 
    for i in range(0,12): c.rectangle(i*96,0,46,1200); fill(c,'#aed3cf')
    rrect(c,90,330,400,480,12,MB,10); rrect(c,90,330,400,110,10,'#3f6fa0',9); text(c,'JANUARY',290,412,80,MB)
    for i in range(31): x=130+(i%7)*53; y=485+(i//7)*62; rrect(c,x-18,y-18,38,38,5,'#ffd45a' if i==0 else '#e4d9bd',3)
    c.rectangle(0,1200,W,720); fill(c,'#8a5a3c'); c.rectangle(0,1200,W,14); fill(c,'#6a432b')
    person(c,300,1400,1.35,pose='stand',face='sleep' if p<.55 else 'shock',shirt='#e0603a',shorts='#2f4a6a',hair='#1f1712',skin='#8a5a3a',trousers=True,arms=((.1,.2),(.5,2.4) if p<.55 else (1.5,2.7)))
    q=ease((p-.3)/.3); caesar(c,lerp(1350,830,q),1400,1.45,flip=-1,face='smile',arms=((.3,.6),(1.3,2.0+.15*math.sin(t*8))))
    if p>.5:
        u=ease((p-.5)/.5)
        for i in range(int(44*u)): tile(c,(i*173)%1080,lerp(-100,140+(i*97)%1150,clamp(u*3-i/22)),445-i,1.1,.3*math.sin(i*3+t*3))
SCENES=[
("One year in history lasted 445 days.",s_hook),
("Rome's calendar had slipped so far that harvest festivals missed the harvest.",s_harvest),
("Priests were meant to fix it by adding extra months.",s_priests),
("But some stretched the year to keep their friends in power.",s_stretch),
("So in 46 BC, Julius Caesar crammed in three extra months.",s_cram),
("It was called the last year of confusion.",s_conf),
("On January 1st, his new calendar began. 365 days, plus a leap day every fourth year.",s_new),
("But the confusion wasn't over. The priests miscounted, and added one every three years.",s_miscount),
("Emperor Augustus had to cancel leap days for years to fix it.",s_aug),
("Caesar still got July named after him.",s_july),
("So if this year feels long, just remember his.",s_end)]
SFX=[(0,0,'whoosh',.6),(0,.6,'pop',.6),(1,.02,'cheer',.35),(1,.45,'pop',.6),(2,.05,'pop',.5),(2,.68,'thud',.7),(3,.1,'whoosh',.5),(3,.35,'pop',.5),(4,.22,'thud',.8),(4,.46,'thud',.9),(4,.70,'thud',1),(5,.05,'whoosh',.6),(5,.16,'thud',.6),(6,.03,'cheer',.4),(6,.42,'whoosh',.5),(6,.66,'pop',.6),(7,.3,'pop',.4),(7,.44,'pop',.4),(7,.58,'pop',.4),(7,.78,'thud',.9),(8,.05,'whoosh',.5),(8,.25,'thud',.8),(8,.5,'whoosh',.5),(9,.45,'pop',.6),(9,.5,'cheer',.3),(10,.5,'whoosh',.8)]
