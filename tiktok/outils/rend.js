const {chromium}=require('/opt/npm-tools/node_modules/playwright');
// usage: node rend.js jobs.json   jobs=[{hash,out,mode:'still'|'video',dur}]
(async()=>{
 const jobs=JSON.parse(require('fs').readFileSync(process.argv[2]));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const j of jobs){
  await p.goto('file:///home/claude/tk/tpl.html?r='+Math.random()+'#'+j.hash);await p.waitForTimeout(300);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(100);
  const set=async t=>p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),t);
  if(j.mode==='still'){await set(8500);await p.screenshot({path:j.out});continue}
  const fps=24,n=Math.round(j.dur*fps);require('fs').mkdirSync(j.out,{recursive:true});
  for(let i=0;i<n;i++){await set(i*1000/fps);await p.screenshot({path:`${j.out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:88})}
 }
 await b.close();
})();
