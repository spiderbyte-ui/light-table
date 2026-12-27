// Node 20+ checks for the local motion model. With @napi-rs/canvas present,
// use the actual Canvas paths and optionally save a preview via PREVIEW_PNG.
const fs=require("node:fs"), vm=require("node:vm"), path=require("node:path"), assert=require("node:assert/strict");
const html=fs.readFileSync(path.join(__dirname,"../LightTable-Motion.html"),"utf8");
let makeCanvas;
try { makeCanvas = require("@napi-rs/canvas").createCanvas; }
catch {
  const brush = new Proxy({}, { get:()=>()=>brush });
  makeCanvas=()=>({getContext:()=>brush});
}
const controls=Object.fromEntries(Array.from(html.matchAll(/id="(.*?)"/g),x=>[x[1],{setAttribute(k,v){this[k]=v}}]));
const canvas=controls.table=makeCanvas(940,940);
canvas.getBoundingClientRect=()=>({left:0,top:0,width:700,height:700});
canvas.setPointerCapture=()=>{};
let frame;
const sandbox=vm.createContext({Math,document:{getElementById:id=>controls[id],createElement:()=>makeCanvas(300,150)},window:{devicePixelRatio:1,addEventListener(){}},requestAnimationFrame:fn=>{frame=fn;return 1},cancelAnimationFrame(){},performance:{now:()=>0}});
function run(script){return vm.runInContext(script,sandbox)}
run(html.split('<script>')[1].split('</script>')[0]);
if(process.env.PREVIEW_PNG&&canvas.toBuffer)fs.writeFileSync(process.env.PREVIEW_PNG,canvas.toBuffer('image/png'));
for (const length of [184.5,220]){
  controls.model.onchange({target:{value:length}});
  controls.fold.onclick(); assert.equal(+controls.radius.textContent,0);
  controls.extend.onclick();assert.equal(+controls.radius.textContent,length*2);
  controls.sand.onclick();
  canvas.onpointerdown({isPrimary:true,clientX:525,clientY:350,pointerId:1});
  assert.equal(+controls.radius.textContent,280);
  canvas.onpointermove({isPrimary:true,clientX:700,clientY:600});
  assert.equal(+controls.radius.textContent,length*2);canvas.onpointerup();
  controls.mech.onclick();
  for (const branch of [1,-1]){
    run('branch='+branch);
    for(let angle=-180;angle<=180;angle+=10)for(let ratio of [0,.01,.25,.6,.8,1,1.2]){
      const r=length*2*ratio, x=Math.cos(angle*Math.PI/180)*r, y=Math.sin(angle*Math.PI/180)*r;
      const p=run('solve('+x+','+y+');positions()');
      const scale=ratio>1?1/ratio:1;
      assert.ok(Math.hypot(p.ball.x-scale*x,p.ball.y-scale*y)<1e-6);
      assert.ok(Math.abs(Math.hypot(p.elbow.x-p.ball.x,p.elbow.y-p.ball.y)-length)<1e-6);
    }
  }
  controls.reset.onclick();controls.run.onclick();frame(617);
  assert.ok(+controls.radius.textContent<=2*length);
  controls.run.onclick();controls.clear.onclick();assert.equal(run('trail.length'),1)
}
console.log('Pass: both link lengths, folded and extended reach, dragging, clamping, over 1,000 inverse-kinematic cases, play/pause and clear.');
