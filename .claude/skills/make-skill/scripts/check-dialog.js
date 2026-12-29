#!/usr/bin/env node
// 查一個領域 skill 的對話層。人眼看不出死路，這支看得出來。
//   node check-dialog.js skills/<領域>
// 查五件事：卡存不存在、選項有沒有死路、每一關接不接得到卡、兜底入口、白話翻譯。
//
// 🔴 2026-12-29 改成通用：原本寫死 references/conversation.md 單檔
// 與 references/capabilities/（卡複製一份進 skill）——那是第一版 skill 的結構。
// 換一種結構（多檔一關一檔、卡不複製而是指回 books/）就整支卡住，
// 跟 CLAUDE.md「規則要通用」是同一條。現在掃 references/ 底下所有 .md，
// 卡從 repo 的 books/*/.cangjie/ 找。
const fs = require('fs'), path = require('path');

const dir = process.argv[2];
if (!dir) { console.error('用法: node check-dialog.js <skills/領域 的路徑>'); process.exit(1); }

// ── 收集這個 skill 的所有 .md（SKILL.md ＋ references/ 底下全部，含子目錄）
const walk = d => fs.existsSync(d) ? fs.readdirSync(d, { withFileTypes: true }).flatMap(e =>
  e.isDirectory() ? walk(path.join(d, e.name)) : (e.name.endsWith('.md') ? [path.join(d, e.name)] : [])) : [];
const files = walk(dir);
if (!files.length) { console.error(`✗ ${dir} 底下沒有任何 .md`); process.exit(1); }
const parts = files.map(f => ({ file: f, txt: fs.readFileSync(f, 'utf8') }));
const txt = parts.map(p => p.txt).join('\n');

// ── 卡在哪：先找 skill 自己帶的副本，沒有就找 repo 的 books/
const cards = new Set();
const localCards = path.join(dir, 'references', 'capabilities');
if (fs.existsSync(localCards))
  fs.readdirSync(localCards).filter(f => f.endsWith('.md')).forEach(f => cards.add(f.slice(0, -3)));
for (const b of (fs.existsSync('books') ? fs.readdirSync('books') : [])) {
  const d = path.join('books', b, '.cangjie', 'capabilities', 'cards');
  if (fs.existsSync(d)) fs.readdirSync(d).filter(f => f.endsWith('.md')).forEach(f => cards.add(f.slice(0, -3)));
}
if (!cards.size) { console.error('✗ 一張卡都找不到（skill 自己沒帶副本，books/*/.cangjie/ 也沒有）'); process.exit(1); }

// ── 任務 id 不是卡名，但長得一樣（kebab-case）。從 domains/*/domain.yaml 讀進來當白名單。
const jobs = new Set();
for (const d of (fs.existsSync('domains') ? fs.readdirSync('domains') : [])) {
  const y = path.join('domains', d, 'domain.yaml');
  if (!fs.existsSync(y)) continue;
  for (const m of fs.readFileSync(y, 'utf8').matchAll(/^\s*-\s+id:\s*([a-z][a-z0-9-]+)\s*$/gm)) jobs.add(m[1]);
}

let bad = 0;
const fail = (what, detail) => { console.log(`  ✗ ${what}  ${detail}`); bad++; };

// 1 — 提到的卡，檔案在不在
console.log('\n【1】對話裡提到的卡，檔案都存在嗎');
const WORDS = /^(needs-review|source-faithful|claimed-not-covered|single-source|card-orphan|conflict|out-of-scope|make-skill|book-deck|add-book|cangjie-skill|check-dialog|ai-solo-company)$/;
const named = [...new Set([...txt.matchAll(/`([a-z][a-z0-9-]{2,})`/g)].map(m => m[1]))]
  .filter(n => n.includes('-') && !n.endsWith('.md') && !n.endsWith('.yaml') && !WORDS.test(n));
const dead = named.filter(n => !cards.has(n) && !jobs.has(n));
dead.length ? dead.forEach(d => fail("卡不存在", `\`${d}\``))
  : console.log(`  ✓ 提到 ${named.filter(n => cards.has(n)).length} 張卡（共 ${cards.size} 張），全部存在`);

