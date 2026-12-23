"""Speech-to-text check: python3 kit/listen.py FILE... (needs ~/.mimi/asr, see README)"""
import sys,os,subprocess,sherpa_onnx as s,soundfile as sf
d=os.path.expanduser('~/.mimi/asr/base.en-');R=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt')
for f in sys.argv[1:]:
    print(f,flush=True)
    for st in (0,14,28):
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(st),'-i',f,'-t','18','-ac','1','-ar','16000','/tmp/l.wav']);a,r=sf.read('/tmp/l.wav',dtype='float32')
        if len(a)<r:break
        q=R.create_stream();q.accept_waveform(r,a);R.decode_stream(q);print(f'  from {st}s:',q.result.text,flush=True)
