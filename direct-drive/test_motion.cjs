// Node 20+ checks for the local motion model. With @napi-rs/canvas present,
// use the actual Canvas paths and optionally save a preview via PREVIEW_PNG.
const fs=require("node:fs"), vm=require("node:vm"), path=require("node:path"), assert=require("node:assert/strict");
const html=fs.readFileSync(path.join(__dirname,"DD1-Motion.html"),"utf8");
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
controls.fold.onclick();assert.equal(+controls.radius.textContent,0);
controls.extend.onclick();assert.equal(+controls.radius.textContent,440);
controls.reset.onclick();assert.equal(+controls.radius.textContent,311.1);
controls.sand.onclick();controls.run.onclick();
for(let i=1;i<=160;i++){frame(i*80);
  const {ball:p}=run('positions()');
  assert(Math.abs(Math.hypot(p.x-194,p.y-220)-26)<.75);
}
assert(!run('playing'));assert.equal(+controls.radius.textContent,311.1);
controls.mech.onclick();controls.clear.onclick();assert.equal(run('trail.length'),1);
canvas.onpointerdown({isPrimary:true,clientX:525,clientY:350,pointerId:1});
assert.equal(+controls.radius.textContent,280);canvas.onpointerup();
console.log('Motion preview passed. Fold, extend, start, circle, clear and drag.');
