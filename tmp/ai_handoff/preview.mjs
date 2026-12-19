import fs from "node:fs";
import { DocumentFile, layoutDocumentPages, drawDocumentToCtx } from 'file:///C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import { Canvas,FontLibrary } from 'file:///C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/node_modules/skia-canvas/lib/index.js';
const [file,out]=process.argv.slice(2);
const doc=await DocumentFile.importDocx(fs.readFileSync(file));
const pages=layoutDocumentPages(doc,new Canvas(816,1056).getContext("2d"));
console.log("Page count", pages.length);
const can=new Canvas(612,792);
for(let i=0;i<pages.length;i++){
 const p=pages[i];
 const c=i===0 ? can.getContext('2d') : can.newPage(612,792);
 c.scale(612/p.widthPx,792/p.heightPx);
 c.fillStyle='#ffffff';c.fillRect(0,0,p.widthPx,p.heightPx);
 drawDocumentToCtx(doc,c,{pageIndex:i,clear:false,drawPageOutline:false});
}
await can.saveAs(out,{outline:true});

