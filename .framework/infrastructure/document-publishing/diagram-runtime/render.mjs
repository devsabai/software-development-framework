// Local static PNG rendering. Source and config arrive as JSON on stdin; never execute source as JS.
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer-core";
let input = ""; process.stdin.setEncoding("utf8");
for await (const chunk of process.stdin) input += chunk;
const request = JSON.parse(input);
const bundle = fileURLToPath(new URL("./node_modules/mermaid/dist/mermaid.min.js", import.meta.url));
let browser;
try {
  browser = await puppeteer.launch({
    executablePath: request.browser, headless: true,
    args: ["--disable-background-networking", "--disable-sync", "--no-first-run", "--no-default-browser-check"],
    timeout: 20000,
  });
  const page = await browser.newPage();
  await page.setRequestInterception(true);
  page.on("request", r => r.abort().catch(() => {}));
  await page.setViewport({width: 1280, height: 1000, deviceScaleFactor: 2});
  await page.setContent('<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\'; style-src \'unsafe-inline\'; img-src data:; connect-src \'none\';"><body style="margin:0;background:#fff"><div id="diagram" style="display:inline-block;padding:16px;background:#fff"></div>');
  await page.addScriptTag({path:bundle});
  const results=[];
  for (const item of request.items) {
    try {
      await page.evaluate(async ({source, font, id}) => {
        const m=window.mermaid;
        if (!m) throw Error("Mermaid bundle missing");
        m.initialize({startOnLoad:false,securityLevel:"strict",htmlLabels:false,
          suppressErrorRendering:true, theme:"neutral",fontFamily:font,
          maxTextSize:20000,maxEdges:200,flowchart:{htmlLabels:false,useMaxWidth:false}});
        const target=document.getElementById("diagram");
        target.replaceChildren();
        const {svg}=await m.render("diagram_"+id,source);
        // No interactive bindings. Reject external links, images and foreign HTML.
        const parsed=new DOMParser().parseFromString(svg,"image/svg+xml");
        if(parsed.querySelector("parsererror, script, foreignObject, image, a"))
          throw Error("Unexpected active or external SVG element");
        for(const el of parsed.querySelectorAll("*")) for(const a of el.attributes){
          if(a.name.toLowerCase().startsWith("on") || ((a.localName==="href" || a.localName==="src") && !a.value.startsWith("#")))
            throw Error("Unexpected active SVG attribute");
        }
        target.append(document.importNode(parsed.documentElement,true));
        await document.fonts.ready;
      },{source:item.source,font:request.font,id:item.id});
      const target=await page.$("#diagram");
      const box=await target.boundingBox();
      if(!box || box.width<20 || box.height<20 || box.width>2200 || box.height>2600) throw Error("Diagram exceeds pilot dimensions");
      const png=await target.screenshot({type:"png",encoding:"base64"});
      results.push({id:item.id,png});
    } catch (e) { results.push({id:item.id,error:String(e.message).slice(0,240)}); }
  }
  process.stdout.write(JSON.stringify({browserVersion:await browser.version(),results}));
} finally { if(browser) await browser.close(); }
