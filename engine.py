"""Turns an episode file into a finished 1080x1920 Short.  usage: python3 engine.py episodes/NAME.py [--stills]"""
import sys,os,importlib.util,subprocess,re,json,random
from multiprocessing import Pool
import numpy as np, soundfile as sf, cairocffi as cairo
import art; from art import *
ROOT=os.path.dirname(os.path.abspath(__file__)); FPS=30; SR=24000
def load(p):
    s=importlib.util.spec_from_file_location('ep',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def voice(ep,wd):
    """Returns per-scene [(start,end,text)...] and durations; writes voice.wav"""
    from kokoro_onnx import Kokoro
    k=None; out=[]; meta=[]
    for i,(txt,_) in enumerate(ep.SCENES):
        t=0; lines=[]; buf=[]
        for s in re.split(r'(?<=[.?!])\s+',txt.strip()):
            say=s
            for a,b in getattr(ep,'SAY',{}).items(): say=say.replace(a,b)
            f=f'{wd}/v_{abs(int.from_bytes(__import__("hashlib").md5((say+ep.VOICE+str(ep.SPEED)).encode()).digest()[:6],"big"))}.wav'
            if not os.path.exists(f):
                k=k or Kokoro(ROOT+'/models/kokoro-v1.0.int8.onnx',ROOT+'/models/voices-v1.0.bin')
                a,_sr=k.create(say,voice=ep.VOICE,speed=ep.SPEED,lang='en-gb' if ep.VOICE[0]=='b' else 'en-us'); sf.write(f,a,SR)
            a,_=sf.read(f); idx=np.where(abs(a)>.01)[0]; a=a[max(0,idx[0]-600):idx[-1]+1500]
            lines.append((t,t+len(a)/SR,s)); gap=.14; buf+=[a,np.zeros(int(gap*SR))]; t+=len(a)/SR+gap
        last=i==len(ep.SCENES)-1; pad=1.0 if last else .1; n=round((t+pad)*FPS); a=np.concatenate(buf); a=np.pad(a,(0,max(0,n*SR//FPS-len(a))))[:n*SR//FPS]
        out.append(a); meta.append((n,lines))
    return meta,np.concatenate(out)
def groups(lines):
    g=[]
    for a,b,s in lines:
        ws=s.split(); wt=[len(w)+2+(4 if w[-1] in ',.?!' else 0) for w in ws]; tot=sum(wt); t=a; cur=[]
        for w,q in zip(ws,wt):
            d=(b-a)*q/tot; cur.append((t,t+d,w)); t+=d
            if len(cur)>=3 or sum(len(x[2]) for x in cur)>13 or w[-1] in ',.?!': g.append(cur); cur=[]
        if cur: g.append(cur)
    return g
def captions(c,g,t,hi):
    for i,ws in enumerate(g):
        end=g[i+1][0][0] if i+1<len(g) else ws[-1][1]+.3
        if ws[0][0]<=t<end:
            clean=[w[2].strip('.,').upper() for w in ws]; size=112; c.select_font_face('Anton')
            while True:
                c.set_font_size(size); wd=[c.text_extents(w)[4] for w in clean]; tot=sum(wd)+24*(len(ws)-1)
                if tot<=860 or size<50: break
                size-=4
            k=pop((t-ws[0][0])/.13+.35)
            with P(c,W/2,1390,k):
                x=-tot/2
                for w,q,o in zip(clean,wd,ws): text(c,w,x,0,size,hi if o[0]<=t else '#ffffff',outline=11,oc='#1c120d',align='l'); x+=q+24
            return
def music(n,mood,seed):
    """Original plucked backing track, generated from chords."""
    r=np.random.RandomState(seed); sr=SR; bpm,prog={'playful':(132,[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]),'tense':(92,[(0,3,7),(8,12,15),(5,8,12),(7,11,14)]),'wonder':(84,[(0,4,7),(4,7,11),(5,9,12),(5,8,12)])}[mood]
    root=int(r.choice([45,47,48,50])); out=np.zeros(n+sr*3); b=60/bpm
    def pluck(f,t0,v,dec):
        i=int(t0*sr); m=int(dec*3*sr); 
        if i>=n: return
        t=np.arange(m)/sr; w=sum(np.sin(6.2832*f*h*t)*np.exp(-t*(1+h*.6)/dec)/h**1.6 for h in range(1,6)); w[:60]*=np.linspace(0,1,60); e=min(len(out),i+m); out[i:e]+=v*w[:e-i]
    hz=lambda m:440*2**((m-69)/12); beat=0
    while beat*b<n/sr:
        ch=prog[int(beat//4)%4]; pluck(hz(root-12+ch[0] if int(beat)%2==0 else root-12+ch[2]-12*(ch[2]>7)),beat*b,.5,.35)
        if mood=='playful':
            for q in ch: pluck(hz(root+12+q),(beat+.5)*b,.13,.12)
            if r.rand()<.6: pluck(hz(root+24+ch[r.randint(3)]),(beat+r.choice([0,.5]))*b,.16,.25)
        else:
            for j in range(2): pluck(hz(root+12+ch[(int(beat)*2+j)%3]),(beat+j/2)*b,.2,.6)
        beat+=1
    out=out[:n]; return out/abs(out).max()
def sfx(kind,sr=SR):
    t=np.arange(int(.5*sr))/sr
    if kind=='honk': return sum(np.sign(np.sin(6.2832*f*t))*.2 for f in(311,392))*((t<.16)|((t>.23)&(t<.45)))*.5
    if kind=='bark':
        o=np.zeros_like(t)
        for s in(0,.22): q=t-s; m=(q>0)&(q<.14); o+=m*np.sin(6.2832*(520*np.exp(-np.clip(q,0,1)*9))*q)*np.exp(-np.clip(q,0,1)*16)+m*np.random.RandomState(1).randn(len(t))*.12*np.exp(-np.clip(q,0,1)*20)
        return o*.7
    if kind=='pop': return np.sin(6.2832*(300+1500*t)*t)*np.exp(-t*38)*.6
    if kind=='whoosh': 
        w=np.random.RandomState(2).randn(len(t)); w=np.convolve(w,np.ones(14)/14,'same'); return w*np.sin(np.pi*np.clip(t/.34,0,1))**2*.8
    if kind=='thud': return np.sin(6.2832*70*np.exp(-t*4)*t)*np.exp(-t*11)
    if kind=='cheer':
        t=np.arange(int(1.8*sr))/sr; w=np.random.RandomState(4).randn(len(t)); w=np.convolve(w,np.ones(9)/9,'same')-np.convolve(w,np.ones(40)/40,'same'); return w*np.sin(np.pi*t/1.8)*(.8+.2*np.sin(t*50))*.6
def frame(c,ep,i,f,meta):
    n,lines=meta[i]; t=f/FPS; d=n/FPS
    c.save(); c.set_operator(cairo.OPERATOR_OVER); ep.SCENES[i][1](c,t,d,t/d); c.restore()
    captions(c,groups(lines),t,getattr(ep,'HI','#ffd23f'))
    if i and f<5: c.set_source_rgba(*rgb('#fff3d6',.55*(1-f/5))); c.paint()
def job(a):
    p,i,meta,wd=a; ep=load(p); s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); tmp=f'{wd}/s{i}.tmp.mp4'
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1',tmp],stdin=subprocess.PIPE)
    for f in range(meta[i][0]): frame(c,ep,i,f,meta); s.flush(); pr.stdin.write(bytes(s.get_data()))
    pr.stdin.close(); assert pr.wait()==0; os.replace(tmp,f'{wd}/s{i}.mp4')
def main():
    p=sys.argv[1]; ep=load(p); name=os.path.splitext(os.path.basename(p))[0]; wd=f'{ROOT}/out/{name}'; os.makedirs(wd,exist_ok=True)
    meta,v=voice(ep,wd); tot=sum(m[0] for m in meta)/FPS; print('length %.1fs'%tot,[round(m[0]/FPS,1) for m in meta])
    if tot>=59: sys.exit('Too long for the 60 second limit: shorten the script')
    if '--stills' in sys.argv:
        S=[]
        for i,(n,_) in enumerate(meta):
            for q in(.3,.8):
                s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); frame(cairo.Context(s),ep,i,int(n*q),meta); S.append(s)
        k=.36; cols=6; rows=-(-len(S)//cols); sh=cairo.ImageSurface(cairo.FORMAT_RGB24,int(W*k*cols),int(H*k*rows)); c=cairo.Context(sh)
        for j,s in enumerate(S): c.save(); c.scale(k,k); c.translate(j%cols*W,j//cols*H); c.set_source_surface(s); c.paint(); c.restore()
        sh.write_to_png(f'{wd}/stills.png'); print(f'{wd}/stills.png'); return
    m=music(len(v),ep.MOOD,getattr(ep,'SEED',1)); mix=v/abs(v).max()*.86+m*.085; off=0
    for i,(n,_) in enumerate(meta):
        for (si,at,kind,vol) in getattr(ep,'SFX',[]):
            if si==i: a=sfx(kind)*vol; q=off+int(at*n/FPS*SR); e=min(len(mix),q+len(a)); mix[q:e]+=a[:e-q]
        off+=n*SR//FPS
    fade=int(.6*SR); mix[-fade:]*=np.linspace(1,0,fade); sf.write(f'{wd}/mix.wav',np.clip(mix,-1,1),SR)
    with Pool(min(4,os.cpu_count() or 2)) as P_: P_.map(job,[(p,i,meta,wd) for i in range(len(meta))],chunksize=1)
    open(f'{wd}/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(meta))))
    o=f'{ROOT}/out/{name}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{wd}/l.txt','-i',f'{wd}/mix.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',o],check=True)
    json.dump({'title':ep.TITLE,'description':ep.DESCRIPTION,'tags':ep.TAGS,'sources':ep.SOURCES,'file':o,'seconds':tot},open(f'{ROOT}/out/{name}.json','w'),indent=1,ensure_ascii=False); print(o)
if __name__=='__main__': main()
