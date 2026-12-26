import sys,glob,subprocess,numpy as np,sherpa_onnx,os
d=glob.glob('sherpa*')[0]
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/small-encoder.int8.onnx',decoder=d+'/small-decoder.int8.onnx',tokens=d+'/small-tokens.txt',language='tr',task='transcribe',num_threads=4)
for a in sys.argv[1:]:
    f,_,c=a.partition('@'); x=[]
    if c: s,e=c.split('-'); x=['-ss',s,'-to',e]
    p=subprocess.run(['ffmpeg','-v','error',*x,'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    st=r.create_stream(); st.accept_waveform(16000,np.frombuffer(p,np.float32)); r.decode_stream(st)
    print(os.path.basename(f),c,round(len(p)/64000,2),'|',st.result.text,flush=True)
