// Check generated offline history pages in a browser; no Office GUI claim.
import puppeteer from "puppeteer-core";
import {pathToFileURL,fileURLToPath} from "node:url";
import {existsSync} from "node:fs";
import assert from "node:assert/strict";
const [browserPath,file]=process.argv.slice(2);
const browser=await puppeteer.launch({executablePath:browserPath,headless:true,args:["--disable-background-networking","--disable-sync"],timeout:20000});
try {
  const page=await browser.newPage();
  const url=pathToFileURL(file).href;
  await page.goto(url,{waitUntil:"load"});
  await page.waitForSelector('a[href="version.html"]');
  await Promise.all([page.waitForNavigation({waitUntil:"load"}),page.click('a[href="version.html"]')]);
  const catalog=page.url();
  const versions=await page.$$eval('article a',links=>links.map(a=>({url:a.href,href:a.getAttribute("href")})));
  assert.ok(versions.length>0);
  let files=0;
  for(const version of versions){
    await Promise.all([page.waitForNavigation({waitUntil:"load"}),page.click('a[href="'+version.href+'"]')]);
    assert.equal(page.url(),version.url);
    const links=await page.$$eval('article a',a=>a.map(x=>({url:x.href,href:x.getAttribute("href"),text:x.textContent})));
    assert.ok(links.length>=3 && links.length%3===0);
    for(const l of links)assert.ok(existsSync(fileURLToPath(l.url)),l.url);
    files+=links.length;
    const doc=links.find(x=>x.text==="HTML");
    await Promise.all([page.waitForNavigation({waitUntil:"load"}),page.click('a[href="'+doc.href+'"]')]);
    assert.equal(page.url(),doc.url);
    await page.goBack({waitUntil:"load"});
    assert.equal(page.url(),version.url);
    await Promise.all([page.waitForNavigation({waitUntil:"load"}),page.click('nav a[href="../../version.html"]')]);
    assert.equal(page.url(),catalog);
  }
  console.log(JSON.stringify({versionIndexes:versions.length,historicalFileLinks:files,htmlNavigationChecks:versions.length}));
} finally {await browser.close();}
