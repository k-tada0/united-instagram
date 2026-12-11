import numpy as np, wave, sys
sr=44100; bpm=72; beat=60/bpm; bars=8; dur=bars*4*beat
t_total=int(sr*(dur+3)); L=np.zeros(t_total); R=np.zeros(t_total)
def note_f(m): return 440*2**((m-69)/12)
def add(buf,start,sig):
    s=int(start*sr); e=min(len(buf),s+len(sig)); buf[s:e]+=sig[:e-s]
def bell(f,length=2.5,amp=0.18):
    t=np.arange(int(sr*length))/sr
    env=np.exp(-t*2.2)*(1-np.exp(-t*200))
    s=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*3)+0.12*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*5)
    return amp*env*s
def pad(freqs,length,amp=0.05):
    t=np.arange(int(sr*length))/sr
    env=np.minimum(1,t/1.2)*np.minimum(1,(length-t)/1.2)
    s=sum(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*f*1.003*t) for f in freqs)
    return amp*env*s/len(freqs)
# C - G/B - Am - F  x2   (MIDI)
prog=[[48,55,64,67],[47,55,62,67],[45,52,60,64],[41,53,57,60]]*2
arp_pat=[0,1,2,3,2,1,2,3]
for b,ch in enumerate(prog):
    t0=b*4*beat
    p=pad([note_f(m) for m in ch],4*beat+1.0); add(L,t0,p); add(R,t0,p)
    add(L,t0,bell(note_f(ch[0]-12),3.5,0.12)); add(R,t0,bell(note_f(ch[0]-12),3.5,0.12))
    for i,k in enumerate(arp_pat):
        m=ch[k]+12; pan=0.3+0.4*(i%2)
        s=bell(note_f(m),2.0,0.10); add(L,t0+i*beat/2,s*(1-pan)); add(R,t0+i*beat/2,s*pan)
    mel={0:[76,74],1:[74,72],2:[72,71],3:[69,72]}[b%4]
    if b>=4:
        for j,m in enumerate(mel):
            s=bell(note_f(m),2.5,0.13); add(L,t0+j*2*beat,s); add(R,t0+j*2*beat,s)
x=np.stack([L,R],1); x/=np.max(np.abs(x))*1.12
fade=int(sr*2.5); x[-fade:]*=np.linspace(1,0,fade)[:,None]; x[:int(sr*0.3)]*=np.linspace(0,1,int(sr*0.3))[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
