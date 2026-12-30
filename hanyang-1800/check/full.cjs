// node full.cjs OUT "x,z,h,tx,tz,dy,0,hour" ... : pictures with full detail switched on
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const R=path.join(__dirname,'../jongno'),O=process.argv[2];
const mt={html:'text/html',js:'text/javascript',json:'application/json',png:'image/png',jpg:'image/jpeg',css:'text/css'};
http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).slice(1)||'index.html');fs.readFile(f,(e,d)=>{if(e){console.log('404',q.url);r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[f.split('.').pop()]||'text/plain'});r.end(d)})}).listen(0,async function(){
 const t0=Date.now(),b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:800,height:500}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log('ERR',m.text().slice(0,300)));
 await p.addInitScript(()=>localStorage.setItem('hanyang-detail','full'));
 await p.goto('http://localhost:'+this.address().port+'/index.html');await p.waitForFunction('window.ready',null,{timeout:110000});console.log('ready',Date.now()-t0,await p.evaluate(()=>document.getElementById('fd')?.textContent));
 await p.evaluate(async()=>{hy.S.auto=false;hy.begin();hy.S.hold=1;document.querySelectorAll('body > *').forEach(e=>{if(!e.contains(hy.r.domElement))e.style.display='none'})});let i=0;
 for(const v of process.argv.slice(3)){const [x,z,h,tx,tz,dy,w,hr]=v.split(',').map(Number);await p.evaluate(async([x,z,h,tx,tz,dy,hr])=>{const a=hy.area?.();hy.setHour(hr,1);hy.go(x,z,h,[tx,tz,dy]);for(const q of hy.reb.list)if(q.zone?.(x,z,4)&&!q.ready)await hy.fetchArea(q);hy.grab(3)},[x,z,h,tx,tz,dy,hr]);await p.screenshot({path:`${O}${i++}.png`,timeout:90000})}
 console.log('done',Date.now()-t0);await b.close();process.exit()});
