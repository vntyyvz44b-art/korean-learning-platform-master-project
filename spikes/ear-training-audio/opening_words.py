"""Do sentence openings in FLEURS Korean suit ear training on plain/tense/aspirated sounds?

Usage: opening_words.py <data dir> <part> <parts> <models dir>
Data dir: f_train.tsv, f_dev.tsv, f_test.tsv (FLEURS ko_kr) and the unpacked archive in fl/.
Writes cut_<part>.json: opening word, recogniser result, pitch at voice onset, delay before voicing.
"""
import csv,collections,glob,os,sys,json,re,numpy as np,soundfile as sf
k,n=int(sys.argv[2]),int(sys.argv[3])
os.chdir(sys.argv[1])
M=sys.argv[4]
L='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
ini=lambda w:L[(ord(w[0])-0xAC00)//588] if '가'<=w[0]<='힣' else None
rows=[]
for s in('train','dev','test'):
    for l in open(f'f_{s}.tsv',encoding='utf-8'):
        c=l.rstrip('\n').split('\t'); rows.append((s,c[1],c[3],c[6]))
w0=[(s,f,t.split()[0],g) for s,f,t,g in rows if ini(t)]
C=collections.Counter(ini(w) for *_,w,g in [(s,f,w,g) for s,f,w,g in w0])
D=collections.defaultdict(set); [D[ini(w)].add(w) for _,_,w,_ in w0]
print('recordings',len(rows),'starting with Hangul',len(w0))
for grp in('ㄱㅋㄲ','ㄷㅌㄸ','ㅂㅍㅃ','ㅈㅊㅉ','ㅅㅆ'): print({k:(C[k],len(D[k])) for k in grp})
import sherpa_onnx as so
z=lambda n: glob.glob(f'{M}/m_zk/*/{n}-epoch-99-avg-1.int8.onnx')[0]
R=so.OfflineRecognizer.from_transducer(encoder=z('encoder'),decoder=z('decoder'),joiner=z('joiner'),tokens=glob.glob(f'{M}/m_zk/*/tokens.txt')[0],num_threads=1)
out=[]
T=[x for x in w0 if ini(x[2]) in 'ㄱㅋㄲㄷㅌㄸㅂㅍㅃㅈㅊㅉ' and os.path.exists(f'fl/ko_kr/audio/{x[0]}/{x[1]}')][k::n]
def f0(x,r):
    m=int(.04*r); w=x[:m]*np.hanning(m); a=np.fft.irfft(abs(np.fft.rfft(w,4*m))**2)[:m]; lo,hi=int(r/400),int(r/75); j=lo+a[lo:hi].argmax(); return r/j if a[j]>.45*a[0] else None
for s,f,w,g in T:
    x,r=sf.read(f'fl/ko_kr/audio/{s}/{f}',dtype='float32'); x=x if x.ndim==1 else x[:,0]
    st=R.create_stream(); st.accept_waveform(r,np.concatenate([x[:6*r],np.zeros(r//2,'float32')])); R.decode_stream(st)
    tok,ts=st.result.tokens,st.result.timestamps; txt=''.join(tok).replace('▁',' ').split(); ok=bool(txt) and txt[0]==w
    e=np.array([np.sqrt((x[i:i+r//200]**2).mean()) for i in range(0,min(len(x),4*r)-r//200,r//200)]); nz=np.percentile(e,10); thr=nz+.08*(np.percentile(e,97)-nz)
    on=next((i for i in range(len(e)-4) if (e[i:i+4]>thr).all()),0)*(r//200)
    v=next((i for i in range(on,min(on+int(.35*r),len(x)-int(.05*r)),r//200) if f0(x[i:],r)),None)
    pit=[p for i in range(v,v+int(.06*r),r//100) if (p:=f0(x[i:],r))] if v is not None else []
    out.append(dict(c=ini(w),word=w,g=g,ok=ok,heard=txt[:1],lag=(v-on)/r*1000 if v is not None else None,f0=float(np.median(pit)) if pit else None,snr=float(20*np.log10(np.percentile(e,95)/max(nz,1e-6))),file=f'{s}/{f}'))
json.dump(out,open(f'cut_{k}.json','w'),ensure_ascii=False)
