from art import *
TITLE='The Unicorn That Was Really a Giraffe #shorts'
DESCRIPTION='''China, 1414: a giraffe sent from Bengal reached the court of the Yongle Emperor in the age of Admiral Zheng He's voyages, and people took it for a qilin, the Chinese unicorn. In 1415 another came from Malindi, in what is now Kenya.

Series: Great misunderstandings in history.
Sources: the Ming court records (Ming Shi-lu, translated by Geoff Wade, National University of Singapore), The Metropolitan Museum of Art, Smithsonian Magazine, Science News, World History Encyclopedia, Nippon.com. The emperor's question is paraphrased from the court record of December 1415.
Script, voice and animation made with AI.

#history #giraffe #shorts'''
TAGS=['history','giraffe','qilin','unicorn','ming dynasty','zheng he','1414','history facts']
SOURCES=['https://epress.nus.edu.sg/msl/reign/yong-le/year-12-month-9-day-7','https://epress.nus.edu.sg/msl/reign/yong-le/year-13-month-11-day-7','https://epress.nus.edu.sg/msl/reign/yong-le/year-13-month-11-day-19','https://metmuseum.org/art/collection/search/51649','https://www.smithsonianmag.com/smart-news/peculiar-story-giraffes-medieval-china-180963737/','https://www.sciencenews.org/blog/wild-things/giraffes-sailed-medieval-china','https://www.worldhistory.org/qilin/','https://projects.mcah.columbia.edu/jaanus/node/3013','https://www.nippon.com/en/nipponblog/m00079/','https://en.wikipedia.org/wiki/Qilin']
VOICE='af_heart'; SPEED=1.13; MOOD='playful'; SEED=1414; HI='#ffcf3f'
SAY={'1414':'fourteen fourteen','Bengal':'Ben-gawl'}
CR,NV,RD,JD='#fff3d6','#241f3f','#c4302b','#1f7f74'
def sign(c,s,x,y,w,size,bg=CR,fg=NV,k=1,r=-.03):
    with P(c,x,y,k,r): rrect(c,-w/2,-size*.75,w,size*1.5,14,bg,8); text(c,s,0,size*.37,size,fg)
def bubble(c,x,y,w,h,tx,ty,k=1,col=CR):
    with P(c,x,y,k):
        poly(c,[(-40 if tx<0 else 0,h/2-14),(60 if tx>0 else 40,h/2-14),(tx,ty)],col,9); rrect(c,-w/2,-h/2,w,h,46,col,9); poly(c,[(-34 if tx<0 else 6,h/2-20),(54 if tx>0 else 34,h/2-20),(tx*.9,ty*.86)],col)
def court(c,t,off=0,gate=True,top='#39a5a0',bot='#ffe9bd'):
    sky(c,top,bot); cloudlet(c,(180+t*22-off*.1)%1300-100,360,.9); cloudlet(c,(820+t*16-off*.1)%1300-100,480,.7)
    if gate: palace(c,540-off*.25,1170,1.12)
    ground(c,1165,off,'#d9c3a0','#b39a78')
    for i in range(-1,8): x=i*190-off%190; stroke(c,[(x+95,1180),(540+(x+95-540)*2.2,1920)],'#c4ab86',5)
def tick(c,x,y,k):
    stroke(c,[(x-26*k,y),(x-6*k,y+24*k),(x+34*k,y-32*k)],INK,30*k); stroke(c,[(x-26*k,y),(x-6*k,y+24*k),(x+34*k,y-32*k)],'#3fae5a',17*k)
def s_hook(c,t,d,p):
    q=ease(p/.5); court(c,t,t*60)
    for i,(x,r) in enumerate(((120,'#2f6fa8'),(945,'#7a3f8f'))):
        j=abs(math.sin(t*8+i))*24; ming(c,x,1330-j,1.12,flip=1 if i==0 else -1,face='shock',robe=r,arms=((.8,2.4),(1.2,2.7+.2*math.sin(t*12))))
    giraffe(c,lerp(400,500,q),1345,1.14,t*7,1 if p<.62 else .15,face='ok' if p<.6 else 'proud',t=t,chew=1)
    if p>.55:
        with P(c,330,400,pop((p-.55)/.1),-.06+.02*math.sin(t*10)):
            poly(c,[((270+(46 if i%2 else 0))*math.cos(i*.2618),(118+(30 if i%2 else 0))*math.sin(i*.2618)) for i in range(24)],RD,10); text(c,'UNICORN!',0,40,108,CR)
