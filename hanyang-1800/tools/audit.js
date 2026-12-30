// collects every collider in the city (LOD0) as world-space quads -> scratchpad/colliders.json
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');const root=path.join(__dirname,'../jongno'),out=process.env.OUT||(process.env.HANYANG_WORK||require('path').join(__dirname,'../work'));
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.css':'text/css'};
const srv=http.createServer((q,r)=>{fs.readFile(path.join(root,decodeURIComponent(q.url.split('?')[0])),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(q.url.split('?')[0])]||'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),pg=await b.newPage();pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto('http://localhost:'+srv.address().port+'/index.html');await pg.waitForFunction('window.ready',null,{timeout:90000});
 const r=await pg.evaluate(()=>{hy.S.hold=1;const c=hy.city,R=[],G=[];hy.S.hold=1;const rd=v=>Math.round(v*100)/100;
  const emit=(g,x,y,z,cs,sn,base,id,wallTest)=>{const w=(lx,lz)=>[rd(x+lx*cs+lz*sn),rd(z-lx*sn+lz*cs)];for(const b of g.col){if(b[5]<base+.65||b[4]>base+1.6)continue;R.push([id,...w(b[0],b[1]),...w(b[2],b[1]),...w(b[2],b[3]),...w(b[0],b[3])])}
   for(const s of g.segs||[]){const dx=s[2]-s[0],dz=s[3]-s[1],l=Math.hypot(dx,dz)||1,nx=-dz/l*s[4],nz=dx/l*s[4];R.push([id,...w(s[0]+nx,s[1]+nz),...w(s[2]+nx,s[3]+nz),...w(s[2]-nx,s[3]-nz),...w(s[0]-nx,s[1]-nz)])}};
  for(const o of c.objs){if(o.wall||o.near)continue;const g=o.make(0);emit(g,o.x,o.y,o.z,o.c,o.sn,o.b?.b||0,o.id);if(o.b||o.name)G.push({id:o.id,n:o.name||'',s:o.b?.s||'',x:o.x,z:o.z,r:o.r,w:o.b?.w||0,d:o.b?.d||0,l:o.b?.l||'',nb:o.b?.nb||0,nd:o.b?.nd||0,st:o.b?.st||'',rooms:o.b?.rooms?1:0})}
  const HT=c.hg.map((g,t)=>{const k=R.length;emit(g,0,0,0,1,0,0,-1-t);return R.splice(k)});
  const ring=c.ring.map(q=>[rd(q.x),rd(q.z),q.cut?1:0]),gates=Object.entries(c.gates).map(([k,g])=>[k,g.x,g.z,g.r,g.q.w,g.q.d]);return{R,G,HT,ring,gates,H:c.hd.map(h=>[rd(h[0]),rd(h[1]),h[2],h[3]])}});
 fs.writeFileSync(out+'/colliders.json',JSON.stringify(r));console.log(r.R.length,r.G.length,r.H.length);await b.close();srv.close()});