// 2 — 選項有沒有死路。路由只在「選單」裡要求；問句底下的選項接的是同一關的下一題
console.log('\n【2】兜底入口與判站選單的每個選項都有下一步嗎（死路）');
let optTotal = 0;
for (const { file, txt: t } of parts) {
  // 一個選單＝連續兩行以上「數字 兩個空白 文字」
  const blocks = t.split(/\n\s*\n/).filter(b => [...b.matchAll(/^[0-9]\s{2,}\S/gm)].length >= 2);
  for (const b of blocks) {
    const opts = [...b.matchAll(/^([0-9])\s{2,}(.+)$/gm)];
    // 整個選單都沒有 → 的，是「一次問一題」的清單（不是路由選單），跳過
    if (!opts.some(m => m[2].includes('→'))) continue;
    optTotal += opts.length;
    opts.filter(m => !m[2].includes('→')).forEach(m =>
      fail('選項沒有下一步', `${path.basename(file)}「${m[2].slice(0, 26)}」`));
  }
}
if (optTotal) console.log(`  ✓ ${optTotal} 個路由選項都有 →`);
else fail('找不到任何路由選單', '（選單的選項要寫「1  <選項>  → <去哪>」）');

// 3 — 每一關接不接得到卡
console.log('\n【3】每一關都接得到卡，或標明沒有卡嗎');
let gates = 0;
for (const { file, txt: t } of parts) {
  if (!/^#\s/m.test(t)) continue;              // 沒有 H1 的（README）跳過
  if (/references[\/\\](README|gaps|crosscutting)\.md$/.test(file)) continue;  // 說明與條件表不是關
  if (path.basename(file) === 'SKILL.md') continue;
  gates++;
  const name = (t.match(/^#\s+(.+)$/m) || [, file])[1].trim();
  const hasCard = named.some(n => t.includes('`' + n + '`'));
  const declared = /(沒有卡|沒有能用的|接不住)/.test(t);
  if (!hasCard && !declared) fail('這一關既沒接到卡，也沒標明沒有卡', name);
}
console.log(`  ${gates} 關檢查完`);

// 4 — 兜底入口的選項數
console.log('\n【4】兜底入口的選項數在 3–7 之間嗎');
const entry = txt.match(/##[^\n]*兜底[^\n]*\n([\s\S]*?)(?=\n## |\n--- |$)/);
if (!entry) fail('找不到兜底入口', '（標題要含「兜底」兩個字）');
else {
  const n = [...entry[1].matchAll(/^[1-9]\s{2,}/gm)].length;
  n >= 3 && n <= 7 ? console.log(`  ✓ ${n} 個選項`) : fail('選項數不對', `${n} 個，要 3–7`);
  /^0\s{2,}/m.test(entry[1]) || fail('沒有「我不確定」的出口', '要有編號 0 的選項');
}

// 5 — 白話對照表裡的書本詞彙，對話裡有沒有漏翻
console.log('\n【5】書的詞有沒有漏翻成白話');
const tbl = txt.match(/\|\s*書的說法\s*\|[\s\S]*?(?=\n\n|\n#|$)/);
if (!tbl) console.log('  － 沒有白話對照表（不是每個領域都需要）');
else {
  const terms = [...tbl[0].matchAll(/^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$/gm)]
    .map(m => m[1].trim()).filter(x => x && !/^[-: ]+$/.test(x) && x !== '書的說法');
  // 對話腳本（references/station*、entry-exit）裡出現書的詞，而且沒有跟著白話或註記
  const scripts = parts.filter(p => /(station-\d|entry-exit)\.md$/.test(p.file));
  let raw = 0;
  for (const t of terms) for (const s of scripts) {
    for (const m of [...s.txt.matchAll(new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g'))]) {
      const ctx = s.txt.slice(Math.max(0, m.index - 60), m.index + 60);
      if (!/[（(「]/.test(ctx)) { fail('書的詞沒翻白話', `${path.basename(s.file)}「${t}」`); raw++; }
      break;
    }
  }
  if (!raw) console.log(`  ✓ 對照表 ${terms.length} 個詞，腳本裡沒有漏翻的`);
}

console.log(bad === 0 ? '\n★ 全部通過。\n' : `\n★ ${bad} 項要修。\n`);
process.exit(bad === 0 ? 0 : 1);
