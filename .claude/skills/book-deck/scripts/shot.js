#!/usr/bin/env node
// 截某一頁的圖，用來給使用者看。
//   node shot.js <deck 目錄> <頁 id> <輸出 png>
// 比叫 artifact-emulator 可靠：它會跳過已經看過而沒變動的頁。
// 改完一定重截，不要把改之前的圖送出去。
const {chromium}=require('playwright'), fs=require('fs'), path=require('path');
(async()=>{
  const [deck,id,out]=process.argv.slice(2);
  if(!deck||!id||!out){console.error('用法: node shot.js <deck目錄> <頁id> <輸出png>');process.exit(1);}
  const css=fs.readFileSync(path.join(deck,'deck.css'),'utf8');
  const s=fs.readFileSync(path.join(deck,'slides',`${id}.html`),'utf8');
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
  await p.setContent(`<html><head>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;700&family=Noto+Serif+TC:wght@700&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box}html,body{margin:0}
section{width:1920px;height:1080px;overflow:hidden}
${css}aside{display:none!important}</style></head><body>${s}</body></html>`);
  await p.waitForTimeout(1500);           // 等網頁字型載入
  await p.locator('section').screenshot({path:out});
  await b.close();
  console.log(out);
})();
