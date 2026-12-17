# 生まれと結果の相関を集計する（tools/sim_birth.js の出力を読む）
import json,sys,numpy as np
from scipy import stats
d=json.load(open(sys.argv[1]))
d=[x for x in d if x['O']['dead']]
FR={'poor':0,'normal':1,'rich':2,'elite':3}
B={'家庭の経済力(0-3)':[FR[x['B']['fam']] for x in d],'家庭の温かさ':[x['B']['warm'] for x in d],
   '才能の合計':[x['B']['talSum'] for x in d],'才能の最大値':[x['B']['talMax'] for x in d],'病弱':[x['B']['frail'] for x in d]}
O={'最高年収':[x['O']['maxInc'] for x in d],'生涯の平均年収(15歳〜)':[x['O']['avgInc'] for x in d],'最終資産':[x['O']['assets'] for x in d],
   'しあわせ合計':[x['O']['happy'] for x in d],'しあわせ/年':[x['O']['happyPerY'] for x in d],'寿命':[x['O']['age'] for x in d]}
print('N=',len(d))
print('\n## スピアマン順位相関 ρ（生まれ × 結果）')
print('|生まれ＼結果|'+'|'.join(O)+'|');print('|'+'---|'*(len(O)+1))
for bk,bv in B.items():
  print('|'+bk+'|'+'|'.join(f"{stats.spearmanr(bv,ov).statistic:+.2f}" for ov in O.values())+'|')
# R^2 of birth (all factors) -> outcome
X=np.column_stack([np.array(v,float) for v in B.values()]+[np.array([1 if x['B']['fam']==f else 0 for x in d],float) for f in ['normal','rich','elite']]+[np.ones(len(d))])
print('\n## 生まれ（家庭・温かさ・才能・病弱）で説明できる割合 R²')
for ok,ov in O.items():
  y=np.array(ov,float);beta,*_=np.linalg.lstsq(X,y,rcond=None);r2=1-((y-X@beta)**2).sum()/((y-y.mean())**2).sum()
  # rank-based R2
  yr=stats.rankdata(y);b2,*_=np.linalg.lstsq(X,yr,rcond=None);r2r=1-((yr-X@b2)**2).sum()/((yr-yr.mean())**2).sum()
  print(f"- {ok}: R²={r2:.3f}（順位で {r2r:.3f}）")
print('\n## 家庭の経済力ごとの中央値')
print('|家庭|人数|最高年収|平均年収|最終資産|しあわせ合計|しあわせ/年|')
print('|---|---|---|---|---|---|---|')
for f in ['poor','normal','rich','elite']:
  g=[x['O'] for x in d if x['B']['fam']==f];m=lambda k:np.median([o[k] for o in g])
  print(f"|{f}|{len(g)}|{m('maxInc'):.0f}|{m('avgInc'):.0f}|{m('assets'):.0f}|{m('happy'):.0f}|{m('happyPerY'):.1f}|")
# overlap: share of poor-born whose happyPerY exceeds elite/rich median
hp=lambda f:[x['O']['happyPerY'] for x in d if x['B']['fam']==f]
for a,b in [('poor','rich'),('poor','elite')]:
  A,Bv=np.array(hp(a)),np.median(hp(b));print(f"- {a}生まれで、しあわせ/年が{b}生まれの中央値を上回る人：{(A>Bv).mean()*100:.0f}%")
ai=lambda f:[x['O']['avgInc'] for x in d if x['B']['fam']==f]
for a,b in [('poor','rich'),('poor','elite')]:
  A,Bv=np.array(ai(a)),np.median(ai(b));print(f"- {a}生まれで、平均年収が{b}生まれの中央値を上回る人：{(A>Bv).mean()*100:.0f}%")
# within-fam variance share for happiness vs income (eta^2)
def eta(k):
  y=np.array([x['O'][k] for x in d],float);gm=y.mean();ssb=sum(len(g)*(np.mean(g)-gm)**2 for g in [[x['O'][k] for x in d if x['B']['fam']==f] for f in FR]);return ssb/((y-gm)**2).sum()
print('\n## 家庭の違いで説明できるばらつき（η²）')
for k in ['maxInc','avgInc','assets','happy','happyPerY']:print(f"- {k}: {eta(k)*100:.1f}%")
