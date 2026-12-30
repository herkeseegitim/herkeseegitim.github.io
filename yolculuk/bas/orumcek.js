/* Örümcekli başlıkların ortak motoru: şef (sef.js kuklası) tek ipiyle sayfanın adını oynar.
   Üç çekiş ve taşma, Dokuz Sekiz'in vuruşlarına oturur. Sayfa yalnız kendi sahnesini verir: ORUMCEK({ad,once,O,BIR,doku,kur}) */
window.ORUMCEK=function(def){
"use strict";
var BS=document.querySelector('.bs[data-bas='+def.ad+']'),S=window.HESEF;if(!BS||!S)return;
var T=BS.querySelector('canvas'),c=T.getContext('2d'),YOL=BS.dataset.yol==null?'/yolculuk/img/':BS.dataset.yol,
AZ=matchMedia('(prefers-reduced-motion:reduce)'),O=def.O,BIR=def.BIR,R={},W,H,D=1,g={kay:0,d:[]},kare=-1,sonTik=-1,bas0=0,acik=true,calis=0,durgun=false,
E=2.0766667/9,CEK=[1.3,1.3+4*E,1.3+8*E],TF=1.3+16*E,SURE=TF+(def.kuyruk||2.6),TAU=Math.PI*2,poz=S.poz,N=null,fare=null,SH,SV;
function k(a,b,t){t=(t-a)/(b-a);return t<0?0:t>1?1:t}
function cik(t){return 1-Math.pow(1-t,4)}
function yum(t){return t*t*(3-2*t)}
function yay(t,s,z){return t<=0?0:1-Math.exp(-(z||5)*t)*Math.cos((s||12)*t)}
function son(t,s,z){return t<=0?0:Math.exp(-z*t)*Math.sin(s*t)}
function rast(i){var x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function incelik(){var e=durgun?2.4e6:1.3e6,w;D=Math.min(2,devicePixelRatio||1);if(W*H*D*D>e)D=Math.sqrt(e/W/H);w=Math.round(W*D);if(T.width!==w||T.height!==Math.round(H*D)){T.width=w;T.height=Math.round(H*D)}g.D=D}
/* yerleşim: bilgisayarda sağa ve alta, telefonda yazının altına yaslanan bir sahne. Bilgisayar 800x690, telefon 390x440 birim */
function olc(){
  W=g.W=BS.clientWidth;H=g.H=BS.clientHeight;incelik();
  var dar=W<760,b=BS.getBoundingClientRect(),oy=BS.querySelector('.oy').getBoundingClientRect(),yz=BS.querySelector('.bs-y').getBoundingClientRect(),u,sag;
  g.yan=0;g.dar=dar;g.ust=oy.bottom-b.top;g.yaz=[yz.left-b.left,yz.top-b.top,yz.right-b.left,g.ust];
  u=g.u=dar?Math.min(1.35,W/390,(H-g.ust)/440):Math.max(.62,Math.min(1.35,Math.min(W/1440,H/690)));sag=dar?0:Math.max(0,(W-1440*u)*.22);
  g.X=function(x){return dar?W/2+(x-195)*u:W-sag-(800-x)*u};g.Y=function(y){return dar?H-(440-y)*u:H-(690-y)*u};g.P=function(x,y){return[g.X(x),g.Y(y)]};
  /* dar ekranda yazının yanında duran sahne (Müze: vitrinler ilk ekrana sığsın) */
  if(dar&&getComputedStyle(BS).getPropertyValue('--yan').trim()==='1'){u=g.u=Math.min((H-116)/440,W*.5/390);g.ust=116;g.yaz[3]=116;g.yan=1;g.X=function(x){return W+4*u-(390-x)*u}}
  g.q=(dar?.34:.53)*u;g.w=dar?4.2*u:5.6*u;
  var nav=document.querySelector('.yu nav'),L=[].map.call(document.querySelectorAll('.yu nav a'),function(a){var q=a.getBoundingClientRect();return[q.left-b.left,q.right-b.left]});
  g.navl=L.length?L[0][0]:0;g.nav=nav?Math.max(0,nav.getBoundingClientRect().bottom-b.top):0;
  g.bos=function(x){var e=x,m=1e9;for(var i=0;i<L.length;i++){var o=i<L.length-1?(L[i][1]+L[i+1][0])/2:L[i][1]+14;if(o<x-6)continue;if(Math.abs(o-x)<m){m=Math.abs(o-x);e=o}}return m<90?e:x};
  SH.olc();g.sx=g.d[0][0];g.sy=g.d[0][1];
}
/* resim: x,y dayanak; s birim boyu; px,pz dayanağın resimdeki yeri (soldan, alttan; birim) */
function res(n,x,y,s,px,pz,a,ey,kay){
  var o=O[n],i=R[n],B=BIR[n];if(!i||!o)return;var N=o[6]||4,su=o[7]||N,q=((kay==null?g.kay:kay)%N+N)%N,w=o[4],h=o[5],e=s/(o[0]/B[0]);
  if(px==null)px=B[0]/2+(B[3]||0);if(pz==null)pz=B[2]||0;
  c.save();c.translate(x,y);if(a)c.rotate(a);if(ey)c.scale(ey[0],ey[1]);c.drawImage(i,(q%su)*w,Math.floor(q/su)*h,w,h,o[2]*e-px*s,o[3]*e-(B[1]-pz)*s,w*e,h*e);c.restore();
}
var GO={};
function yuvarlak(r1,a1,a2){var o=document.createElement('canvas');o.width=o.height=128;var x=o.getContext('2d'),r=x.createRadialGradient(64,64,3,64,64,64);r.addColorStop(0,'rgba('+r1+','+a1+')');r.addColorStop(.5,'rgba('+r1+','+a2+')');r.addColorStop(1,'rgba('+r1+',0)');x.fillStyle=r;x.fillRect(0,0,128,128);return o}
function golge(x,y,w,a,renk){if(a<=0)return;renk=renk||def.golge||'116,62,0';GO[renk]=GO[renk]||yuvarlak(renk,.6,.32);c.globalAlpha=Math.min(1,a);c.drawImage(GO[renk],x-w*1.2,y-w*.26,w*2.4,w*.52);c.globalAlpha=1}
function isik(x,y,r,a,renk){if(a<=0)return;renk=renk||'255,205,70';var z='i'+renk;GO[z]=GO[z]||yuvarlak(renk,.85,.3);c.globalAlpha=Math.min(1,a);c.drawImage(GO[z],x-r,y-r,r*2,r*2);c.globalAlpha=1}
function dal(x,v){return Math.sin(x*.0123+v)*7+Math.sin(x*.031+v*1.7+1)*4+Math.sin(x*.071+v*2.3+2)*1.6}
/* desenle doldurmak her karede uzun sürüyor: bir kez boyanır, sonra resim gibi basılır */
var DK={};
function doku(n,dy){c.save();c.translate(-((g.kay*53)%97),-((g.kay*31)%61)+(dy||0));
  var z=DK[n],an=W+'/'+H+'/'+D;if(!z||z.an!==an){z=z||document.createElement('canvas');z.an=an;z.width=Math.ceil((W+100)*D);z.height=Math.ceil((H+64)*D);var x=z.getContext('2d');x.scale(D,D);x.fillStyle=R[n+'P'];x.fillRect(0,0,W+100,H+64);DK[n]=z}
  c.drawImage(z,0,0,z.width/D,z.height/D);c.restore()}
/* ikinci renk: kenarlardan yayılır, ortada buluşur. y0(x) son yüksekliği, s 0..1 */
function zemin(y0,s,n0,o){
  o=o||{};var n=Math.ceil(W/16),i,P=[],v=g.kay*.17+3,yar=W/2;
  for(i=0;i<=n;i++){var x=W*i/n,z=typeof y0==='function'?y0(x):y0,d=Math.min(x,W-x),q=yum(k(0,1,(s*(yar+520)-d)/520));P.push([x,z+(1-q)*(H-z+40)-Math.sin(q*Math.PI)*46*(1-s*.6)+dal(x,v)*(o.dal==null?.8:o.dal)])}
  c.save();c.beginPath();c.moveTo(-40,H+40);c.lineTo(-40,P[0][1]);for(i=0;i<n;i++)c.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2);c.lineTo(W+40,P[n][1]);c.lineTo(W+40,H+40);c.closePath();
  c.save();c.translate(0,-5);c.fillStyle=o.ust||'rgba(8,18,80,.24)';c.fill();c.restore();if(o.al)c.globalAlpha=o.al;c.clip();doku(n0);c.globalAlpha=1;
  c.strokeStyle=o.isik||'rgba(255,246,190,.05)';[40,32,26,20,15,10,6].forEach(function(w){c.lineWidth=w;c.stroke()});c.restore();
}
/* elle yırtılmış dilim: köşeler verilir, kenarlar oynar */
function yirtik(K,ren,ge,tur){var i,j,n=K.length,v=g.kay*1.3+(tur||0);c.beginPath();for(i=0;i<n;i++){var a=K[i],b=K[(i+1)%n],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,m=Math.max(1,Math.round(L/46));for(j=0;j<m;j++){var s=j/m,w=ge*(Math.sin(s*L*.031+v+i*2)+.6*Math.sin(s*L*.083-v*1.4+i));c.lineTo(a[0]+dx*s-dy/L*w,a[1]+dy*s+dx/L*w)}}c.closePath();if(ren){c.fillStyle=ren;c.fill()}}
function leke(x,y,r,tur,ey){var n=34,i,P=[],v=g.kay*1.3;for(i=0;i<n;i++){var a=i/n*TAU,q=r*(1+.045*Math.sin(a*5+v+tur)+.03*Math.sin(a*9-v*1.4+tur*2)+.018*Math.sin(a*17+tur));P.push([x+Math.cos(a)*q,y+Math.sin(a)*q*(ey||1)])}
  c.beginPath();c.moveTo((P[0][0]+P[n-1][0])/2,(P[0][1]+P[n-1][1])/2);for(i=0;i<n;i++){var b=P[(i+1)%n];c.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+b[0])/2,(P[i][1]+b[1])/2)}c.closePath()}
