// 生まれと結果の関係を測る自動プレイ（検証用。ゲーム本体には含まれない）
// 使い方：src/ を localhost:8765 で配信して（cd src && python3 -m http.server 8765）
//   node tools/sim_birth.js 人生の数 出力.json 方針(random|study|sense|social) 並列数
//   python3 tools/sim_analyze.py 出力.json
// usage: node sim.js N OUT.json [policy=random|study] [workers=4]
const {chromium}=require('playwright');const fs=require('fs');
const N=+process.argv[2]||10,OUT=process.argv[3]||'sim.json',POL=process.argv[4]||'random',W=+process.argv[5]||4;
const runLives=async(b,n,wid)=>{const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
 await p.addInitScript(()=>{localStorage.clear();localStorage.setItem('jq-tut','1');localStorage.setItem('jq-tutoff','1');localStorage.setItem('jq-vol',JSON.stringify({bgm:0,se:0,mute:1}))});
 await p.goto('http://localhost:8765/index.html');await p.click('#born');await p.waitForTimeout(300);
 const out=[];
 for(let i=0;i<n;i++){
  const r=await p.evaluate(([POL])=>{
   // keep rendering cheap
   if(!window.__w){window.__w=1;const ec=economy;economy=function(c){const r0=ec.apply(this,arguments);if(window.__R&&s.age>=15){__R.inc+=Math.max(0,(c.inc||0));__R.incY++;if(s.job&&!s.retired)__R.workY++}return r0};
     window.renderAll=(function(f){return function(){if(window.__fast)return;return f.apply(this,arguments)}})(renderAll)}
   window.__fast=1;try{localStorage.clear()}catch(e){}
   newLife('テスト');window.__R={inc:0,incY:0,workY:0};
   const B={fam:s.fam.id,warm:s.warm.v,ped:s.ped,talSum:Object.values(s.talents).reduce((a,v)=>a+v,0),talMax:Math.max(...Object.values(s.talents)),tal:{...s.talents},birth:s.birth||'',frail:s.frail?1:0,bad:Object.keys(s.bad).length,genes:s.genes,kn:s.kn?s.kn.k:''};
   let steps=0;const t0=Date.now(),er=[];
   while(!s.dead&&steps<30000&&Date.now()-t0<60000){steps++;
    try{if(UI.sheet){closeSheet();continue}
     if(UI.mode==='talk'&&TK){clearInterval(tw.timer);clearTimeout(tw.auto);
      if(TK.mode==='choice'){const o=TK.line.choice.map((x,i)=>[x,i]).filter(([x])=>!x.disabled&&!x.hide);choose(o[Math.floor(Math.random()*o.length)][1])}
      else if(TK.mode==='judge'){if(TK.jroll==null){TK.jroll=ri(0,30);TK.jval=Math.round(TK.line.judge.val());TK.jscore=Math.round(TK.jval+s.yaruki*5+TK.jroll);TK.jok=TK.jscore>=TK.line.judge.need}judgeNext()}
      else nextLine();continue}
     if(s.dead)break;
     if(!s.offer||!s.offer.length){UI.mode='home';window.__fast=0;renderAll();window.__fast=1}
     const all=s.offer||[];const opts=all.filter(o=>!o.rest&&!o.play&&!o.clinic);
     if(POL==='sense'&&s.age>=18&&!s.flags.noInvest&&!s.autoKeep)s.autoKeep=200;
     let o;if(POL==='social'){const soc=opts.filter(x=>x.ch||x.tag==='people'||x.id==='family'||x.id==='date');o=s.genki<35?all.find(x=>x.rest):soc.length&&Math.random()<.8?soc[Math.floor(Math.random()*soc.length)]:opts[Math.floor(Math.random()*opts.length)]}
     else if(POL==='study'||POL==='sense'){o=s.genki<35?all.find(x=>x.rest):(all.find(x=>x.tag==='study')||opts[Math.floor(Math.random()*opts.length)])}
     else o=s.genki<30?all.find(x=>x.rest):opts.length&&Math.random()<.8?opts[Math.floor(Math.random()*opts.length)]:all[Math.floor(Math.random()*all.length)];
     UI.mode='home';act(o||all[0]);
    }catch(e){er.push(e.message+' @'+(e.stack||'').split('\n').slice(1,4).join(' | '));if(er.length>5)break}}
   const yrs=s.yearly||[];const hAdult=yrs.filter(y=>y.age>=20).map(y=>y.h);
   return{B,O:{age:s.age,dead:!!s.dead,happy:s.happy,happyPerY:s.happy/Math.max(1,s.age),happyAdultAvg:hAdult.length?hAdult.reduce((a,v)=>a+v,0)/hAdult.length:null,
     assets:Math.round(assets()),maxInc:s.flags.maxInc||0,lifeInc:Math.round(__R.inc),avgInc:__R.workY?Math.round(__R.inc/__R.incY):0,edu:s.edu||'',job:s.job?s.job.name:'',married:s.partner&&s.partner.st===2?1:0,kids:s.kids.length,fire:s.fire?1:0,
     titles:(s.highlights||[]).length,yearly:yrs.map(y=>y.h)},steps,er}},[POL]);
  out.push(r);if(r.er.length)errs.push(...r.er)}
 await p.close();return{out,errs}};
(async()=>{const b=await chromium.launch();const t0=Date.now();const per=Math.ceil(N/W);
 const R=await Promise.all([...Array(W)].map((_,w)=>runLives(b,Math.min(per,N-w*per),w)));
 const all=R.flatMap(x=>x.out),errs=R.flatMap(x=>x.errs);
 fs.writeFileSync(OUT,JSON.stringify(all));console.log('lives',all.length,'sec',((Date.now()-t0)/1000).toFixed(1),'errs',[...new Set(errs)].slice(0,5),'notDead',all.filter(x=>!x.O.dead).length);await b.close()})();
