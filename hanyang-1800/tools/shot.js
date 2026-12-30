// usage: node tools/shot.js page script.json|'js array' ; each shot {f,js,w,h,wait}
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'../'+(process.env.ROOT||'jongno')),out=process.env.OUT||(process.env.HANYANG_WORK||require('path').join(__dirname,'../work'));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.css':'text/css'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const W=+process.env.W||960,H=+process.env.H||600;const pg=await b.newPage({viewport:{width:W,height:H},hasTouch:!!process.env.TOUCH,isMobile:!!process.env.TOUCH});
  let n=0;pg.on('console',m=>{if(n++<30&&!/GPU stall|GL Driver/.test(m.text()))console.log('['+m.type()+']',m.text().slice(0,1500))});let bad;const err=new Promise((_,j)=>bad=j);err.catch(()=>{});pg.on('pageerror',e=>{console.log('[pageerror]',e.stack.slice(0,1500));bad(Error('page error'))});
  try{const t0=Date.now();await pg.goto('http://localhost:'+srv.address().port+'/'+process.argv[2]);await Promise.race([err,pg.waitForFunction('window.ready',null,{timeout:+process.env.TO||100000})]);console.log('ready',Date.now()-t0);
  for(const s of eval(process.argv[3])){const t1=Date.now();const v=s.js?await pg.evaluate(s.js):null;if(s.wait)await pg.waitForTimeout(s.wait);if(s.f)await pg.screenshot({path:out+'/'+s.f+'.png',timeout:90000});console.log(s.f,Date.now()-t1,JSON.stringify(v))}}catch(e){console.log('ERR',e.message.slice(0,800))}
  await b.close();srv.close()});
