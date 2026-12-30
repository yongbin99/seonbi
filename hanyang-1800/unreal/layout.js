// Runs in the open page (check/k.sh): places of the buildings, bridges and trees along Jongno, from the upper rice shops to the Cheolmul bridge and south to the stream, and heights of the ground, for unreal/export.py
(async()=>{hy.S.hold=1;for(const a of[hy.jong,hy.gae])if(!a.ready)await hy.fetchArea(a);const J=hy.jong,G=hy.gae,H=hy.reb.hou,
// everything within R metres of the street between A and B
A=-10,B=335,Z=20,R=335,inn=(x,z,e=0)=>Math.hypot(x-Math.min(B,Math.max(A,x)),z-Z)<R+e;
const o={note:'x east, y up, z south, metres; r = turn about y; m = -1: mirrored in x',region:[A,B,Z,R],sites:J.sites.map(s=>[s.nn,+s.x.toFixed(3),+s.y.toFixed(3),+s.z.toFixed(3),+s.r.toFixed(5)]),stream:[],houses:[],plants:[],roads:[],ground:[]};
for(const s of G.sites)if(inn(s.x,s.z,8)&&s.x<560)o.stream.push([s.nn,+s.x.toFixed(3),+s.y.toFixed(3),+s.z.toFixed(3),+s.r.toFixed(5)]);
for(const h of hy.D.houses){if(h[0]>5e4||J.sites.some(s=>s.rad>4&&Math.hypot(s.x-h[0],s.z-h[1])<1)||!inn(h[0],h[1]))continue;const s=H.st(h);o.houses.push([H.kof(h),+h[0].toFixed(2),+s.y.toFixed(3),+h[1].toFixed(2),+h[2].toFixed(4),s.m])}
for(const c of hy.flora.pc.values())for(let q=0;q<c.length;q+=7)if(inn(c[q],c[q+2]))o.plants.push([c[q+4],+c[q].toFixed(1),c[q+1]==null?null:+c[q+1].toFixed(2),+c[q+2].toFixed(1),+c[q+3].toFixed(2),+c[q+6].toFixed(2)]);
for(const r of hy.D.W.roads){const p=r.p;let k=0;for(let i=0;i<p.length;i+=2)if(inn(p[i],p[i+1],60))k=1;if(k)o.roads.push([r.w,p.map(v=>+v.toFixed(1))])}
// heights in cm: a square of 2 m steps round the street, a coarse one out to the mountains
for(const[x0,z0,nx,nz,d]of[[-370,-340,551,361,2],[-6000,-6000,241,241,50]]){const y=[];for(let j=0;j<nz;j++)for(let i=0;i<nx;i++)y.push(Math.round(terr(x0+i*d,z0+j*d)*100));o.ground.push({x0,z0,nx,nz,d,y})}
return o})()
