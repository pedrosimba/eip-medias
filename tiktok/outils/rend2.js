const {chromium}=require('/opt/npm-tools/node_modules/playwright');
// node rend2.js jobs.json  -> for each job writes <outdir>/<name>-1.jpg (message) and -2.jpg (QR)
(async()=>{
 const jobs=JSON.parse(require('fs').readFileSync(process.argv[2]));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const j of jobs){
  await p.goto('file:///home/claude/tk/tpl.html?r='+Math.random()+'#'+j.hash);await p.waitForTimeout(250);
  await p.evaluate(()=>document.fonts.ready);
  const tq=await p.evaluate(()=>parseFloat(document.querySelector('.card').style.animationDelay)*1000);
  const set=async t=>p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),t);
  await set(tq-20);await p.screenshot({path:j.out+'-1.jpg',type:'jpeg',quality:90});
  await set(8500);await p.screenshot({path:j.out+'-2.jpg',type:'jpeg',quality:90});
 }
 await b.close();
})();
