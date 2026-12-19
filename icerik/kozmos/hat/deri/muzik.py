"""Yumuşak ambient fon (numpy): python3 muzik.py <sure_sn> <cikti.wav>"""
import sys, numpy as np, wave
dur=float(sys.argv[1]); out=sys.argv[2]; sr=44100; n=int(dur*sr); t=np.arange(n)/sr
rng=np.random.default_rng(4)
def ton(f,amp): # yumuşak pad: birkaç detune sinüs + yavaş tremolo
    s=sum(np.sin(2*np.pi*f*(1+d)*t+rng.random()*6) for d in (-.003,0,.004))/3
    return amp*s*(0.75+0.25*np.sin(2*np.pi*0.07*t+rng.random()*6))
akor=[[110,164.8,220,277.2],[98,146.8,196,246.9],[87.3,130.8,174.6,220],[98,146.8,196,293.7]]  # A, G, F, G
L=8.0; sig=np.zeros(n)
for k in range(int(dur//L)+2):
    a=akor[k%4]; s0=int(k*L*sr); s1=min(n,int((k+1)*L*sr+2*sr))
    if s0>=n: break
    seg=t[s0:s1]-k*L; env=np.clip(seg/2.0,0,1)*np.clip((L+2-seg)/2.0,0,1)
    for f in a:
        sig[s0:s1]+=env*0.05*np.sin(2*np.pi*f*seg+rng.random()*6)*(0.8+0.2*np.sin(2*np.pi*.1*seg))
        sig[s0:s1]+=env*0.02*np.sin(2*np.pi*f*2.003*seg)
# pırıltı notaları
for k in range(int(dur/1.6)):
    s0=int((k*1.6+0.4)*sr); f=[440,523.3,659.3,587.3,493.9][k%5]; m=min(n-s0,int(2.5*sr))
    if m<=0: break
    tt=np.arange(m)/sr; sig[s0:s0+m]+=0.018*np.sin(2*np.pi*f*tt)*np.exp(-tt*1.8)
# yumuşatma (basit alçak geçiren)
from numpy.fft import rfft, irfft
F=rfft(sig); fr=np.fft.rfftfreq(n,1/sr); F*=1/(1+(fr/2500)**2); sig=irfft(F,n)
sig*=np.clip(t/2,0,1)*np.clip((dur-t)/3,0,1); sig/=np.abs(sig).max()+1e-9; sig*=0.5
st=np.stack([sig,np.roll(sig,int(.013*sr))],1)
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
