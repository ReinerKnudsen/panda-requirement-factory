const fs = require('fs');
const path = require('path');
const { chromium } = require('/Users/RKnudsen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const work = path.resolve('tmp/pdfs/playbook-2026-12-12');
const chunks='/Users/RKnudsen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/chunks';
const mermaidModule=fs.readdirSync(chunks).find(name=>/^mermaid\.core-.*\.mjs$/.test(name));
if(!mermaidModule) throw new Error('Lokales Mermaid-Modul nicht gefunden');
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:"/Users/RKnudsen/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell"});
 const page=await browser.newPage({viewport:{width:1400,height:1100},deviceScaleFactor:2});
 await page.route('http://playbook.local/**',async route=>{
  const url=new URL(route.request().url());
  if(url.pathname==='/') return route.fulfill({contentType:'text/html',body:'<html><body style="margin:0;background:white"><div id="drawing" style="display:inline-block;padding:20px"></div></body></html>'});
  const name=path.basename(url.pathname);
  let body=fs.readFileSync(path.join(chunks,name),'utf8');
  body=body.replace(/^import \{ createRequire as __createRequire \} from "node:module"; const require = __createRequire\(import.meta.url\);\s*/, '');
  await route.fulfill({contentType:'text/javascript',body});
 });
 await page.goto('http://playbook.local/');
 await page.evaluate(async(moduleName)=>{
  const {default:mermaid}=await import('http://playbook.local/'+moduleName);
  mermaid.initialize({startOnLoad:false,theme:'base',securityLevel:'strict',fontFamily:'Arial',themeVariables:{primaryColor:'#edf3f7',primaryTextColor:'#162a3a',primaryBorderColor:'#718ca0',lineColor:'#537085',secondaryColor:'#faf7ed',tertiaryColor:'#f6f7f8',fontSize:'16px'},flowchart:{htmlLabels:false,curve:'linear',useMaxWidth:false,nodeSpacing:30,rankSpacing:45}});
  window.diagramMermaid=mermaid;
 },mermaidModule);
 const items=JSON.parse(fs.readFileSync(path.join(work,'diagrams.json')));
 for(const item of items){
  if(process.argv[2] && item.id!==process.argv[2]) continue;
  await page.evaluate(async ({code,id})=>{
   const {svg}=await window.diagramMermaid.render(id,code);
   document.getElementById('drawing').innerHTML=svg;
   await document.fonts.ready;
  },item);
  await page.locator('#drawing').screenshot({path:path.join(work,item.id+'.png')});
  console.log(item.id+' '+item.file);
 }
 await browser.close();
})().catch(err=>{console.error(err);process.exit(1)});
