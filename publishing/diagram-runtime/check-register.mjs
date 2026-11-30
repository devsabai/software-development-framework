// Browser integration test: open generated local document, exercise controls.
import puppeteer from "puppeteer-core";
import {pathToFileURL} from "node:url";
import assert from "node:assert/strict";
const [browserPath,file]=process.argv.slice(2);
const browser=await puppeteer.launch({executablePath:browserPath,headless:true,args:["--disable-background-networking","--disable-sync"],timeout:20000});
try{
  const page=await browser.newPage();
  const errors=[];
  page.on("pageerror", e=>errors.push(e.message));
  await page.setRequestInterception(true);
  page.on("request",r=>r.url().startsWith("file:")||r.url().startsWith("data:")?r.continue().catch(()=>{}):r.abort().catch(()=>{}));
  await page.goto(pathToFileURL(file).href,{waitUntil:"load"});
  const section="[data-filterable]";
  await page.waitForSelector(section+" output");
  const result=await page.evaluate(s=>{
    const section=document.querySelector(s), input=section.querySelector("input"), sort=section.querySelector("[data-sort]"), status=section.querySelector("select"), out=section.querySelector("output"), table=section.querySelector("table");
    const initial=out.textContent, count=table.tBodies[0].rows.length;
    const change=(e)=>e.dispatchEvent(new Event("change"));
    input.value="__never_match__";input.dispatchEvent(new Event("input"));
    const none=Array.from(table.tBodies[0].rows).every(r=>r.hidden);
    input.value="";input.dispatchEvent(new Event("input"));
    const restored=Array.from(table.tBodies[0].rows).every(r=>!r.hidden);
    if(status.options.length>1){status.selectedIndex=1;change(status);}
    const filtered=Array.from(table.tBodies[0].rows).filter(r=>!r.hidden).length;
    status.value="";change(status);
    sort.value="0";change(sort);
    const order=Array.from(table.tBodies[0].rows,r=>r.cells[0].textContent);
    sort.value="-1";change(sort);
    return {initial,count,none,restored,filtered,order,final:out.textContent,statusOptions:status.options.length};
  },section);
  assert.ok(result.count>=2,"Need multiple fixture rows");
  assert.equal(result.initial,result.count+" / "+result.count+" rows");
  assert.ok(result.none&&result.restored);
  assert.ok(result.filtered>0&&result.filtered<result.count,"Status filter failed");
  assert.deepEqual(result.order,[...result.order].sort());
  assert.equal(result.final,result.initial);
  assert.ok(result.statusOptions>=3);
  assert.deepEqual(errors,[]);
  console.log(JSON.stringify(result));
}finally{await browser.close();}
