/* じんせいクエストの攻略ガイド（src/guide/index.html）を作る。
   使い方:  node tools/build_guide.js   （そのあと python3 tools/build_site.py で docs/guide/ に出る）
   - ゲーム本体（src/index.html）をブラウザで開き、職業・特殊能力・称号などのデータを読み出す
   - tools/guide_template.html の <!--GUIDE_DATA--> に埋め込む。文章は template 側を手で更新する
   ゲームを更新したら、このスクリプトを実行し直すこと（データの表は自動で最新になる）。 */
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const REPO = path.dirname(__dirname);
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + path.join(REPO, 'src', 'index.html'));
  await pg.waitForFunction(() => typeof JOBS !== 'undefined');
  const D = await pg.evaluate(() => {
    const nm = k => (SKILLS[k] || {}).name || k;
    return {
      fam: FAM.map(f => ({ id: f.id, name: f.name, w: f.w, start: f.start, inherit: f.inherit, univPay: f.univPay, slots: f.slots, allow: ALLOW_MUL[f.id] })),
      warm: WARM.map(w => ({ name: w.name, w: w.w })),
      ped: Object.entries(PED).map(([k, v]) => ({ id: k, name: v.name })), pedW: PED_W,
      tal: TAL, stat: STAT, stage: STAGE_NAME,
      lessons: LESSONS.map(l => ({ name: l.name, t: l.t })), clubs: CLUBS.map(c => ({ name: c.name, t: c.t })),
      jobs: JOBS.map(j => ({ name: j.name, req: j.req, base: j.base, stress: j.stress, dream: !!j.dream, univ: !!j.univ, hidden: !!j.hidden, hint: j.hint || '', t: j.t, city: CITY_JOBS.has(j.id), route: !!j.route })),
      areas: Object.values(AREAS).map(a => ({ n: a.n, ex: a.ex, pro: a.pro, con: a.con, rent: a.rent })),
      skills: Object.entries(SKILLS).map(([k, v]) => ({ name: v.name, desc: v.desc, gold: !!v.gold, ev: !!v.ev, req: (v.req || []).map(nm), need: v.need && !v.ev ? STAT[v.need[0]] + letter(v.need[1]) + '以上' : '', cost: v.cost || null, hidden: !!v.hidden, by: v.by ? (MOBS[v.by] ? MOBS[v.by].name : PEOPLE[v.by].name) : '' })),
      bad: Object.values(BAD).map(v => ({ name: v.name, desc: v.desc })),
      titles: TITLES.map(t => ({ id: t[0], name: t[1], desc: t[2], end: TITLE_END.has(t[0]) })),
      births: Object.values(BIRTHS).map(v => ({ name: v.name, desc: v.desc, weak: v.weak || '' })),
      chal: CHALLENGES.map(c => ({ name: c.name, desc: c.desc })),
      lives: LIVES.map(x => ({ name: x[1], desc: x[2] })),
      quests: QUESTS.map(q => ({ name: q.name, desc: q.desc, title: q.title })), qtitles: QTITLES.map(t => ({ name: t[1], desc: t[2] })),
      inv: Object.values(INV).map(v => ({ name: v.name, risk: v.risk, desc: v.desc, exp: v.exp })),
      props: Object.values(PROPS).map(p => ({ name: p.name, price: p.price, yld: p.yld })),
      loans: Object.entries(LOANSPEC).map(([k, l]) => ({ key: k, name: l.name, down: l.down, years: l.years, rate: l.rate, for: k === 'prop' ? Object.values(PROPS).map(p => p.name) : ITEMS.filter(it => it.loan === k).map(it => it.name) })),
      partners: PART.map(([id]) => ({ name: MOBS[id] ? MOBS[id].name : PEOPLE[id].name, mob: !!MOBS[id] })),
      people: [...NAKAMA, ...(typeof FRIENDS !== 'undefined' ? FRIENDS : [])].map(id => ({ name: PEOPLE[id].name, role: PEOPLE[id].role, ages: PEOPLE[id].ages, love: !!PEOPLE[id].love, rom: !!PEOPLE[id].rom, fr: !!PEOPLE[id].friend, mar: typeof MAR_IDS !== 'undefined' && MAR_IDS.includes(id) })),
      shapes: [['big','大きい'],['mid','中くらい'],['small','小さい']].map(([a,n])=>({name:n,c:TJCOL[a],pk:trajText({a,k:'peak',p:[41,46]}),pk2:trajText({a,k:'peak',p:[28,34]}),no:trajText({a,k:'flat'})})), tj: TJ, items: ITEMS.length,
    };
  });
  await b.close();
  if (errs.length) console.warn('page errors:', errs);
  D.built = new Date().toISOString().slice(0, 10);
  const tpl = fs.readFileSync(path.join(__dirname, 'guide_template.html'), 'utf8');
  const html = tpl.replace('<!--GUIDE_DATA-->', '<script>const G=' + JSON.stringify(D).replace(/</g, '\\u003c') + ';</script>');
  fs.mkdirSync(path.join(REPO, 'src', 'guide'), { recursive: true });
  fs.writeFileSync(path.join(REPO, 'src', 'guide', 'index.html'), html);
  console.log('src/guide/index.html written:', D.jobs.length, 'jobs,', D.skills.length, 'skills,', D.titles.length, 'titles');
})();
