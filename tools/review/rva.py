# 録画の動きを機械で点検：python3 rva.py 名前
import json,os,sys,tempfile,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
OUT=os.environ.get('OUT') or os.path.join(tempfile.gettempdir(),'jq-rec')
n=sys.argv[1];J=json.load(open(OUT+f'/{n}/m.json'));F=J['F'];L=[x for x in J['L']];M=J['M']
at=lambda t:([x[1] for x in L if x[0]<=t+30] or ['-'])[-1][:40].replace('\n',' ')
I=list(P(4).map(lambda i:cv2.resize(cv2.imread(OUT+f'/{n}/{i:05d}.jpg'),(98,211),interpolation=cv2.INTER_AREA).astype(np.int16),range(len(F))))
df=lambda a,b,s=slice(None):float(np.abs(I[a][s]-I[b][s]).mean())
print('== 一瞬だけ違うコマ（前後は同じ絵。長さ150ミリ秒まで）')
i=1
while i<len(F)-1:
    hit=0
    if df(i-1,i)>5:
        for j in range(i+1,min(len(F),i+10)):
            if F[j]-F[i]>150:break
            if df(i-1,j)<df(i-1,i)*.3 and df(j,j-1)>5:print(f'{F[i]/1000:.2f}秒 #{i} {F[j]-F[i]:.0f}ms 差{df(i-1,i):.1f}',at(F[i]));hit=j;break
    i=hit or i+1
print('== 画面の処理が止まった所（120ミリ秒以上）')
for a,b in zip(M,M[1:]):
    if b[0]-a[0]>120:print(f'{a[0]/1000:.2f}秒 {b[0]-a[0]:.0f}ms',a[2]+'→'+b[2],at(b[0]))
print('== 同じ動きの出し直し（1.5秒以内に、同じ種類の動きが別々に2回以上）')
A={}
for t,nm,c in J.get('A',[]):
    A.setdefault((nm,c),[]).append(t)
for (nm,c),T in A.items():
    g=[T[0]]
    for t in T[1:]:
        if t-g[-1]>60:g.append(t)
    r=[t for a,t in zip(g,g[1:]) if t-a<1500]
    if r:print(nm,c[:30],len(r),'回',[round(t/1000,1) for t in r[:6]])
print('== 人の瞬間移動（場面の切り替えでない時）');k=0
def pp(x):return {a.split(':')[0]:tuple(map(float,a.split(':')[1].split(','))) for a in x.split()}
for a,b in zip(M,M[1:]):
    if a[10:12]!=b[10:12] or a[1]!=b[1] or a[3]!=b[3] or a[13] is not None or b[13] is not None or b[0]-a[0]>120:continue
    p,q=pp(a[14]),pp(b[14])
    for w in p:
        if w in q and abs(p[w][0]-q[w][0])+abs(p[w][1]-q[w][1])>.9:
            print(f'{b[0]/1000:.2f}秒 {w} {p[w]}→{q[w]}',b[2],b[10],at(b[0]));k+=1
print('== 場面が同じままのカメラの飛び')
for a,b in zip(M,M[1:]):
    if a[10:12]==b[10:12] and a[1]==b[1] and a[3]==b[3] and a[13] is None and b[13] is None and b[0]-a[0]<60 and a[2]==b[2]:
        d=max(abs(a[4]-b[4]),abs(a[5]-b[5]))
        if d>12:print(f'{b[0]/1000:.2f}秒 カメラ{d:.0f}ドット',b[2],b[10],'拡大',a[6],b[6],at(b[0]))
print('== 切り替わりの瞬間（大きい差 上位）');X=sorted(((df(i-1,i),i) for i in range(1,len(F))),reverse=True)[:25]
for d,i in sorted(X,key=lambda x:x[1]):print(f'{F[i]/1000:.2f}秒 #{i} 差{d:.0f}',at(F[i]))