def s_list(c,t,d,p):
    c.set_source_rgba(*rgb('#e9874a')); c.paint(); rays(c,700,800,t,'#f7b45a',.45); ground(c,1230,0,'#b5532f','#8a3a22')
    giraffe(c,730,1345,1.12,0,0,-1,face='ok' if p<.75 else 'proud',t=t,chew=1,tail=3*math.sin(t*4) if p>.3 else 0)
    # highlight rings: body, tail, horns
    tg=((730,925,250,150),(955,1050,90,120),(470,385,105,85))
    st=(.18,.42,.62); n=sum(p>s for s in st)-1
    if n>=0:
        x,y,a,b=tg[n]; g=1+.06*math.sin(t*12)
        c.save(); c.translate(x,y); c.scale(a*g,b*g); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*rgb(INK)); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgba(*rgb('#ffffff')); c.set_line_width(14); c.stroke()
    with P(c,215,820,1,-.03):
        rrect(c,-185,-250,370,540,16,CR,10); rrect(c,-185,-250,370,96,16,JD,9); text(c,'UNICORN?',0,-178,72,CR)
        for i,s in enumerate(('DEER BODY','OX TAIL','HORN')):
            y=-70+i*130; rrect(c,-165,y-36,72,72,8,'#ffffff',7); text(c,s,-78,y+22,58,NV,align='l')
            if p>st[i]+.12: tick(c,-128,y,pop((p-st[i]-.12)/.05))
def s_qilin(c,t,d,p):
    sky(c,'#f6d58a','#fff3cf'); circ(c,770,560,170,'#e8603a',a=.85)
    for i in range(5): cloudlet(c,(i*290-t*70)%1450-180,420+(i%3)*170,1.0+.2*(i%2),'#fff9ea','#b98f4a')
    hills(c,1090,60,t*120,'#7fb89a',800); c.rectangle(0,1240,W,H); fill(c,'#4f9a62')
    r=random.Random(2)
    for i in range(42):
        x=(i*31-t*200)%1300-100; h=r.uniform(50,110); s=8*math.sin(t*4+i); poly(c,[(x-10,1250),(x+s,1250-h),(x+10,1250)],['#4f9a62','#6fb56a','#3f8050'][i%3],4)
        if i%6==0: circ(c,x+s,1250-h,17,'#ffd45a',5); circ(c,x+s,1250-h,7,'#e8603a')
    qilin(c,540,1120+14*math.sin(t*4),1.22,t*8,1,t=t)
    for i in range(3): cloudlet(c,350+i*210,1140+8*math.sin(t*5+i),.62,'#ffffff')
    sign(c,'QILIN',250,330,360,150,RD,CR,pop((p-.16)/.08)) if p>.16 else None
def s_ruler(c,t,d,p):
    c.set_source_rgba(*rgb('#5a1f2e')); c.paint(); rays(c,300,800,t,'#a83a3f',.35)
    for x in(60,1020): rrect(c,x-45,280,90,900,8,'#c4372f',9); [stroke(c,[(x-40,340+i*150+20*math.sin(t+i)),(x+40,300+i*150+20*math.sin(t+i))],'#f2b632',12) for i in range(6)]
    ground(c,1190,0,'#8f5a3a','#6b3f28'); throne(c,330,1290,1.15)
    ming(c,330,1105,1.35,'emperor',lap=True,face='smile' if p>.4 else 'ok',arms=((.5,1.2),(.6,1.4)))
    if p>.3:
        q=(p-.3)/.7; k=pop(q/.2)
        qilin(c,800,1335,.82*k,t*5,0,-1,t=t); 
        for i in range(8): a=i*.785; u=clamp(q*2.2); circ(c,800+math.cos(a)*330*u,1080+math.sin(a)*330*u,50*(1-u),'#ffffff',6 if u<.95 else 0,a=1-u)
    with P(c,730,430,pop(p/.1),.03): 
        rrect(c,-250,-100,500,200,20,'#f2b632',10); text(c,'GOOD RULER',0,4,92,RD); [ (poly(c,[((26 if j%2==0 else 11)*math.sin(j*.628)+i*78,(26 if j%2==0 else 11)*-math.cos(j*.628)+54) for j in range(10)],CR,5) if p>.1+i*.05+.1 else None) for i in(-2,-1,0,1,2)]
