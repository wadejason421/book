#!/usr/bin/env node
// 量投影片每頁的實際高度。artifact-emulator 抓不到這類溢出：
// section 是固定 1080px 的 flex column，內容過多時子元素被 flex 壓扁，
// 文字從框裡擠出去，但 emulator 的檢查不一定報錯。這支直接量「內容需要多高」。
//
//   node fit.js <deck 目錄> <頁 id...>
//   node fit.js ../../books/ai-solo-company/deck $(所有頁 id)
//
// 判讀：超過 1080 就是會被切；1041–1080 之間是臨界（餘 < 40px），字級一變就爆。
// 🔴 2026-12-31 修：註解原本寫「1050–1080」，程式判的是 h>1040，兩邊對不上。以程式為準。
const {chromium}=require('playwright'), fs=require('fs'), path=require('path');
(async()=>{
  const deck=process.argv[2], ids=process.argv.slice(3);
  if(!deck||!ids.length){console.error('用法: node fit.js <deck目錄> <頁id...>');process.exit(1);}
  const css=fs.readFileSync(path.join(deck,'deck.css'),'utf8');
  const b=await chromium.launch(), p=await b.newPage({viewport:{width:1920,height:1080}});
  let over=0, tight=0;
  for(const id of ids){
    const slide=fs.readFileSync(path.join(deck,'slides',`${id}.html`),'utf8');
    // aside 是講稿，真實渲染不顯示；.pg 是 absolute，不佔流
    await p.setContent(`<html><head><style>${css}
      aside{display:none!important}</style></head><body>${slide}</body></html>`);
    await p.waitForTimeout(250);
    const h=await p.evaluate(()=>Math.round(document.querySelector('section').getBoundingClientRect().height));
    const tag=h>1080?`★ 超出 ${h-1080}px`:h>1040?`⚠ 只剩 ${1080-h}px`:`ok 餘 ${1080-h}px`;
    if(h>1080)over++; else if(h>1040)tight++;
    console.log(`${id.padEnd(10)} ${String(h).padStart(5)}px  ${tag}`);
  }
  console.log(`\n★ 會被切（必修）：${over} 頁　⚠ 臨界（餘<40px，字級一變就爆）：${tight} 頁`);
  if(over===0)console.log('沒有頁被切。');
  await b.close();
})();
