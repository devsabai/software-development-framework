// Verify actual offline HTML navigation against a generated index.
import puppeteer from "puppeteer-core";
import {pathToFileURL} from "node:url";
import assert from "node:assert/strict";
const [browserPath,file]=process.argv.slice(2);
const browser=await puppeteer.launch({executablePath:browserPath,headless:true,args:["--disable-background-networking","--disable-sync"],timeout:20000});
try {
  const page=await browser.newPage();
  const url=pathToFileURL(file).href;
  await page.goto(url,{waitUntil:"load"});
  const computed=()=>page.evaluate(()=>{
    const b=getComputedStyle(document.body), h=getComputedStyle(document.querySelector("h1")), card=getComputedStyle(document.querySelector("header"));
    return [b.backgroundColor,b.color,b.fontFamily,b.fontSize,b.lineHeight,h.color,h.fontSize,card.backgroundColor,card.borderTopColor,card.borderRadius];
  });
  const indexTheme=await computed();
  const links=await page.$$eval('article a',a=>a.map(x=>({href:x.href,text:x.textContent})));
  assert.equal(links.length,15);
  for(const link of links.filter(x=>x.text==="HTML")){
    const selector='a[href="'+new URL(link.href).pathname.split('/').slice(-6).join('/')+'"]';
    await Promise.all([page.waitForNavigation({waitUntil:"load"}),page.click(selector)]);
    assert.equal(page.url(),link.href);
    assert.deepEqual(await computed(),indexTheme,"HTML theme differs from index");
    await Promise.all([page.waitForNavigation({waitUntil:"load"}),page.click('a[href="../../../../../index.html"]')]);
    assert.equal(page.url(),url);
  }
  console.log("5 HTML forward/back navigation and computed theme checks passed; 15 index links.");
} finally {await browser.close();}
