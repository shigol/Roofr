import sys,os,re,json,time
from multiprocessing import Pool
import soundfile as sf
def speakable(t):
    t=re.sub(r'\bUS\b','U-S',t); t=re.sub(r'\bUK\b','U-K',t); t=t.replace('Measure+','Measure Plus').replace('ESX','E-S-X').replace('QuoteIQ','Quote I-Q')
    t=re.sub(r'\$(\d[\d,]*(?:\.\d+)?)(\s(?:thousand|million|billion|trillion))?',lambda m:m.group(1)+(m.group(2) or '')+' dollars',t)
    t=re.sub(r'\b20([2-3]\d)\b',lambda m:'twenty '+{'20':'twenty','21':'twenty-one','22':'twenty-two','23':'twenty-three','24':'twenty-four','25':'twenty-five','26':'twenty-six','27':'twenty-seven','28':'twenty-eight','29':'twenty-nine','30':'thirty'}.get(m.group(1),m.group(1)),t)
    return t

def init():
    global k
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    so=ort.SessionOptions(); so.intra_op_num_threads=1; so.inter_op_num_threads=1
    k=Kokoro.from_session(ort.InferenceSession('kokoro.onnx',so,providers=['CPUExecutionProvider']),'voices.bin')
def one(item):
    h,p=item
    s,sr=k.create(speakable(p),voice='af_heart',speed=1.0,lang='en-us')
    sf.write(f'out/{h}.wav',s,sr); return h
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2])
    items=sorted(json.load(open('tts/pending.json')).items())[i::n]
    os.makedirs('out',exist_ok=True)
    with Pool(os.cpu_count(),initializer=init) as pool:
        for h in pool.imap_unordered(one,items): print(h,flush=True)
