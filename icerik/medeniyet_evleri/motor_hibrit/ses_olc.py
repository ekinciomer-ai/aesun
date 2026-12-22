import parselmouth,numpy as np,sys
for p in sys.argv[1:]:
    s=parselmouth.Sound(p);s=s.convert_to_mono() if s.n_channels>1 else s
    f=s.to_pitch_ac(time_step=.01,pitch_floor=60,pitch_ceiling=320);t=f.xs();v=f.selected_array['frequency']
    I=s.to_intensity(time_step=.01);O=[];C=[]
    for a in np.arange(0,s.duration-2,5):
        q=v[(t>=a)&(t<a+5)];q=q[q>0];O.append(round(float(np.median(q))));y=s.values[0][int(a*s.sampling_frequency):int((a+5)*s.sampling_frequency)];F=np.abs(np.fft.rfft(y))**2;fr=np.fft.rfftfreq(len(y),1/s.sampling_frequency);m=(fr>100)&(fr<8000);C.append(round(float((F[m]*fr[m]).sum()/F[m].sum())))
    q=v[v>0];print(p,round(s.duration,1),'F0',O,'std',round(np.std(O),1),'merkez',C,'oran',round(np.std(np.log2(np.array(O))),3))
