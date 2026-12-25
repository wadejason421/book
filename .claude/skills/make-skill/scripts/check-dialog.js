#!/usr/bin/env node
// 查一個領域 skill 的對話層。人眼看不出死路，這支看得出來。
//   node check-dialog.js skills/<領域>
// 查四件事：卡存不存在、選項有沒有死路、每一關接不接得到卡、選項數。
const fs = require('fs'), path = require('path');

const dir = process.argv[2];
if (!dir) { console.error('用法: node check-dialog.js <skills/領域 的路徑>'); process.exit(1); }

const conv = path.join(dir, 'references', 'conversation.md');
if (!fs.existsSync(conv)) { console.error(`✗ 找不到 ${conv}`); process.exit(1); }

const txt = fs.readFileSync(conv, 'utf8');
const cardDir = path.join(dir, 'references', 'capabilities');
const cards = new Set(fs.readdirSync(cardDir).filter(f => f.endsWith('.md')).map(f => f.slice(0, -3)));

let bad = 0;
const fail = (what, detail) => { console.log(`  ✗ ${what}  ${detail}`); bad++; };

// 1 — 提到的卡，檔案在不在
console.log('\n【1】對話裡提到的卡，檔案都存在嗎');
const named = [...new Set([...txt.matchAll(/`([a-z][a-z0-9-]{2,})`/g)].map(m => m[1]))]
  .filter(n => n.includes('-') && !n.endsWith('.md') && !n.endsWith('.yaml'));
const dead = named.filter(n => !cards.has(n) && !/^(needs-review|source-faithful|claimed-not-covered|single-source|card-orphan|conflict)$/.test(n));
dead.length ? dead.forEach(d => fail('卡不存在', `\`${d}\``)) : console.log(`  ✓ 提到 ${named.length} 張卡，全部存在`);

// 2 — 選項有沒有死路
console.log('\n【2】每個選項都有下一步嗎（死路）');
const opts = [...txt.matchAll(/^(\d)\s{2,}(.+)$/gm)];
const noNext = opts.filter(m => !m[2].includes('→'));
noNext.length ? noNext.forEach(m => fail('選項沒有下一步', `「${m[2].slice(0, 28)}」`)) : console.log(`  ✓ ${opts.length} 個選項都有 →`);

// 3 — 每一關接不接得到卡
console.log('\n【3】每一關都接得到卡，或標明沒有卡嗎');
const gates = txt.split(/^### /m).slice(1);
gates.forEach(g => {
  const name = g.split('\n')[0].trim();
  const hasCard = /\*\*用到的卡\*\*/.test(g);
  const declared = /這一關.{0,6}(沒有卡|沒有能用的)/.test(g);
  if (!hasCard && !declared) fail('這一關既沒接到卡，也沒標明沒有卡', name);
});
console.log(`  ${gates.length} 關檢查完`);

// 4 — 兜底入口的選項數
console.log('\n【4】兜底入口的選項數在 3–7 之間嗎');
const entry = txt.match(/##[^\n]*兜底[^\n]*\n([\s\S]*?)(?=\n## |\n### |$)/);
if (!entry) fail('找不到兜底入口', '（標題要含「兜底」兩個字）');
else {
  const n = [...entry[1].matchAll(/^[1-9]\s{2,}/gm)].length;
  n >= 3 && n <= 7 ? console.log(`  ✓ ${n} 個選項`) : fail('選項數不對', `${n} 個，要 3–7`);
  /^0\s{2,}/m.test(entry[1]) || fail('沒有「我不確定」的出口', '要有編號 0 的選項');
}

console.log(bad === 0 ? '\n★ 全部通過。\n' : `\n★ ${bad} 項要修。\n`);
process.exit(bad === 0 ? 0 : 1);