/* tek ip: hat = nokta dizisi; iplik = iki nokta arası, sarkar ya da tel gibi titrer; yayN = makaranın çevresi */
function hat(P){var i,n=P.length;function yol(){c.beginPath();c.moveTo(P[0][0],P[0][1]);for(i=1;i<n;i++)c.lineTo(P[i][0],P[i][1])}
  c.lineCap=c.lineJoin='round';yol();c.strokeStyle='#8E0F2A';c.lineWidth=g.w*1.22;c.stroke();yol();c.strokeStyle='#E8243A';c.lineWidth=g.w*.86;c.stroke();
  c.lineCap='butt';c.setLineDash([g.w*.62,g.w*.95]);yol();c.strokeStyle='#FF8C9C';c.lineWidth=g.w*.34;c.stroke();c.setLineDash([])}
function parca(a,b,sark,tit){var n=18,i,P=[],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1;for(i=0;i<=n;i++){var s=i/n,w=Math.sin(s*TAU)*tit*.45+Math.sin(s*Math.PI)*tit;P.push([a[0]+dx*s-dy/L*w,a[1]+dy*s+dx/L*w+4*s*(1-s)*sark])}return P}
function iplik(a,b,sark,tit){hat(parca(a,b,sark||0,tit||0))}
function yayN(x,y,r,a,b){var P=[],i;for(i=0;i<=14;i++)P.push([x+Math.cos(a+(b-a)*i/14)*r,y+Math.sin(a+(b-a)*i/14)*r]);return P}
function dugum(x,y,r){leke(x,y,r||g.w*1.1,3);c.fillStyle='#8E0F2A';c.fill();leke(x-g.w*.12,y-g.w*.14,(r||g.w*1.1)*.78,4);c.fillStyle='#E8243A';c.fill()}
function gergin(t){var gev=1,n,v;for(n=0;n<3;n++){v=t-CEK[n];if(v>-.12&&v<.3)gev=Math.min(gev,v<0?1-k(-.12,0,v):k(.16,.3,v))}return gev}
/* ---- şef: duruşlar. yon 1: ip sağına gider, -1: soluna ---- */
var K,kt=-1,HZ=[[120,-150],[195,-105],[215,-20],N],YZ=[['ciddi','duz'],['acik','nokta'],['tek','nokta']],CZ=[['sikik','dis'],['kapali','o'],['sikik','dis']];
function yon(i){return(SH.yon&&SH.yon[i])||1}
function P2(i,L,Rr,o){                                     /* aynalı duruş: yon -1 ise iki yan yer değiştirir */
  var y=yon(i),d=g.d[i];if(y<0){var z=L;L=Rr;Rr=z;if(o.rot)o.rot=-o.rot;if(o.x)o.x=-o.x;if(o.bak)o.bak=[-o.bak[0],o.bak[1]]}
  L=(L||S.BAS.L).slice();Rr=(Rr||S.BAS.R).slice();var kp=Math.sin(kt*2.3)*7;if(!L[3])L[3]=[78+kp,152];if(!Rr[3])Rr[3]=[112+kp,188];var p=poz(L,Rr,o);p.x=(d[0]-g.sx)/g.q+(p.x||0);p.y=((d[1]-g.sy)/g.q+(p.y||0))/.45;return p}
