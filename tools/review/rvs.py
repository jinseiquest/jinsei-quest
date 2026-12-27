# コマを並べる：python3 rvs.py 名前 始め秒 終わり秒 枚数 列 [倍率] [x,y,w,h]
import json,os,sys,tempfile,cv2,numpy as np
OUT=os.environ.get('OUT') or os.path.join(tempfile.gettempdir(),'jq-rec')
n,a,b,k,c=sys.argv[1],float(sys.argv[2])*1000,float(sys.argv[3])*1000,int(sys.argv[4]),int(sys.argv[5]);z=float(sys.argv[6]) if len(sys.argv)>6 else .5
cr=[int(v) for v in sys.argv[7].split(',')] if len(sys.argv)>7 else None
F=np.array(json.load(open(OUT+f'/{n}/m.json'))['F']);T=np.linspace(a,b,k);o=[]
for t in T:
    i=max(0,np.searchsorted(F,t,'right')-1);m=cv2.imread(OUT+f'/{n}/{i:05d}.jpg')
    if cr:m=m[cr[1]:cr[1]+cr[3],cr[0]:cr[0]+cr[2]]
    m=cv2.resize(m,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_NEAREST);m=cv2.copyMakeBorder(m,16,0,0,4,cv2.BORDER_CONSTANT,value=(40,40,40));cv2.putText(m,f'{t/1000:.2f} #{i}',(2,12),0,.4,(255,255,255),1);o.append(m)
while len(o)%c:o.append(np.zeros_like(o[0]))
cv2.imwrite(OUT+f'/s_{n}.png' if len(sys.argv)<9 else sys.argv[8],np.vstack([np.hstack(o[i:i+c]) for i in range(0,len(o),c)]))