def s_ship(c,t,d,p):
    if p<.42:
        sky(c,'#58b8c8','#fff0c8',1000); circ(c,200,420,80,'#fff9d8'); cloudlet(c,820-t*30,360,1.1); sea(c,1090,t*1.4,'#1f6f8f','#5fb0c4')
        junk(c,540+t*30,1190,1.02,t,rider=lambda c: giraffe(c,-10,-5,.86,0,0,1,face='shock',t=t*2))
        for i in range(-1,7): arcline(c,i*200+60*math.sin(t*2),1240,70,3.5,5.9,'#cfeaf0',13)
        sign(c,'1414',250,350,360,170,CR,RD,pop(p/.05))
    else:
        q=(p-.42)/.58; c.set_source_rgba(*rgb('#7fc0c4')); c.paint()
        for i in range(26): arcline(c,(i*211)%1080+8*math.sin(t*2+i),300+(i*137)%1180,24,3.6,5.8,'#5fa3aa',7)
        L='#f0d9a0'
        blob(c,[(-80,330),(60,440),(170,560),(280,640),(330,700),(400,730),(330,860),(240,1000),(230,1130),(180,1300),(60,1420),(-80,1420)],L,11)   # East Africa
        blob(c,[(250,300),(330,470),(420,590),(500,560),(480,480),(560,520),(600,690),(650,800),(700,690),(740,600),(800,560),(830,620),(860,760),(900,870),(915,780),(900,690),(960,640),(1010,560),(1160,500),(1160,150),(250,150)],L,11)  # Asia
        for x,y,s,cc in((150,1010,'AFRICA','#a8582f'),(970,370,'CHINA','#a8302b')): text(c,s,x,y,76 if s=='CHINA' else 74,cc)
        text(c,'BENGAL',700,520,58,JD)
        Q=[(245,1040),(420,960),(560,900),(660,900),(735,820),(765,640),(790,800),(860,960),(960,960),(1000,800),(1000,610)]
        def at(u): u=clamp(u)*(len(Q)-1); i=min(len(Q)-2,int(u)); return lerp(Q[i][0],Q[i+1][0],u-i),lerp(Q[i][1],Q[i+1][1],u-i)
        u=ease(q*1.12)
        for j in range(int(u*46)): X,Y=at(j/46); circ(c,X,Y,9,RD)
        for X,Y in((245,1040),(765,630),(1000,600)): circ(c,X,Y,20,RD,7)
        X,Y=at(u); giraffe(c,X-20,Y+30,.36,t*12,.8,face='smile',t=t)
def s_paint(c,t,d,p):
    c.set_source_rgba(*rgb('#2f6f6a')); c.paint(); rays(c,540,600,t,'#3f8a82',.5)
    ground(c,1200,0,'#b98a5a','#8a6038')
    giraffe(c,215,1345,1.02,0,0,1,face='proud',t=t,hx=150,hy=-820)
    rrect(c,585,350,380,840,8,'#f3e6c4',10); rrect(c,560,325,430,44,16,'#8a4a24',8); rrect(c,560,1175,430,44,16,'#8a4a24',8)
    c.save(); c.rectangle(592,372,366,lerp(60,800,ease(p*1.35))); c.clip(); giraffe(c,765,1130,.74,0,0,1,face='proud',t=0,hx=70,hy=-800); c.restore()
    for i in range(4): rrect(c,612,400+i*48,34,34,4,RD if i==3 else '#3a2a22',0)
    yy=clamp(372+lerp(60,800,ease(p*1.35)),430,1050); A=(1.9,2.3+.25*math.sin(t*14)) if yy<900 else (1.5,1.7+.25*math.sin(t*14))
    ming(c,470,1350,1.25,flip=1,face='smile',robe='#3f5fa8',arms=((.2,.6),A)); hx,hy=hand_at(A,1.25,470,1350)
    stroke(c,[(hx-26,hy+30),(hx+58,hy-52)],INK,20); stroke(c,[(hx-26,hy+30),(hx+58,hy-52)],'#d9a25e',10); circ(c,hx+62,hy-56,14,'#3a2a22',4)
def s_second(c,t,d,p):
    off=t*110; sky(c,'#f2784a','#ffe08a'); circ(c,760,640,190,'#fff3b8'); hills(c,1040,50,off*.3,'#c98a4a',900)
    for i in range(3): acacia(c,(i*520-off*.7)%1560-250,1130,1.0)
    ground(c,1130,off,'#d9a24a','#a8702f')
    giraffe(c,540,1345,1.1,t*7,1,face='smile',t=t,leaf=1); dust(c,470,1345,t,5,'#ffe9b0')
    sign(c,'GIRAFFE NO. 2',400,340,640,120,CR,NV,pop(p/.1)); 
    if p>.5: sign(c,'KENYA',230,560,330,120,JD,CR,pop((p-.5)/.08),.04)
def s_congrats(c,t,d,p):
    c.set_source_rgba(*rgb('#8f2430')); c.paint(); rays(c,850,700,t,'#c4372f',.4); ground(c,1190,0,'#c98d55','#96643a')
    throne(c,850,1240,1.0); ming(c,850,1075,1.2,'emperor',lap=True,flip=-1,face='ok',arms=((.4,1.1),(.5,1.3)))
    for i,(x,r) in enumerate(((120,'#2f6fa8'),(330,'#3f8f5a'),(540,'#7a3f8f'))):
        b=.32*max(0,math.sin(t*5+i*.7)); A=(1.25,1.9); ming(c,x,1345+(i%2)*20,1.2,face='smile',robe=r,bend=b,arms=((1.1,1.8),A))
    for i in range(20):
        q=(t*.55+(i*.37)%1)%1; x=(i*157)%1080+20*math.sin(t*3+i); 
        with P(c,x,250+q*950,1,t*3+i): rrect(c,-14,-9,28,18,3,['#ffd45a',CR,'#3fa58f'][i%3],3)
    sign(c,'CONGRATULATIONS!',440,400,780,104,'#ffd45a',RD,pop(p/.12)*(1+.02*math.sin(t*9)))
