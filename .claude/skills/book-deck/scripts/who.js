#!/usr/bin/env node
// 某頁超高時，找出是哪個元素撐的。
//   node who.js <deck 目錄> <頁 id>
// 讀法：.two 底下 .ask 和 .give 一樣高（align-items:stretch），
// 要看它們各自的子元素才知道誰是真正的兇手。
const {chromium}=require('playwright'), fs=require('fs'), path=require('path');
(async()=>{
  const deck=process.argv[2];
  if(!deck||!process.argv[3]){console.error('用法: node who.js <deck目錄> <頁id...>');process.exit(1);}
  const css=fs.readFileSync(path.join(deck,'deck.css'),'utf8');
  const b=await chromium.launch(), p=await b.newPage({viewport:{width:1920,height:1080}});
  for(const id of process.argv.slice(3)){
    const s=fs.readFileSync(path.join(deck,'slides',`${id}.html`),'utf8');
    await p.setContent(`<html><head><style>${css}aside{display:none!important}</style></head><body>${s}</body></html>`);
    await p.waitForTimeout(220);
    console.log(`\n== ${id} ==`, await p.evaluate(()=>{
      const h=e=>Math.round(e.getBoundingClientRect().height), sec=document.querySelector('section');
      let o=` 總高 ${h(sec)}（超 ${h(sec)-1080}）\n`;
      const walk=(el,d)=>[...el.children].forEach(c=>{
        if(c.tagName==='ASIDE'||c.classList.contains('pg')||h(c)<24)return;
        o+=`${'  '.repeat(d+1)}${(c.className||c.tagName).slice(0,24).padEnd(25)} ${h(c)}\n`;
        if(d<2)walk(c,d+1);});
      walk(sec,0); return o;}));
  }
  await b.close();
})();