function uz(i){var h=SH.tut(i),d=g.d[i],y=yon(i),x=(h[0]-d[0])/g.q*y,z=(h[1]-d[1])/g.q,L=Math.hypot(x,z)||1,m=Math.min(1,232/L);return[Math.max(14,x*m),z*m]}
function hedef(t){
  var i,p,B=SH.bak||[.85,.75],f;if(SH.poz){p=SH.poz(t,P2,uz);if(p)return p}
  if(t<.18){p=P2(0,[[62,-262],[150,-232],[222,-160],N],null,{goz:'acik',agz:'o',kas:-.6,bak:[0,.9]});p.y=-(g.sy+260*g.q+40)/g.q/.45;return p}
  for(i=0;i<3;i++){var c0=CEK[i];
    if(t<c0-.2)return P2(i,HZ,[[104,-176],uz(i),[215,20],N],{goz:YZ[i][0],agz:YZ[i][1],bak:B,kas:.5,rot:6,a:-1.2});
    if(t<c0-.045)return P2(i,[[62,-262],[150,-232],[222,-160],N],[[92,-226],uz(i),[215,-60],N],{y:-26,sq:.16,goz:'acik',agz:'o',kas:-.5,bak:B,a:-1.7});
    if(t<c0+.2)return P2(i,[[205,20],[245,62],[222,108],N],[[215,-8],[96,58],[222,108],N],{x:-26,y:44,sq:-.22,rot:-15,goz:CZ[i][0],agz:CZ[i][1],kas:1,a:1});
    if(t<c0+.46&&i<2)return P2(i+1,[[238,-178],[262,-96],[245,-10],N],[[150,-200],[150,-60],[200,-60],N],{y:-30,rot:-13,goz:'acik',agz:'gul',kas:-.6,bak:[.8,.3]});
    if(i===2&&t<c0+.5)return P2(3,[[238,-178],[262,-96],[245,-10],N],[[150,-200],[150,-60],[200,-60],N],{y:-40,rot:-12,goz:'acik',agz:'o',kas:-.6,bak:[.4,.9]});
  }
  if(t<TF-2*E-.04)return P2(3,HZ,[[104,-176],uz(3),[215,20],N],{y:10,rot:4,goz:'acik',agz:'nokta',kas:.2,bak:B,a:-.9});
  if(t<TF-.06){f=t>TF-E-.04;return P2(3,[[80,-240],[150,-210],[212,-130],N],[[92,-226],uz(3),[215,-60],N],{x:f?5:-5,y:f?-34:-14,rot:f?-5:6,goz:f?'sikik':(SH.goz5||'tek'),agz:SH.agz5||'nokta',kas:.6,bak:B,sq:f?.2:.1,a:-1.5})}
  if(t<TF+.55)return P2(3,[[110,-235],[235,-130],[245,60],[120,190]],[[120,-235],[214,-120],[245,60],[120,190]],{y:-50,sq:.24,goz:'acik',agz:'bag',kas:-1,bak:[.3,.3],a:-1.5});
  if(t<TF+1.5)return P2(3,[[214,-192],[266,-92],[246,24],N],[[150,-196],[200,-86],[240,30],N],{y:-22,sq:.1,rot:-8,goz:'acik',agz:'bag',kas:-1,bak:[.8,.2],a:-1.1});
  var w=Math.floor((t-TF)/2.1)%4,b=fare||[[.8,.4],[-.35,-.75],[-.8,-.1],[.7,.7]][w];
  return P2(3,[[196,-96],[222,-20],[196,66],N],[[132,-168],[196,-62],[214,50],N],{y:-6+Math.sin(t*1.5)*9,sq:.05+Math.sin(t*1.5)*.018,rot:-4+b[0]*5,goz:'acik',agz:'bag',kas:-.9,bak:b,a:-1.15});
}
function yurut(t){
  if(kt<0||t<kt||t-kt>.6){kt=Math.max(0,t-1.6);if(t<TF+2)kt=0;K=new S.Kukla('asili');K.sifirla(hedef(kt))}
  while(kt<t-1e-6){var h=Math.min(1/240,t-kt);kt+=h;K.adim(hedef(kt),h)}
}
function dunya(p){return[g.sx+p[0]*g.q,g.sy+(p[1]+150)*g.q]}
function asama(t){return t<CEK[0]+.2?0:t<CEK[1]+.2?1:t<CEK[2]+.2?2:3}
function ciz(t){
  var i,u=g.u,v,tg=0;yurut(t);c.setTransform(D,0,0,D,0,0);c.clearRect(0,0,W,H);
  var sal=t>TF&&!SH.sakin?son(t-TF,44,7)*7*u:0;c.save();c.translate(sal,sal*.6);
  for(i=0;i<3;i++){v=t-CEK[i];if(v>0)tg=Math.exp(-v*4.2)*Math.sin(v*74)*13*u}if(t>TF)tg=Math.exp(-(t-TF)*2.6)*Math.sin(t*66)*13*u;
  var m=K.yer(),gb=dunya([m.gx,m.gy]),y=yon(asama(t)),el=dunya(K.L[y>0?5:1]),ge=dunya([m.gx-(g.dar?70*(SH.kenar||1):40*m.ca),m.gy-(g.dar?30:70)]);
  g.el=el;g.ob=dunya(K.L[y>0?1:5]);g.gb=gb;g.ge=ge;g.tg=tg;
  SH.ciz(t);
  if(t>.2&&!SH.ustsuz){var U=SH.ust?SH.ust(t):g.yan?[g.X(40),-14]:g.dar?[(SH.kenar||1)>0?-14:W+14,g.ust+26*u+(gb[1]-g.sy)*.12]:null;
    if(!U){var bo=g.navl>W*.4?Math.min(ge[0],g.navl-16*u):g.bos(ge[0]),nk=Math.max(.3,(ge[1]-g.nav*.62)/(ge[1]+14));U=[ge[0]+(bo-ge[0])/nk,-14]}
    iplik(U,ge,g.dar?24*u:0,tg*.5+(t<1?son(t-.5,20,3)*12*u:0))}
  sef(t,m,gb);if(SH.on)SH.on(t);
  c.restore();
}
function sef(t,m,gb){
  c.save();c.shadowColor='rgba('+(def.sg||'60,30,0')+',.3)';c.shadowBlur=14*D*g.u;c.shadowOffsetY=9*D*g.u;SV=SV||document.createElement('canvas');
  var w=Math.ceil((t<.5?1500:940)*g.q*D),X=SV.getContext('2d');if(SV.width!==w)SV.width=SV.height=w;else{X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,w,w)}
  X.setTransform(D*g.q,0,0,D*g.q,w/2-m.gx*g.q*D,w/2-m.gy*g.q*D);K.ciz(X,{r:S.RENK.kil,im:R.sef,p:hedef(t),t:t,don:1,el:0});var sw=w/D;c.drawImage(SV,gb[0]-sw/2,gb[1]-sw/2,sw,sw);c.restore();
}
/* ---- ses: yalnız istenirse ---- */
var AC=null,SB=[],CAL=[],sesli=false,sesB=document.querySelector('.ses');
function sus(){CAL.forEach(function(s){try{s.stop()}catch(e){}});CAL=[]}
function cal(){sus();if(!sesli||!AC||SB.length<4)return;var n=AC.currentTime+.02;[CEK[0],CEK[1],CEK[2],TF].forEach(function(z,i){var s=AC.createBufferSource(),v=AC.createGain();s.buffer=SB[i];v.gain.value=1;s.connect(v);v.connect(AC.destination);s.start(n+z);CAL.push(s)})}
function sesAc(){
  sesli=!sesli;sesB.setAttribute('aria-pressed',sesli);var ad=sesB.getAttribute(sesli?'data-k':'data-a');sesB.setAttribute('aria-label',ad);sesB.title=ad;
  if(!sesli){sus();return}
  try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume()}catch(e){return}
  (SB.length===4?Promise.resolve():Promise.all([1,2,3,4].map(function(n){return fetch(YOL+def.ses+n+'.mp3').then(function(r){return r.arrayBuffer()}).then(function(b){return new Promise(function(o,h){AC.decodeAudioData(b,o,h)})})})).then(function(b){SB=b})).then(function(){if(sesli)bastan()}).catch(function(){sesli=false;sesB.setAttribute('aria-pressed',false)});
}
if(sesB&&def.ses){sesB.hidden=false;sesB.addEventListener('click',sesAc)}
/* ---- akış ---- */
function tik(ms){
  calis=0;if(!acik)return;if(!bas0){bas0=ms;cal()}var t=(ms-bas0)/1000,b=Math.floor(ms/100);g.t=t;
  if(AZ.matches){if(!durgun){durgun=true;incelik()}g.kay=0;fare=null;kt=-1;ciz(TF+60);return}
  if((t>=SURE)!==durgun){durgun=!durgun;incelik();sonTik=-1}
  if(b!==sonTik){sonTik=b;kare=(kare+1)%4;g.kay=kare;ciz(t)}else if(t<SURE)ciz(t);
  iste();
}
function iste(){if(!calis&&acik)calis=requestAnimationFrame(tik)}
function bastan(){bas0=0;kare=-1;kt=-1;acik=true;fare=null;iste()}
function kur(){olc();kt=-1;g.kay=0;iste()}
var M={c:c,g:g,k:k,cik:cik,yum:yum,yay:yay,son:son,rast:rast,res:res,golge:golge,isik:isik,dal:dal,doku:doku,zemin:zemin,yirtik:yirtik,leke:leke,hat:hat,iplik:iplik,parca:parca,yayN:yayN,dugum:dugum,gergin:gergin,E:E,CEK:CEK,TF:TF,TAU:TAU,R:R,O:O,BIR:BIR,dil:document.documentElement.lang};
SH=def.kur(M);
Promise.all(Object.keys(O).map(function(n){return[n,(def.ek&&def.ek[n])||def.once+n]}).concat(def.doku.map(function(n){return[n,(def.ek&&def.ek[n])||def.once+n]})).concat([['sef','sefp-kil']]).map(function(n){return new Promise(function(ok){var i=new Image;i.onload=function(){(i.decode?i.decode().catch(function(){}):Promise.resolve()).then(function(){return window.createImageBitmap&&n[0]!=='sef'?createImageBitmap(i).catch(function(){return i}):i}).then(function(b){R[n[0]]=b;c.drawImage(b,0,0,b.width,b.height,0,0,2,2);ok()})};i.onerror=function(){ok()};i.src=YOL+n[1]+'.webp'})}).concat(document.fonts?document.fonts.ready:0)).then(function(){
  def.doku.forEach(function(n){if(!R[n])return;R[n+'P']=c.createPattern(R[n],'repeat');R[n+'P'].setTransform&&R[n+'P'].setTransform(new DOMMatrix().scale(790/R[n].width))});
  kur();BS.classList.add('hz');
  var z;addEventListener('resize',function(){clearTimeout(z);z=setTimeout(function(){if(BS.clientWidth!==W||BS.clientHeight!==H){kur();if(AZ.matches)bastan()}},120)});
  new IntersectionObserver(function(e){acik=e[0].isIntersecting;if(acik)iste();else sus()}).observe(BS);
  AZ.addEventListener&&AZ.addEventListener('change',bastan);
  T.addEventListener('click',bastan);
  BS.addEventListener('pointermove',function(e){if(g.t>SURE&&e.pointerType==='mouse'){var b=T.getBoundingClientRect(),x=e.clientX-b.left-g.d[3][0],y=e.clientY-b.top-g.d[3][1],L=Math.max(120,Math.hypot(x,y));fare=[x/L*yon(3),y/L]}});
  BS.addEventListener('pointerleave',function(){fare=null});
});
window.BASLIK={bastan:bastan,ciz:function(t){acik=false;durgun=t>=SURE;incelik();g.kay=Math.floor(t*10)%4;kt=-1;ciz(t)},g:g,TF:TF,CEK:CEK,SURE:SURE};
};