def s_what(c,t,d,p):
    c.set_source_rgba(*rgb('#28304f')); c.paint(); rays(c,330,800,t,'#3f4a75',.5); rrect(c,-20,1230,1120,700,4,'#8f2430',10)
    big=2.0; A=(1.5+.08*math.sin(t*6),1.8+.12*math.sin(t*6)) if p>.12 else (.4,1.2)
    ming(c,300,1720,big,'emperor',face='ok',arms=((.2,.5),A))
    s=ease(p*3); giraffe(c,lerp(1500,1085,s),1960,1.35,0,0,-1,face='ok',t=t,chew=1,hx=260,hy=-840,tilt=.08*math.sin(t*3),leaf=1)
    bubble(c,390,430,620,250,-40,250,pop((p-.1)/.1)) if p>.1 else None
    if p>.1: text(c,'WHAT IS IT',390,420,104,NV); text(c,'GOOD FOR?',390,530,104,RD)
def s_shelf(c,t,d,p):
    court(c,t,0); q=ease((p-.1)/.45)
    ming(c,lerp(620,800,q)+40*0,1340,1.5,'emperor',ph=t*7,pose='walk' if p<.6 else 'stand',flip=1,face='ok',arms=((.2,.4),(.4,1.0)))
    for i,(x,r) in enumerate(((120,'#2f6fa8'),(330,'#7a3f8f'))): ming(c,x,1345,1.2,face='shock',robe=r,arms=((.5,1.0),(1.1,1.9)))
    with P(c,430,960,1,lerp(0,-.5,q)):  rrect(c,-10,-60,110,90,8,CR,7)
    with P(c,540,460,pop(p/.1),-.1+.02*math.sin(t*8)): rrect(c,-330,-95,660,190,16,'#00000000'[:7],0,a=0); rrect(c,-330,-95,660,190,16,CR,14); rrect(c,-306,-71,612,142,10,RD,0); text(c,'CASE CLOSED',0,46,124,CR)
def s_end(c,t,d,p):
    c.set_source_rgba(*rgb('#f7c84a')); c.paint(); rays(c,540,850,t,'#ffe08a',.6); ground(c,1230,0,'#3fa07a','#2a7a5a')
    giraffe(c,230,1345,1.0,0,0,1,face='smile',t=t,hx=190,hy=-760,chew=1); qilin(c,850,1345,.97,0,0,-1,t=t)
    n=p>.42
    with P(c,595,370,pop(p/.1) if not n else pop((p-.42)/.08)):
        rrect(c,-60 if 0 else -250,-120,680,230,20,CR,10); text(c,'JAPANESE' if not n else 'KOREAN',90,-44,64,'#8a5a30'); text(c,'KIRIN' if not n else 'GIRIN',90,84,130,RD)
    for x,tx in((480,300),(880,820)): pass
SCENES=[
("This giraffe arrived in China, and people called it a unicorn.",s_hook),
("Just look at it. Body of a deer. Tail of an ox. Horns? It even had two.",s_list),
("That matched the qilin, a magical beast too gentle to trample grass.",s_qilin),
("And in the legends, it only showed up for a truly good ruler.",s_ruler),
("The year was 1414. The giraffe had come from Africa, by way of Bengal.",s_ship),
("The emperor had its portrait painted.",s_paint),
("A year later, another one came, from what is now Kenya.",s_second),
("His ministers wanted to congratulate him.",s_congrats),
("The emperor asked, what good or harm can a giraffe do?",s_what),
("And he dropped the subject.",s_shelf),
("But in Japanese and Korean today, giraffe and qilin are the same word.",s_end)]
SAY['qilin']='chee-lin'
SFX=[(0,0,'whoosh',.4),(0,.55,'thud',.8),(1,.3,'pop',.6),(1,.54,'pop',.6),(1,.74,'pop',.7),(2,.16,'pop',.5),(3,.3,'whoosh',.7),(4,.02,'thud',.6),(4,.42,'whoosh',.5),(5,.05,'pop',.4),(6,.02,'pop',.6),(6,.5,'pop',.6),(7,.05,'cheer',.5),(8,.1,'pop',.7),(9,.02,'thud',1),(10,.02,'pop',.6),(10,.42,'pop',.6)]
