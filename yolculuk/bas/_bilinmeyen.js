/* Bilinmeyen başlığı: örümcek şef tek ipiyle iç içe kutuları açar. Kutular küçülür, en ufağından gökyüzü taşar.
   Örümcek sef.js'teki kukladır. Üç çekiş ve taşma, Dokuz Sekiz'in vuruşlarına oturur. */
(function(){
"use strict";
var OLCU={"kutu1":[612,612,104,193,392,378,4],"kutu2":[396,396,67,124,254,246,4],"kutu3":[288,288,49,90,185,179,4],"kutu4":[180,180,30,56,116,112,4],"kapak1":[612,612,90,356,424,223,4],"kapak2":[396,396,58,230,275,145,4],"kapak3":[288,288,42,167,200,106,4],"kapak4":[180,180,26,104,126,67,4],"ay":[432,432,49,29,282,377,4],"gez":[356,277,33,52,287,171,4],"sar":[316,316,42,38,232,244,4],"yil1":[194,194,32,22,132,140,4],"yil2":[194,194,32,22,132,140,4],"yil3":[194,194,32,22,132,140,4]},BIR={"kutu1":[20,20],"kutu2":[20,20],"kutu3":[20,20],"kutu4":[20,20],"kapak1":[20,20],"kapak2":[20,20],"kapak3":[20,20],"kapak4":[20,20],"ay":[20,20],"gez":[18,14],"sar":[16,16],"yil1":[12,12],"yil2":[12,12],"yil3":[12,12]};
var BS=document.querySelector('.bs[data-bas=bilinmeyen]'),S=window.HESEF;if(!BS||!S)return;
var T=BS.querySelector('canvas'),c=T.getContext('2d'),YOL=BS.dataset.yol==null?'/yolculuk/img/':BS.dataset.yol,
AZ=matchMedia('(prefers-reduced-motion:reduce)'),O=OLCU,R={},W,H,D=1,g={kay:0},kare=-1,sonTik=-1,bas0=0,acik=true,calis=0,durgun=false,
E=2.0766667/9,CEK=[1.3,1.3+4*E,1.3+8*E],TF=1.3+16*E,SURE=TF+2.6,TAU=Math.PI*2,poz=S.poz,N=null,
Q={},fare=null;
function k(a,b,t){t=(t-a)/(b-a);return t<0?0:t>1?1:t}
function cik(t){return 1-Math.pow(1-t,4)}
function yum(t){return t*t*(3-2*t)}
function yay(t,s,z){return t<=0?0:1-Math.exp(-(z||5)*t)*Math.cos((s||12)*t)}
function son(t,s,z){return t<=0?0:Math.exp(-z*t)*Math.sin(s*t)}
function rast(i){var x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function incelik(){var e=durgun?2.4e6:1.3e6,w;D=Math.min(2,devicePixelRatio||1);if(W*H*D*D>e)D=Math.sqrt(e/W/H);w=Math.round(W*D);if(T.width!==w||T.height!==Math.round(H*D)){T.width=w;T.height=Math.round(H*D)}}

/* ---- yerleşim ---- */
function olc(){
  W=BS.clientWidth;H=BS.clientHeight;incelik();
  var dar=W<760,b=BS.getBoundingClientRect(),oy=BS.querySelector('.oy').getBoundingClientRect(),yz=BS.querySelector('.bs-y').getBoundingClientRect(),
      u=dar?Math.min(1.35,Math.min(W/390,(H-(oy.bottom-b.top))/440)):Math.max(.62,Math.min(1.3,Math.min(W/1440,H/690)));
  g.dar=dar;g.u=u;g.ust=oy.bottom-b.top;g.yaz={x0:yz.left-b.left-14,x1:yz.right-b.left,y0:yz.top-b.top-10,y1:g.ust+14};
  g.tab=dar?H-52*u:H-74*u;g.zem=dar?H-104*u:H-138*u;
  g.b=(dar?[9.6,6.2,4,2.5]:[18,11.6,7.4,4.2]).map(function(v){return v*u});
  g.x=dar?[W-68*u,W-176*u,W-247*u,W-296*u]:[W-162*u,W-376*u,W-520*u,W-628*u];
  if(!dar)for(var i=1;i<4;i++)g.x[i]=W-(W-g.x[i])*Math.min(1.12,W/1440/u);
  g.k=g.b.map(function(s,i){return g.tab-9.2*s});                     /* kutuların ağzı */
  g.h=dar?[g.k[0]-128*u,g.k[1]-104*u,g.k[2]-86*u]:[g.k[0]-196*u,g.k[1]-150*u,g.k[2]-118*u];   /* asılı kapağın halkası */
  g.A=dar?[W+12,g.h[0]-34*u]:[W+12,g.h[0]-52*u];
  g.q=(dar?.37:.53)*u;
  /* şefin durakları: her kutunun solunda ve üstünde, sonunda en ufağın tepesinde */
  g.d=dar?[[g.x[0]-74*u,g.k[0]-62*u],[g.x[1]-62*u,g.k[1]-66*u],[g.x[2]-48*u,g.k[2]-76*u],[g.x[3]+2*u,g.k[3]-118*u]]
        :[[g.x[0]-124*u,g.k[0]-92*u],[g.x[1]-104*u,g.k[1]-96*u],[g.x[2]-84*u,g.k[2]-104*u],[g.x[3]+2*u,g.k[3]-186*u]];
  g.sx=g.d[0][0];g.sy=g.d[0][1];g.w=dar?4.2*u:5.6*u;
  /* gök: büyükler yazının altındaki boşluğa, ufaklar her yere; yazının üstüne yalnız toz düşer */
  var nav=document.querySelector('.yu nav'),navA=nav?nav.getBoundingClientRect().bottom-b.top:0;
  var B=dar?[['gez',W-26*u,g.ust+92*u,12.4,.16,0],['ay',W-176*u,g.ust+150*u,6.6,-.2,1],['sar',W-34*u,g.h[0]+90*u,0,.3,2]]
           :[['gez',W*.085,H-34*u,23,-.12,0],['ay',W*.335,H-128*u,14.5,.12,1],['sar',W*.775,H*.21,7,.2,2]];
  g.gok=B.filter(function(o){return o[3]}).map(function(o){return{n:o[0],x:o[1],y:o[2],s:o[3]*u,a:o[4],g:o[5]}});
  var Y=dar?[[.09,g.h[0]-16*u,2.6,3],[.53,H-26*u,2.2,1],[.93,g.k[0]-30*u,2.4,2],[.36,g.ust+44*u,2.2,1],[.5,g.ust+78*u,1.7,3]]
           :[[.045,H-222*u,5,1],[.225,H-214*u,4.2,3],[.235,H-58*u,3.4,2],[.41,H-60*u,4.8,1],[.505,H-54*u,3.2,3],[.6,Math.max(96*u+20,navA+44*u),3.6,2],[.725,g.h[1]-88*u,5.2,1],[.975,g.k[0]-60*u,4.4,1],[.655,H-150*u,3.4,2],[.05,H-40*u,3,2]];
  Y.forEach(function(o,i){g.gok.push({n:'yil'+o[3],x:o[0]*W,y:o[1],s:o[2]*u*1.35,a:rast(i)*.8-.4,g:i%7})});
  g.toz=[];for(i=0;i<(dar?70:150);i++){var x=rast(i+7)*W,y=rast(i+91)*H,r=(1+rast(i+31)*2.6)*Math.max(.8,u),ic=x>g.yaz.x0&&x<g.yaz.x1&&y>g.yaz.y0&&y<g.yaz.y1;if(ic||y<navA+12)continue;
    g.toz.push({x:x,y:y,r:r,r2:['#F7F3EA','#FFD02E','#FF9FB9','#19B8C4'][Math.floor(rast(i+55)*4)],g:rast(i+3)})}
  var m0=[g.x[3],g.k[3]];g.sm=dar?[m0,[m0[0]-4*u,m0[1]-120*u],[W*.5,g.ust+150*u],[W+70*u,g.ust+70*u]]:[m0,[m0[0]-34*u,m0[1]-250*u],[W*.36,H-104*u],[-90*u,H-96*u]];g.sg=dar?66*u:98*u;g.s1=[g.sm[1][0]-m0[0],g.sm[1][1]-m0[1]];
  g.yol=[];for(i=0;i<(dar?150:300);i++){var q=rast(i+301),rr=rast(i+407);g.yol.push({s:rast(i+203),o:(q+rast(i+511)-1)*1.05,r:(1.1+rr*rr*rr*5.4)*Math.max(.8,u),r2:['#F7F3EA','#FFD02E','#F7F3EA','#FF9FB9','#19B8C4'][Math.floor(rast(i+617)*5)],h:.010+rast(i+719)*.012})}
  Q={};var N2=[].map.call(document.querySelectorAll('.yu nav a'),function(a){var q=a.getBoundingClientRect();return[q.left-b.left,q.right-b.left]});
  g.bos=function(x){var e=x,m=1e9;for(var i=0;i<N2.length-1;i++){var o=(N2[i][1]+N2[i+1][0])/2;if(Math.abs(o-x)<m){m=Math.abs(o-x);e=o}}return e};
}
/* ---- çizim yardımcıları ---- */
function res(n,x,y,s,px,pz,a,ey){                /* x,y dayanak; s birim boyu; px,pz dayanağın resimdeki birimi */
  var o=O[n],i=R[n],B=BIR[n];if(!i)return;var q=g.kay%o[6],w=o[4],h=o[5],e=s/(o[0]/B[0]);
  c.save();c.translate(x,y);if(a)c.rotate(a);if(ey)c.scale(ey[0],ey[1]);
  c.drawImage(i,q*w,0,w,h,o[2]*e-px*s,o[3]*e-(B[1]-pz)*s,w*e,h*e);c.restore();
}
var GO,IS;
function smy(s){var p=g.sm,q=1-s,a=q*q*q,b=3*q*q*s,d=3*q*s*s,e=s*s*s,x=a*p[0][0]+b*p[1][0]+d*p[2][0]+e*p[3][0],y=a*p[0][1]+b*p[1][1]+d*p[2][1]+e*p[3][1],
  dx=3*(q*q*(p[1][0]-p[0][0])+2*q*s*(p[2][0]-p[1][0])+s*s*(p[3][0]-p[2][0])),dy=3*(q*q*(p[1][1]-p[0][1])+2*q*s*(p[2][1]-p[1][1])+s*s*(p[3][1]-p[2][1])),L=Math.hypot(dx,dy)||1;return[x,y,-dy/L,dx/L]}
function smg(s){return g.sg*(.05+.95*Math.pow(s,.8))}
function serit(s1,k0,ren,tur,kay){                        /* yolun bir katı: kenarları elle yırtılmış */
  var n=26,i,A=[],B=[],v=g.kay*1.1+tur*3;for(i=0;i<=n;i++){var s=s1*Math.pow(i/n,1.6),p=smy(s),w=smg(s)*k0*(i===n?.5:1),a=w*(1+.13*Math.sin(s*31+v)+.07*Math.sin(s*67-v*1.4)),b=w*(1+.13*Math.sin(s*27-v+2)+.07*Math.sin(s*59+v)),o=kay*smg(s);A.push([p[0]+p[2]*(a+o),p[1]+p[3]*(a+o)]);B.push([p[0]-p[2]*(b-o),p[1]-p[3]*(b-o)])}
  A=A.concat(B.reverse());c.beginPath();for(i=0;i<A.length;i++){var z=A[(i+1)%A.length];c.quadraticCurveTo(A[i][0],A[i][1],(A[i][0]+z[0])/2,(A[i][1]+z[1])/2)}c.closePath();c.fillStyle=ren;c.fill()}
function samanyolu(gt,t){
  var s1=1-Math.pow(1-k(.1,1.15,gt),2.2);if(s1<=.01)return;
  serit(s1,1,'#1C2A74',1,0);serit(s1*.985,.68,'#1746C6',2,.06);serit(s1*.96,.36,'#2B62E0',3,-.1);serit(s1*.93,.12,'#19B8C4',4,.34);serit(s1*.9,.07,'#FF9FB9',5,-.46);
  g.yol.forEach(function(o,i){var s=(o.s+t*o.h)%1;if(s>s1)return;var p=smy(s),w=smg(s)*o.o,al=Math.min(1,s*14,(1-s)*8)*(.74+.26*Math.sin(t*2.2+i*1.7));if(al<=0)return;c.globalAlpha=al;c.fillStyle=o.r2;c.beginPath();c.arc(p[0]+p[2]*w,p[1]+p[3]*w,o.r*(.55+.6*s),0,TAU);c.fill()});c.globalAlpha=1}
function isinlar(x,y,r,a,t,yk){                          /* hamur ışınlar: kutunun ağzından yukarı açılan yırtık dilimler */
  if(a<=0||r<2)return;var i,n=9,v=g.kay*.9;c.save();c.translate(x,y);c.globalAlpha=a;for(i=0;i<n;i++){var o=(i-(n-1)/2)/((n-1)/2)*1.32+(yk||0)+Math.sin(v+i*2.1)*.02,L=r*(i%2?.74:1)*(.92+.08*Math.sin(t*9+i*2.7)),g0=(i%2?.058:.085);c.save();c.rotate(o);c.beginPath();c.moveTo(-r*.03,0);c.lineTo(-L*g0*(1.1+.1*Math.sin(v+i)),-L*.97);c.quadraticCurveTo(-L*g0*.2,-L*(1.03+.02*Math.sin(v*2+i)),L*g0*(1.05+.1*Math.cos(v+i)),-L*.955);c.lineTo(r*.03,0);c.closePath();c.fillStyle=i%2?'#F7F3EA':'#FFD02E';c.fill();c.restore()}c.restore()}
function yuvarlak(r1,a1,a2){var o=document.createElement('canvas');o.width=o.height=128;var x=o.getContext('2d'),r=x.createRadialGradient(64,64,3,64,64,64);r.addColorStop(0,'rgba('+r1+','+a1+')');r.addColorStop(.5,'rgba('+r1+','+a2+')');r.addColorStop(1,'rgba('+r1+',0)');x.fillStyle=r;x.fillRect(0,0,128,128);return o}
function golge(x,y,w,a){if(a<=0)return;GO=GO||yuvarlak('6,14,70',.62,.32);c.globalAlpha=a;c.drawImage(GO,x-w*1.2,y-w*.26,w*2.4,w*.52);c.globalAlpha=1}
function isik(x,y,r,a){if(a<=0)return;IS=IS||yuvarlak('255,205,70',.85,.3);c.globalAlpha=Math.min(1,a);c.drawImage(IS,x-r,y-r,r*2,r*2);c.globalAlpha=1}
function dal(x,v){return Math.sin(x*.0123+v)*7+Math.sin(x*.031+v*1.7+1)*4+Math.sin(x*.071+v*2.3+2)*1.6}
function doku(n){c.save();c.translate(-((g.kay*53)%97),-((g.kay*31)%61));/* desenle doldurmak her karede 50 ms sürüyordu: bir kez boyanır, sonra resim gibi basılır */
  var z=DK[n],an=W+'/'+H+'/'+D;if(!z||z.an!==an){z=z||document.createElement('canvas');z.an=an;z.width=Math.ceil((W+100)*D);z.height=Math.ceil((H+64)*D);var x=z.getContext('2d');x.scale(D,D);x.fillStyle=R[n+'P'];x.fillRect(0,0,W+100,H+64);DK[n]=z}
  c.drawImage(z,0,0,z.width/D,z.height/D);c.restore()}
var DK={};
function zemin(s){
  var n=Math.ceil(W/16),i,P=[],v=g.kay*.17+3;for(i=0;i<=n;i++){var x=W*i/n;P.push([x,g.zem+(1-s)*(H-g.zem+60)+dal(x,v)*.8-Math.sin(x/W*Math.PI)*8])}
  c.save();c.beginPath();c.moveTo(-40,H+40);c.lineTo(-40,P[0][1]);for(i=0;i<n;i++)c.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2);c.lineTo(W+40,P[n][1]);c.lineTo(W+40,H+40);c.closePath();
  c.save();c.translate(0,-5);c.fillStyle='rgba(150,90,0,.22)';c.fill();c.restore();c.clip();doku('kobalt');c.strokeStyle='rgba(150,185,255,.05)';[40,32,26,20,15,10,6].forEach(function(w){c.lineWidth=w;c.stroke()});c.restore();
}
function leke(x,y,r,tur){var n=34,i,P=[],v=g.kay*1.3;for(i=0;i<n;i++){var a=i/n*TAU,q=r*(1+.045*Math.sin(a*5+v+tur)+.03*Math.sin(a*9-v*1.4+tur*2)+.018*Math.sin(a*17+tur));P.push([x+Math.cos(a)*q,y+Math.sin(a)*q])}
  c.beginPath();c.moveTo((P[0][0]+P[n-1][0])/2,(P[0][1]+P[n-1][1])/2);for(i=0;i<n;i++){var b=P[(i+1)%n];c.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+b[0])/2,(P[i][1]+b[1])/2)}c.closePath()}
