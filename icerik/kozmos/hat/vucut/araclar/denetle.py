import sys,subprocess,numpy as np,soundfile as sf,sherpa_onnx
A='/home/user/v/asr/sherpa-onnx-whisper-small/small-'
for l in('TR','EN'):
    rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',tokens=A+'tokens.txt',language=l.lower(),num_threads=4)
    subprocess.run(f'ffmpeg -v error -y -i onizleme_{sys.argv[1]}_{l}.mp4 -ac 1 -ar 16000 /tmp/d.wav',shell=True);a,sr=sf.read('/tmp/d.wav',dtype='float32')
    for i in range(0,len(a),16000*18):
        s=rec.create_stream();s.accept_waveform(16000,a[i:i+16000*18]);rec.decode_stream(s);print(l,i//16000,s.result.text)
