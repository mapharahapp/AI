"""Ganti baris 5 rekaman 06 ("Tapi satu angkanya bolong ... padahal karangan!") dengan rekaman ulang p06.wav
supaya "AI" terdengar ei-ai. Potong di tengah jeda, pudar 6 ms, samakan level. Keluaran: vo06s.wav, vo06s.asr.json"""
import json, wave
import numpy as np
SR=48000
def baca(f):
    w=wave.open(f); assert w.getframerate()==SR and w.getnchannels()==1
    return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)
def aktif(x):
    n=SR//100; fr=x[:len(x)//n*n].reshape(-1,n); r=np.sqrt((fr**2).mean(1)); return np.sqrt((fr[r>0.1*r.max()]**2).mean())
def pudar(seg,ms=6):
    f=int(ms/1000*SR); seg=seg.copy(); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f); return seg
def tepi(x,thr=60):
    n=SR//200; r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); k=np.where(r>thr)[0]
    return k[0]*n/SR,(k[-1]+1)*n/SR
base=baca('vo06.wav'); A=json.load(open('vo06.medium.json'))
i0=next(i for i,a in enumerate(A) if a[2].startswith('Tapi')); i1=next(i for i,a in enumerate(A) if a[2].startswith('karangan'))
a0,a1=A[i0][0],A[i1][1]; prev_e=A[i0-1][1]; next_s=A[i1+1][0]
# batas suara sebenarnya di rekaman asli
def tepi_di(x,t0,t1):
    a=int(max(0,t0-.15)*SR); b=int((t1+.3)*SR); s,e=tepi(x[a:b]); return a/SR+s,a/SR+e
print('asli baris 5: %.2f-%.2f, sebelum %.2f, sesudah %.2f'%(a0,a1,prev_e,next_s))
cutA,cutB=(prev_e+a0)/2,(a1+next_s)/2
p=baca('p06.wav'); s0,s1=tepi(p)
PW="Tapi .069 .40|satu .48 .72|angkanya .80 1.20|bolong. 1.36 2.12|Nah, 2.40 2.84|di 2.96 3.04|sini 3.20 3.52|bahayanya. 3.60 4.40|Kalau 4.64 4.80|nggak 4.84 4.96|dilarang, 5.00 5.64|AI 5.76 6.06|bisa 6.133 6.24|nebak. 6.32 6.96|Angkanya 7.12 7.52|rapi, 7.56 8.16|padahal 8.32 8.80|karangan! 8.92 9.66"
pw=[(a.split()[0],float(a.split()[1]),float(a.split()[2])) for a in PW.split('|')]
pre,post=a0-cutA,cutB-a1
seg=p[int(s0*SR):int(s1*SR)]
gain=aktif(base[int(a0*SR):int(a1*SR)])/aktif(seg); print('potongan %.2f-%.2f gain %.2f dB'%(s0,s1,20*np.log10(gain)))
gain=min(max(gain,10**(-4/20)),10**(4/20))
sil=lambda d: np.zeros(int(d*SR))
out=[pudar(base[:int(cutA*SR)]),sil(pre),pudar(seg*gain),sil(post),pudar(base[int(cutB*SR):])]
x=np.concatenate(out)
t_patch=cutA+pre   # waktu mulai potongan di keluaran
shift=(cutA+pre+len(seg)/SR+post)-cutB
asr=[a for a in A[:i0]]+[[round(s-s0+t_patch,3),round(e-s0+t_patch,3),w] for w,s,e in pw]+[[round(a[0]+shift,3),round(a[1]+shift,3),a[2]] for a in A[i1+1:]]
w=wave.open('vo06s.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.clip(x,-32768,32767).astype(np.int16).tobytes()); w.close()
json.dump(asr,open('vo06s.asr.json','w'),ensure_ascii=False)
print('durasi %.2f (asli %.2f), geser %.2f, kata %d'%(len(x)/SR,len(base)/SR,shift,len(asr)))