/* ipin bir parçası: gergin ya da sarkık; çekilince tel gibi titrer */
function iplik(a,b,sark,tit,f){
  var n=18,i,P=[],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;
  for(i=0;i<=n;i++){var s=i/n,y=4*s*(1-s)*sark,w=Math.sin(s*Math.PI*2)*tit*.45+Math.sin(s*Math.PI)*tit;P.push([a[0]+dx*s+nx*w,a[1]+dy*s+ny*w+y])}
  function yol(){c.beginPath();c.moveTo(P[0][0],P[0][1]);for(i=1;i<=n;i++)c.lineTo(P[i][0],P[i][1])}
  c.lineCap=c.lineJoin='round';yol();c.strokeStyle='#8E0F2A';c.lineWidth=g.w*1.22;c.stroke();yol();c.strokeStyle='#E8243A';c.lineWidth=g.w*.86;c.stroke();
  c.lineCap='butt';c.setLineDash([g.w*.62,g.w*.95]);c.lineDashOffset=-(f||0);yol();c.strokeStyle='#FF8C9C';c.lineWidth=g.w*.34;c.stroke();c.setLineDash([]);
}
/* ---- şef ---- */
var K,kt=-1,HZ=[[120,-150],[195,-105],[215,-20],N];
function durak(i,p){var d=g.d[i];p.x=(d[0]-g.sx)/g.q+(p.x||0);p.y=((d[1]-g.sy)/g.q+(p.y||0))/.45;return p}
function uz(i,dy){var d=g.d[i],x=(g.x[i]-d[0])/g.q,y=(g.k[i]-4.9*g.b[i]-d[1])/g.q+(dy||0),L=Math.hypot(x,y),m=Math.min(1,232/L);return[x*m,y*m]}
var YZ=[['ciddi','duz'],['acik','nokta'],['tek','nokta']],CZ=[['sikik','dis'],['kapali','o'],['sikik','dis']],TV=[];
function hedef(t){
  var i,p;
  if(t<.18){p=poz([[62,-262],[150,-232],[222,-160],N],null,{goz:'acik',agz:'o',kas:-.6,bak:[0,.9]});durak(0,p);p.y=-(g.sy+260*g.q+40)/g.q/.45;return p}
  for(i=0;i<3;i++){var c0=CEK[i];
    if(t<c0-.2)return durak(i,poz(HZ,[[104,-176],uz(i),[215,20],N],{goz:YZ[i][0],agz:YZ[i][1],bak:[.85,.75],kas:.5,rot:6,a:-1.2}));
    if(t<c0-.045)return durak(i,poz([[62,-262],[150,-232],[222,-160],N],[[92,-226],uz(i),[215,-60],N],{y:-26,sq:.16,goz:'acik',agz:'o',kas:-.5,bak:[.8,.8],a:-1.7}));
    if(t<c0+.2)return durak(i,poz([[205,20],[245,62],[222,108],N],[[215,-8],[96,58],[222,108],N],{x:-26,y:44,sq:-.22,rot:-15,goz:CZ[i][0],agz:CZ[i][1],kas:1,a:1}));
    if(t<c0+.46&&i<2)return durak(i+1,poz([[238,-178],[262,-96],[245,-10],N],[[150,-200],[150,-60],[200,-60],N],{y:-30,rot:-13,goz:'acik',agz:'gul',kas:-.6,bak:[.8,.3]}));
    if(i===2&&t<c0+.5)return durak(3,poz([[238,-178],[262,-96],[245,-10],N],[[150,-200],[150,-60],[200,-60],N],{y:-40,rot:-12,goz:'acik',agz:'o',kas:-.6,bak:[.4,.9]}));
  }
  var e4=[128,Math.min(150,(g.k[3]-4.9*g.b[3]-g.d[3][1])/g.q)];
  if(t<TF-2*E-.04)return durak(3,poz([[150,-60],[128,40],[160,110],N],[[176,-120],e4,[190,70],N],{y:26,rot:4,goz:'acik',agz:'nokta',kas:.2,bak:[.1,1],sq:-.06,a:-.9}));
  if(t<TF-.06){var z=t>TF-E-.04;return durak(3,poz([[118,-20],[96,70],[130,130],N],[[176,-150],[126,e4[1]-22],[150,90],N],{x:z?5:-5,y:z?40:34,rot:z?-5:6,goz:z?'sikik':'tek',agz:'nokta',kas:.6,bak:[.1,1],sq:z?-.16:-.1,a:-1.1}))}
  if(t<TF+.55)return durak(3,poz([[110,-235],[235,-130],[245,60],[120,190]],[[120,-235],[214,-120],[245,60],[120,190]],{y:-70,sq:.24,goz:'acik',agz:'bag',kas:-1,bak:[-.1,.5],a:-1.5}));
  if(t<TF+1.5)return durak(3,poz([[214,-192],[266,-92],[246,24],N],[[150,-196],[200,-86],[240,30],N],{y:-22,sq:.1,rot:-8,goz:'acik',agz:'bag',kas:-1,bak:[-.9,.1],a:-1.1}));
  var w=Math.floor((t-TF)/2.1)%4,b=fare||[[-.8,.5],[-.35,-.75],[.8,-.1],[-.9,.05]][w];
  return durak(3,poz([[196,-96],[222,-20],[196,66],N],[[132,-168],[196,-62],[214,50],N],{y:-6+Math.sin(t*1.5)*9,sq:.05+Math.sin(t*1.5)*.018,rot:-4+b[0]*5,goz:'acik',agz:'bag',kas:-.9,bak:b,a:-1.15}));
}
function yurut(t){
  if(kt<0||t<kt||t-kt>.6){kt=Math.max(0,t-1.6);if(t<TF+2)kt=0;K=new S.Kukla('asili');K.sifirla(hedef(kt))}
  while(kt<t-1e-6){var h=Math.min(1/240,t-kt);kt+=h;K.adim(hedef(kt),h)}
}
function dunya(p){return[g.sx+p[0]*g.q,g.sy+(p[1]+150)*g.q]}
/* ---- kutular ---- */
function kutuYeri(i,t){                                /* kutunun tabanı, ezilmesi */
  var b=g.b[i],u=g.u,x=g.x[i],y=g.tab,a=0,e=1,ucar=0;
  if(i===0){var q=k(.02,.42,t);y-=(1-q*q)*(H*.9);e=1-.2*Math.max(0,Math.exp(-(t-.42)*7)*Math.cos((t-.42)*22))*(t>.42?1:0)}
  else{var s=k(CEK[i-1]+.05,CEK[i-1]+.7,t);if(s<=0)return null;
    var x0=g.x[i-1],y0=g.tab-g.b[i-1]*.7,tepe=g.k[i-1]-(g.dar?46:86)*u-9*b*.2,s1=.42;
    if(s<s1){var m=1-Math.pow(1-s/s1,2);y=y0+(tepe-y0)*m;x=x0-(x0-g.x[i])*.1*s/s1*s/s1;ucar=1}else{var n=(s-s1)/(1-s1);y=tepe+(g.tab-tepe)*n*n;x=x0-(x0-g.x[i])*(.1+.9*(1-Math.pow(1-n,1.35)));ucar=2}
    a=-.9*Math.sin(s*Math.PI)*(s<s1?.25:1)*(1-s*.3);if(s>=1){ucar=0;a=0}
    var v=t-CEK[i-1]-.7;if(v>0)e=1-.24*Math.exp(-v*8)*Math.cos(v*25)}
  var c1=t-CEK[i];if(i<3&&c1>0)e*=1-.13*son(c1,26,9);                    /* kapağı giderken gövde tepki verir */
  if(i===3||t>TF-2*E){var tt=k(TF-2*E,TF,t);if(t<TF&&i===3)a+=Math.sin(t*70)*.05*(tt+.12)*(t>CEK[2]+.75?1:0)}
  if(t>TF){                                                               /* yer kalmadı: hepsi yüzer */
    var f=t-TF-.04-i*.05,z=1-Math.exp(-Math.max(0,f)*2.1),yk=[20,38,30,56][i]*u*(g.dar?.62:1);
    y-=yk*z+Math.sin(t*.9+i*1.9)*5*u*z+(i===3?0:22*u*son(f,7,2.6));a+=([.035,-.075,.1,-.14][i]+Math.sin(t*.7+i*2.3)*.022)*z;
    if(i===3&&f>0)e*=1-.3*Math.exp(-f*7)*Math.cos(f*24)}
  return{x:x,y:y,a:a,e:e,u:ucar,yer:g.tab-y}
}
function halka(i,t,ky){                                /* kapağın halkası */
  var b=g.b[i],x=ky.x,y=ky.y-9.2*b*ky.e-4.9*b,a=ky.a,s,c0=i<3?CEK[i]:TF;
  if(t<c0){var h=k(c0-.2,c0,t);y-=h*b*.35;return[x+(i===3&&t>TF-2*E?Math.sin(t*60)*b*.3:0),y,a+Math.sin(t*50)*.03*h]}
  if(i<3){s=t-c0;var hy=g.h[i],q=yay(s,11.5,4.6);y=(g.k[i]-4.9*b)+(hy-(g.k[i]-4.9*b))*q;x=g.x[i]+son(s,7,1.7)*9*g.u;a=son(s,9.5,1.5)*.42+Math.sin(t*1.1+i)*.03;
    if(t>TF){y-=son(t-TF,8,2.2)*20*g.u;a+=son(t-TF-.08*i,8,1.5)*.3}y+=Math.sin(t*1.3+i*1.4)*2.4*g.u;return[x,y,a]}
  return null;
}
/* göğün önü geçtikçe yazı renk değiştirir: beyaz ikizi, taşan daireyle birlikte açılır */
var IK=null,UST=document.querySelector('.yu');
function yaziCevir(t,mx,my,r,ff){
  var y=BS.querySelector('.bs-y'),b=g.yaz,uz=Math.max(Math.hypot(mx-b.x0,my-b.y0),Math.hypot(mx-b.x0,my-b.y1),Math.hypot(mx-b.x1,my-b.y0)),tam=ff>=1||r*.8>uz+20;
  BS.classList.toggle('gok',tam);if(UST){UST.classList.toggle('gok-u',ff>=1||r*.8>Math.hypot(mx-40,my-34));
    if(!g.ub)g.ub=[].map.call(UST.querySelectorAll('a,button'),function(e){var q=e.getBoundingClientRect(),o=BS.getBoundingClientRect();return[e,q.left+q.width/2-o.left,q.top+q.height/2-o.top]});
    g.ub.forEach(function(q){q[0].classList.toggle('gk',ff>=1||r*.8>Math.hypot(mx-q[1],my-q[2]))})}
  if(ff>0&&!tam){if(!IK){IK=y.cloneNode(true);IK.className='bs-y bs-ik';IK.setAttribute('aria-hidden','true');IK.inert=true;var h=IK.querySelector('h1'),e=document.createElement('div');e.className='h1';e.textContent=h.textContent;h.replaceWith(e);y.after(IK)}
    IK.hidden=false;IK.style.clipPath='circle('+Math.max(0,r*.86).toFixed(1)+'px at '+(mx-y.offsetLeft).toFixed(1)+'px '+(my-y.offsetTop).toFixed(1)+'px)'}
  else if(IK)IK.hidden=true;
}
function ciz(t){
  var i,u=g.u,Y=[],L=[],v,HL=[];yurut(t);
  
  c.setTransform(D,0,0,D,0,0);c.clearRect(0,0,W,H);
  var sal=t>TF?son(t-TF,44,7)*7*u:0;c.save();c.translate(sal,sal*.6);
  for(i=0;i<4;i++)Y[i]=kutuYeri(i,t);
  var kb=Y[3]||{x:g.x[3],y:g.tab,a:0,e:1},mx=g.x[3],my=g.k[3],far=Math.max(Math.hypot(mx,my),Math.hypot(W-mx,my),Math.hypot(mx,H-my),Math.hypot(W-mx,H-my))*1.12+90,
      ff=t>TF?1-Math.pow(1-k(TF,TF+.95,t),2.6):0,r=ff*far;
  if(ff<1)zemin(1);
  yaziCevir(t,mx,my,r,ff);
  if(ff<1)for(i=0;i<4;i++)if(Y[i])golge(Y[i].x+Y[i].yer*.12,g.tab+g.b[i]*.1,g.b[i]*6.4*(1-Math.min(.5,Y[i].yer/(H*.7))),(1-Math.min(.8,Y[i].yer/(H*.5)))*(1-ff));
  /* taşan gök: önünde üç renk halka koşar */
  if(ff>=1){c.save();c.translate(-sal,-sal*.6);doku('gece');c.restore()}
  else if(ff>0){
    [['#F7F3EA',1,0],['#19B8C4',.955,2],['#1746C6',.88,4]].forEach(function(o){[[11,.06],[6,.07],[3,.08]].forEach(function(z){leke(mx,my,r*o[1]+z[0]*D,o[2]);c.fillStyle='rgba(40,20,0,'+z[1]+')';c.fill()});leke(mx,my,r*o[1],o[2]);c.fillStyle=o[0];c.fill()});
    c.save();leke(mx,my,Math.max(0,r*.8-6),7);c.clip();doku('gece');c.restore()}
  if(t>TF){
    var gt=t-TF,ab=8.7*g.b[3]*kb.e,ax=kb.x+Math.sin(kb.a)*ab,ay=kb.y-Math.cos(kb.a)*ab;     /* yol yüzen kutunun ağzından çıkar */
    g.sm[1]=[ax+g.s1[0],ay+g.s1[1]];g.sm[0]=[ax,ay];samanyolu(gt,t);
    g.toz.forEach(function(o){var d=Math.hypot(o.x-mx,o.y-my)/far,q=k(d*.55+.04,d*.55+.5+o.g*.3,gt);if(q<=0)return;var e=cik(q),pr=.72+.28*Math.sin(t*(1+o.g*2)+o.g*40);
      c.globalAlpha=q*pr;c.fillStyle=o.r2;c.beginPath();c.arc(mx+(o.x-mx)*e,my+(o.y-my)*e,o.r*(1.5-.5*q),0,TAU);c.fill()});c.globalAlpha=1;
    var NT=[0,1,2,4,5,6,7];
    g.gok.forEach(function(o,j){var a0=NT[o.g%7]*E*.55+.02,q=k(a0,a0+.95,gt);if(q<=0)return;var e=1-Math.pow(1-q,3.4),x=mx+(o.x-mx)*e,y=my+(o.y-my)*e-Math.sin(e*Math.PI)*H*.1,B=BIR[o.n],s=o.s*Math.min(1.12,yay(gt-a0,9,4.6)*1),z=1-Math.exp(-Math.max(0,gt-a0-.8)*2);
      res(o.n,x,y+Math.sin(t*.8+j*1.7)*4*u*z,Math.max(.01,s),B[0]/2,B[1]/2,o.a+(1-e)*5*(j%2?1:-1)+Math.sin(t*.6+j)*.045*z)})}
  /* arkadaki kutudan öndekine: ağzın içinden çıkan, ağza kadar kesilir */
  for(i=0;i<4;i++)if(Y[i]){var y=Y[i],b=g.b[i],sx=1+(1-y.e)*.6;
    c.save();
    if(y.u===1){var o=Y[i-1];c.beginPath();c.rect(0,-500,W+20,500+o.y-g.b[i-1]*7.35);c.clip()}
    if(i===3&&t>TF-3*E){var sn=t>TF?1-yum(k(TF+.5,TF+1.7,t)):1,il=k(TF-3*E,TF,t);isik(y.x,y.y-9*b,b*(5+5*il),il*.7*(.45+.55*sn));isinlar(y.x,y.y-8.6*b,b*(7+(t>TF?26:15)*yum(il))*(.0+1*sn)*(t<TF?1+Math.sin(t*60)*.04:1),1,t,y.a)}
    res('kutu'+(i+1),y.x,y.y,b,10,1.35,y.a,[sx,y.e]);
    c.restore();HL[i]=halka(i,t,y)}
  /* şef ve tek ip: üst kenar > şef > eli > kapaklar > sağ kenar */
  var m=K.yer(),gb=dunya([m.gx,m.gy]),el=dunya(K.L[5]),ustu=g.dar?[-14,g.ust+26*u+(gb[1]-g.sy)*.12]:[g.sx+(gb[0]-g.sx)*.86,-14],ge=dunya([m.gx-40*m.ca,m.gy-70]);
  if(g.dar)ge=dunya([m.gx-70,m.gy-30]);
  var D2=[[g.A[0],g.A[1]]],TT=[],SK=[],AS=[];
  for(i=0;i<3;i++){var bag=k(CEK[i]-.44,CEK[i]-.24,t);if(bag<=0||!HL[i])break;var on=D2[D2.length-1],hx=HL[i],s=(hx[0]-el[0])/((on[0]-el[0])||1),dy=el[1]+(on[1]-el[1])*s,qq=yum(bag);D2.push([hx[0],dy+(hx[1]-4.9*0-dy)*qq])}
  var bag4=k(TF-3.4*E,TF-2.4*E,t);if(HL[3]&&bag4>0&&t<TF){D2.push([el[0]+(HL[3][0]-el[0])*bag4+0,el[1]+(HL[3][1]-el[1])*bag4])}
  if(!g.dar&&t>TF){var bz=yum(k(TF+.3,TF+1.2,t)),bo=g.bos(ustu[0]);ustu[0]+=(ge[0]+(bo-ge[0])*(ge[1]+14)/(ge[1]-32)-ustu[0])*bz}
  if(t>=TF&&Y[3]){var s4=t-TF,p4=k(0,.62,s4),oo=g.dar?.42:.46,h1=[ustu[0]+(ge[0]-ustu[0])*oo,ustu[1]+(ge[1]-ustu[1])*oo+(g.dar?15*u:0)],h0=[g.x[3],g.k[3]-4.9*g.b[3]],f4=1-Math.pow(1-p4,2);
    HL[3]=[h0[0]+(h1[0]-h0[0])*f4+Math.sin(p4*Math.PI)*(g.dar?40:120)*u,h0[1]+(h1[1]-h0[1])*f4-Math.sin(p4*Math.PI)*60*u,(1-p4)*9+(p4<1?0:son(s4-.62,10,1.4)*.55)+Math.sin(t*1.4)*.07]}
  D2.push(el);
  var tg=0;for(i=0;i<3;i++){v=t-CEK[i];if(v>0)tg=Math.exp(-v*4.2)*Math.sin(v*74)*13*u}if(t>TF)tg=Math.exp(-(t-TF)*2.6)*Math.sin(t*66)*13*u;
  function sarkma(j){var a=D2[j],b2=D2[j+1],uz=Math.hypot(a[0]-b2[0],a[1]-b2[1]),gev=1;for(var n=0;n<3;n++){v=t-CEK[n];if(v>-.12&&v<.3)gev=Math.min(gev,v<0?1-k(-.12,0,v):k(.16,.3,v))}if(t>TF)gev=.55;return uz*.1*gev}
  if(t>.2)iplik(ustu,ge,g.dar?24*u:0,tg*.5+(t<1?son(t-.5,20,3)*12*u:0),0);
  for(i=D2.length-2;i>=0;i--)iplik(D2[i],D2[i+1],sarkma(i),tg*(i===D2.length-2?1:.45)*(D2.length>2||t<CEK[0]?1:1),t*0);
  for(i=0;i<4;i++)if(HL[i]){var h=HL[i],bb=g.b[i];c.save();if(Y[i].u===1){c.beginPath();c.rect(0,-500,W+20,500+Y[i-1].y-g.b[i-1]*7.35);c.clip()}
    res('kapak'+(i+1),h[0],h[1],bb*(i===3&&t>TF?1.18:1),10,1.35+4.9,h[2]);c.restore()}
  /* ip halkanın içinden geçer: sağındaki yarısı öne gelir */
  for(i=1;i<D2.length-1;i++){c.save();c.beginPath();c.rect(D2[i][0],-50,Math.max(0,Math.min(g.b[i-1]*2.6,W)),H+100);c.clip();iplik(D2[i-1],D2[i],sarkma(i-1),tg*.45*(1),0);c.restore()}
  c.save();var gn=t>=TF+.1;if(!gn){c.shadowColor='rgba(60,30,0,.28)';c.shadowBlur=14*D*u;c.shadowOffsetY=9*D*u}
  if(!SV){SV=document.createElement('canvas');SI=document.createElement('canvas')}var w=Math.ceil(700*g.q*D),X=SV.getContext('2d');if(SV.width!==w)SV.width=SV.height=SI.width=SI.height=w;else{X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,w,w)}
  X.setTransform(D*g.q,0,0,D*g.q,w/2-m.gx*g.q*D,w/2-m.gy*g.q*D);K.ciz(X,{r:S.RENK.kil,im:R.sef,p:hedef(t),t:t,don:1,el:0});var sw=w/D,s0=gb[0]-sw/2,s2=gb[1]-sw/2;
  if(gn){var I=SI.getContext('2d');I.globalCompositeOperation='copy';I.drawImage(SV,0,0);I.globalCompositeOperation='source-in';var gr=I.createLinearGradient(0,w*.1,0,w*.95);gr.addColorStop(0,'#5E7BE0');gr.addColorStop(.45,'#8FA6F2');gr.addColorStop(1,'#CFE0FF');I.fillStyle=gr;I.fillRect(0,0,w,w);
    [[0,2.4],[-1.7,1.2],[1.7,1.2],[0,-1.3]].forEach(function(o){c.drawImage(SI,s0+o[0]*u,s2+o[1]*u,sw,sw)})}
  c.drawImage(SV,s0,s2,sw,sw);
  c.restore();c.restore();
}
var SV,SI;
/* ---- ses: yalnız istenirse ---- */
var AC=null,SB=[],CAL=[],sesli=false,sesB=document.querySelector('.ses');
function sus(){CAL.forEach(function(s){try{s.stop()}catch(e){}});CAL=[]}
function cal(){sus();if(!sesli||!AC||SB.length<4||AZ.matches)return;var n=AC.currentTime+.02;[CEK[0],CEK[1],CEK[2],TF-2*E].forEach(function(z,i){var s=AC.createBufferSource(),v=AC.createGain();s.buffer=SB[i];v.gain.value=i<3?2:1.15;s.connect(v);v.connect(AC.destination);s.start(n+z);CAL.push(s)})}
function sesAc(){
  sesli=!sesli;sesB.setAttribute('aria-pressed',sesli);var ad=sesB.getAttribute(sesli?'data-k':'data-a');sesB.setAttribute('aria-label',ad);sesB.title=ad;
  if(!sesli){sus();return}
  try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume()}catch(e){return}
  (SB.length===4?Promise.resolve():Promise.all([1,2,3,4].map(function(n){return fetch(YOL+'n-ses'+n+'.mp3').then(function(r){return r.arrayBuffer()}).then(function(b){return new Promise(function(o,h){AC.decodeAudioData(b,o,h)})})})).then(function(b){SB=b})).then(function(){if(sesli)bastan()}).catch(function(){sesli=false;sesB.setAttribute('aria-pressed',false)});
}
if(sesB){sesB.hidden=false;sesB.addEventListener('click',sesAc)}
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
Promise.all(Object.keys(O).map(function(n){return[n,'n-'+n]}).concat([['kobalt','n-kobalt'],['gece','n-gece'],['sef','sefp-kil'],['sefg','sefp-gece']]).map(function(n){return new Promise(function(ok){var i=new Image;i.onload=function(){(i.decode?i.decode().catch(function(){}):Promise.resolve()).then(function(){R[n[0]]=i;ok()})};i.onerror=function(){ok()};i.src=YOL+n[1]+'.webp'})}).concat(document.fonts?document.fonts.ready:0)).then(function(){
  ['kobalt','gece'].forEach(function(n){R[n+'P']=c.createPattern(R[n],'repeat');R[n+'P'].setTransform&&R[n+'P'].setTransform(new DOMMatrix().scale(790/R[n].width))});
  kur();BS.classList.add('hz');
  var z;addEventListener('resize',function(){clearTimeout(z);z=setTimeout(function(){if(BS.clientWidth!==W||BS.clientHeight!==H){kur();if(AZ.matches)bastan()}},120)});
  new IntersectionObserver(function(e){acik=e[0].isIntersecting;if(acik)iste();else sus()}).observe(BS);
  AZ.addEventListener&&AZ.addEventListener('change',bastan);
  T.addEventListener('click',bastan);
  /* gösteri bitince şefin gözü fareyi izler */
  BS.addEventListener('pointermove',function(e){if(g.t>SURE&&e.pointerType==='mouse'){var b=T.getBoundingClientRect(),x=e.clientX-b.left-g.d[3][0],y=e.clientY-b.top-g.d[3][1],L=Math.max(120,Math.hypot(x,y));fare=[x/L,y/L]}});
  BS.addEventListener('pointerleave',function(){fare=null});
});
window.BASLIK={bastan:bastan,ciz:function(t){acik=false;durgun=t>=SURE;incelik();g.kay=Math.floor(t*10)%4;kt=-1;ciz(t)},g:g,TF:TF,CEK:CEK};
})();
