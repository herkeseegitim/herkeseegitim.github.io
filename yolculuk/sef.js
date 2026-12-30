/* örümcek şef: kuklası yaylı, zamanı şarkının saatinden. Şarkı: Dokuz Sekiz, 16 ölçü, 2+2+2+3.
   Ses kapalıyken kaşığın tepesinde uyur; açılınca üç kez vurur, kolunu kaldırır, orkestra başlar. */
(function(K){"use strict";
var TAU=Math.PI*2,G=null,BAR=2.0766667,E8=BAR/9,DL=BAR*16,SAP=100;
var kisa=function(v,a,b){return v<a?a:v>b?b:v},yum=function(x){x=kisa(x,0,1);return x*x*(3-2*x)};
function poz(L,R,o){var p={L:L,R:R||L,x:0,y:0,rot:0,sq:0,goz:"ciddi",bak:[0,0],agz:"duz",kas:0,sap:0,a:null};for(var k in o)p[k]=o[k];return p}
/* eller: [dışa, aşağı] gövdeye göre; sağın ilk eli değnekli el; null ayak kaşığı tutar */
var HAZIR=[[120,-150],[195,-105],[215,-20],G],YUK=[[62,-262],[150,-232],[222,-160],G],VUR=[[205,20],[245,62],[222,108],G],YAN=[[235,-120],[262,-50],[240,30],G],CEK=[[70,-70],[105,-20],[110,25],G],
 YILDIZ=[[110,-235],[235,-130],[245,60],[120,190]],TEKY=[[150,-215],[210,-60],[215,0],G],EGIK=[[40,-190],[90,-150],[150,-60],G],KA=[[150,-200],[235,30],[200,-60],G],KB=[[200,30],[225,-140],[215,70],G],
 BEL=[[78,52],[150,78],[205,60],G],KANAT=[[238,-178],[262,-96],[245,-10],G],SUZ=[[215,40],[240,84],[218,112],G],TUSA=[[95,-70],[150,-30],[205,-10],G],TUSB=[[120,-165],[190,-95],[215,-30],G],
 IC=[[24,-120],[120,-70],[190,10],G],DIS=[[232,-105],[258,-20],[228,66],G],AC=[[214,-192],[266,-92],[246,24],G],
 EL0=[[176,-186],[78,-196],[215,20],G],EL1=[[232,-70],[7,-236],[215,20],G];
/* değnekli el içeri gelirken de gövdenin dışında kalır */
var ICR=[[122,-150],[120,-70],[190,10],G],CEKR=[[126,-60],[105,-20],[110,25],G];
var BAS=poz(HAZIR,[[92,-120],[195,-105],[215,-20],G],{kas:.7});
/* dinlenme ve uyku: kaşığın tepesine oturur, bacaklar sallanır */
var DUR=poz([[190,-92],[215,-14],[178,58],G],[[186,-88],[208,-14],[178,58],G],{y:50,goz:"acik",agz:"gul",kas:-.3});
var UYKU=poz([[88,98],[66,142],[44,168],G],[[96,88],[70,140],[46,168],G],{y:64,sq:-.1,rot:-5,goz:"kapali",agz:"nokta",kas:-.5,sap:15,a:1.25});
var ESNE=poz([[92,-196],[205,-70],[190,60],G],[[96,-190],[208,-64],[190,60],G],{y:36,sq:.12,goz:"kapali",agz:"bag",kas:-.8,rot:-5});
/* giriş: kaşığın sapına üç vuruş, kocaman hazırlık; 0 = ilk vuruş */
var TIK=[-8,-6,-4].map(function(e){return e*E8}),TV=[[86,92],[200,-100],[215,-20],G],TK=[[124,34],[200,-100],[215,-20],G],KG=[[-9,BAS]];
TIK.forEach(function(t,i){KG.push([t-.2,poz(HAZIR,TK,{x:6,kas:.9,bak:[i%2?-.7:.7,0],a:3.5}),0],[t-.075,poz(HAZIR,TV,{x:9,y:12,rot:5,kas:1,bak:[.5,.6],a:2.5}),1])});
KG.push([-.66,poz(CEK,null,{y:38,sq:-.16,goz:"kapali",kas:1}),0],[-.38,poz(YUK,null,{y:-52,sq:.2,goz:"acik",agz:"o",kas:-.6,bak:[0,-.7]}),0],[-.11,poz(VUR,null,{y:36,sq:-.2,goz:"sikik",agz:"dis",kas:1}),1]);
/* döngü. d(ölçü, sekizlik, sol, sağ, hâl, vuruş mu) */
var KD=[];
function d(o,e,L,R,q,v){R=R||L;if(R===IC)R=ICR;if(R===CEK)R=CEKR;KD.push([(o-1)*BAR+e*E8-(v?.12:0),poz(L,R,q),v?1:0,(o-1)*BAR+e*E8])}
function gul(o){o.goz="kapali";o.agz="gul";return o}
/* ölçü: aşağı, içeri, dışarı, AÇ (son üçlük geniş) */
function ana_(o,b,y){var s=y?-1:1;
 d(o,0,VUR,G,{y:28*b,sq:-.12*b,goz:"kapali",agz:"duz",kas:.7},1);d(o,2,y?IC:DIS,y?DIS:IC,{x:-30*s,y:4,rot:-11*s,bak:[-.9*s,-.4],kas:.6},1);
 d(o,4,y?DIS:IC,y?IC:DIS,{x:30*s,y:4,rot:11*s,bak:[.9*s,-.4],kas:.6},1);d(o,6,AC,G,{y:-34*b,sq:.13*b,goz:b>1?"acik":"kapali",agz:b>1?"bag":"gul",kas:-.6},1);d(o,7.75,CEK,G,{y:22,sq:-.08,kas:.6},0)}
/* DAN DAN DAN, sonra iki el çırpma */
function dan(o,b){[0,1,2].forEach(function(i){var s=[-1,1,0][i],q={x:46*s*b,y:34+10*b,rot:13*s*b,sq:-.22*b,goz:"sikik",agz:"dis",kas:1};
  d(o,2*i,VUR,G,q,1);if(i<2)d(o,2*i+.95,HAZIR,YUK.map(function(p,j){return j?HAZIR[j]:[96,-206]}),{x:10*s,y:-24,sq:.1,goz:"acik",agz:"o",kas:-.3,bak:[-s*.8,-.2]},0)});
 d(o,4.95,EL0,G,{y:-6,goz:"acik",agz:"gul",kas:-.6,bak:[0,-1]},0);d(o,6,EL1,G,{y:-16,sq:.05,goz:"acik",agz:"gul",kas:-.8,bak:[0,-1]},1);
 d(o,6.95,EL0,G,{y:4,goz:"acik",agz:"gul",kas:-.6,bak:[0,-1]},0);d(o,8,EL1,G,{y:-16,sq:.05,goz:"kapali",agz:"gul",kas:-.8,bak:[0,-1]},1)}
ana_(1,1);dan(2,1);ana_(3,1,1);dan(4,1.12);
/* 5: iki yana, sonra uzun vuruşta fırıldak */
d(5,0,KA,KB,{x:-26,rot:-12,agz:"o",goz:"acik"},1);d(5,2,KB,KA,{x:26,rot:12,agz:"o",goz:"acik"},1);d(5,4,VUR,G,{y:40,sq:-.22,goz:"kapali",kas:.6},1);d(5,6,YUK,G,gul({y:-72,sq:.16,kas:-.6}),1);d(5,8.2,HAZIR,G,{y:6,goz:"acik",agz:"gul"},0);
/* 6: basamak basamak iner, fırlar */
d(6,0,EGIK,YAN,{x:-22,y:-30,rot:-14,goz:"tek",agz:"nokta",bak:[.8,.5],kas:.5},1);d(6,2,YAN,[[134,-92],[150,-30],[205,-10],G],{x:14,y:6,rot:10,goz:"tek",agz:"nokta",bak:[.8,.7],kas:.5},1);d(6,4,CEK,G,{y:50,sq:-.24,goz:"kapali",kas:1},1);d(6,6,YILDIZ,G,{y:-96,sq:.16,goz:"acik",agz:"bag",kas:-1},1);d(6,7.8,HAZIR,G,{y:14,sq:-.06,goz:"acik",agz:"o"},0);
/* 7: sinsi adımlar */
d(7,0,YAN,CEK,{x:-50,y:18,rot:-15,goz:"tek",agz:"nokta",kas:.8,bak:[-.9,0]},1);d(7,2,CEK,YAN,{x:50,y:18,rot:15,goz:"tek",agz:"nokta",kas:.8,bak:[.9,0]},1);d(7,4,CEK,[[128,-30],[105,-20],[110,25],G],{y:50,sq:-.24,kas:1,bak:[0,.4]},1);d(7,6,BEL,[[58,-250],[150,-60],[205,20],G],{y:-8,sq:.08,goz:"acik",agz:"nokta",kas:-.6,bak:[.6,-1]},1);d(7,7.8,HAZIR,G,{y:0,kas:.4},0);
dan(8,1);
/* 9-11: kanun tek başına; şef ona döner, süzülür, telleri uzaktan çeker */
d(9,0,KANAT,SUZ,gul({x:-54,y:4,rot:-20,kas:-.7}),1);d(9,2,SUZ,[[190,-80],[240,-20],[218,60],G],gul({x:-30,y:12,rot:-9,kas:-.7}),1);d(9,4,SUZ,KANAT,gul({x:34,y:4,rot:15,kas:-.7}),1);d(9,6,KANAT,G,gul({x:0,y:-26,sq:.07,kas:-.8}),1);
d(10,0,SUZ,KANAT,gul({x:52,y:6,rot:20,kas:-.7}),1);d(10,2,[[190,-60],[240,-20],[218,60],G],SUZ,gul({x:22,y:14,rot:8,kas:-.7}),1);d(10,4,KANAT,[[132,-96],[150,20],[190,80],G],gul({x:-34,y:8,rot:-14,kas:-.7}),1);d(10,6,AC,G,{x:-6,y:-24,sq:.07,goz:"acik",agz:"gul",bak:[-.8,.8],kas:-.7},1);
[0,1,2,3,4,5].forEach(function(e){d(11,e,e%2?TUSB:TUSA,e%2?TUSA:TUSB,{x:e%2?9:-9,y:-6-e*2,goz:"acik",agz:"nokta",bak:[-.8,.8],kas:-.4},e%2?0:1)});d(11,6,TEKY,KANAT,{y:-24,rot:-8,sq:.07,goz:"tek",agz:"gul",bak:[-.7,.7],kas:-.3},1);
/* 12: büyür büyür, fırıldak */
d(12,0,CEK,[[134,-30],[105,0],[110,40],G],{y:52,sq:-.24,goz:"acik",agz:"nokta",kas:-.3,bak:[0,.6]},1);d(12,2,TUSB,[[150,-40],[190,-60],[215,0],G],{y:20,sq:-.08,goz:"acik",agz:"o",kas:-.4},1);d(12,4,HAZIR,[[170,-170],[215,-110],[225,-20],G],{y:-14,sq:.06,goz:"acik",agz:"bag",kas:-.8},1);d(12,6,YILDIZ,G,{y:-104,sq:.18,goz:"kapali",agz:"bag",kas:-1},1);d(12,8.1,CEK,G,{y:20,sq:-.1,goz:"acik",kas:.4},0);
ana_(13,1.25);
/* 14: yandan yana kayar, son üçlükte baştan ayağa bakar */
d(14,0,EGIK,YAN,{x:50,y:10,rot:19,goz:"acik",agz:"o",bak:[1,0]},1);d(14,2,YAN,EGIK,{x:-50,y:10,rot:-19,goz:"acik",agz:"o",bak:[-1,0]},1);d(14,4,CEK,G,{y:44,sq:-.2,goz:"sikik",kas:1},1);d(14,6,KANAT,G,gul({y:-30,sq:.1,kas:-.8}),1);d(14,7.8,HAZIR,G,{y:8,kas:.4},0);
/* 15: üç el belde, göbekle; değnek yine sayar */
d(15,0,BEL,[[205,24],[150,78],[205,60],G],{x:-34,y:16,rot:-15,sq:-.05,kas:.7,bak:[.4,.2]},1);d(15,2,BEL,[[134,-88],[150,78],[205,60],G],{x:32,y:14,rot:14,sq:-.03,kas:.7,bak:[-.4,.2]},1);d(15,4,BEL,[[215,-20],[150,78],[205,60],G],{x:-30,y:14,rot:-14,sq:-.05,kas:.7,bak:[.4,.2]},1);d(15,6,BEL,[[120,-232],[150,78],[205,60],G],gul({x:14,y:-14,rot:8,sq:.08,kas:.2}),1);d(15,7.8,HAZIR,G,{y:4,kas:.5},0);
dan(16,1.2);
KD.sort(function(a,b){return a[0]-b[0]});
/* her vuruşun payı: değneğin durduğu an vuruşun üstüne düşsün (sef-ayar) */
var PAY=/*PAY*/[0.1996,0.2298,0.23,0.2282,0.0996,0.23,0.1916,0.1181,0.1198,0.1933,0.1162,0.2264,0.23,0.0945,0.2267,0.1878,0.1218,0.1116,0.108,0.1,0.1233,0.1836,0.0862,0.2284,0.189,0.1933,0.0971,0.23,0.1281,0.1529,0.1187,0.2261,0.19,0.1192,0.1106,0.1033,0.0991,0.23,0.2275,0.23,0.1181,0.23,0.1454,0.1342,0.1194,0.1207,0.1201,0.2216,0.2223,0.1558,0.2002,0.13,0.23,0.23,0.2254,0.1433,0.23,0.1101,0.2096,0.0984,0.0826,0.0831,0.1022,0.1154,0.2252,0.1814,0.1201,0.1261]/*YAP*/;if(PAY){var _i=0;KD.forEach(function(k){if(k[2])k[0]=k[3]-PAY[_i++]});KD.sort(function(a,b){return a[0]-b[0]})}
function bul(L,t){var a=0,b=L.length-1;if(L[0][0]>t)return null;while(a<b){var m=(a+b+1)>>1;if(L[m][0]<=t)a=m;else b=m-1}return L[a]}
/* ---- kukla ---- */
function Kukla(tur){this.ayak=tur==="duz"?84:15;this.ay=tur==="duz"?-10:14;this.asili=tur==="asili";this.sifirla(BAS)}
Kukla.prototype={
 sifirla:function(p){this.X=[0,0,0,0];this.V=[0,0,0,0];this.L=[];this.VL=[];for(var i=0;i<8;i++){this.L.push([0,0]);this.VL.push([0,0])}this.S=[0,0,0];this.VS=[0,0,0];this.w=0;this.vw=0;this.da=0;this.sp=p.sap;this.vsp=0;this.adim(p,0,true)},
 adim:function(p,dt,ilk,agir){var X=this.X,V=this.V,S=this.S,VS=this.VS,h=[p.x,this.asili?p.y*.45:p.y,p.rot,p.sq],w=[19,21,17,24],z=[.62,.52,.5,.34],i,j;
  for(i=0;i<4;i++){if(ilk){X[i]=h[i];continue}var o=w[i]*(agir?.34:1),zz=agir?.9:z[i];V[i]+=dt*(o*o*(h[i]-X[i])-2*zz*o*V[i]);X[i]+=dt*V[i]}
  var gx=X[0],gy=-150+X[1],hava=this.asili||X[1]<-78,a=X[2]*.8*Math.PI/180,ca=Math.cos(a),sa=Math.sin(a);
  for(j=0;j<8;j++){var s=j<4?-1:1,q=(j<4?p.L:p.R)[j%4],hx,hy,oo=(30-2.6*(j%4))*(agir?.36:1),zt=agir?.8:.56;
   if(!q){if(hava){hx=gx+s*96;hy=gy+178}else{hx=s*this.ayak;hy=this.ay;oo=48;zt=.9}}else{var u=s*q[0],v=q[1];hx=gx+u*ca-v*sa;hy=gy+u*sa+v*ca}
   var l=this.L[j],vl=this.VL[j];if(ilk){l[0]=hx;l[1]=hy;continue}
   vl[0]+=dt*(oo*oo*(hx-l[0])-2*zt*oo*vl[0]);vl[1]+=dt*(oo*oo*(hy-l[1])-2*zt*oo*vl[1]);l[0]+=dt*vl[0];l[1]+=dt*vl[1]}
  var iv=[-V[0]*.05,-V[1]*.045,V[2]*-.06+X[2]*.35];for(i=0;i<3;i++){VS[i]+=dt*(225*(iv[i]-S[i])-10.5*VS[i]);S[i]+=dt*VS[i]}
  this.vsp+=dt*(60*(p.sap-this.sp)-11*this.vsp);this.sp+=dt*this.vsp;
  var hw=p.a===null?0:1;if(hw)this.da=p.a;if(ilk){this.w=hw}else{this.vw+=dt*(900*(hw-this.w)-54*this.vw);this.w+=dt*this.vw}},
 yer:function(){var X=this.X,a=X[2]*Math.PI/180;return{gx:X[0],gy:-150+X[1],ca:Math.cos(a),sa:Math.sin(a),a:a,sx:1-X[3]*.8,sy:1+X[3]}},
 /* değnek: tutan el, açı */
 sap:function(don){var m=this.yer(),dx=don===undefined?1:don,u=56*m.sx,v=-26*m.sy,hx=m.gx+u*m.ca-v*m.sa,hy=m.gy+u*m.sa+v*m.ca,fx=m.gx+(this.L[4][0]-m.gx)*dx,fy=this.L[4][1],vx=fx-hx,vy=fy-hy,l=Math.hypot(vx,vy)+1e-6,i=fy>m.gy+75?1:0;
  var b=yum((fy-m.gy+70)/150);vx=vx/l*.6-.15+.35*b;if(dx>0&&vx<.25)vx=.25;vy=vy/l*.6-.55+1.35*b;var a=Math.atan2(vy,vx),f=this.da-a;f=((f+Math.PI)%TAU+TAU)%TAU-Math.PI;return[fx,fy,a+f*kisa(this.w,0,1.1)]},
 uc:function(){var s=this.sap();return[s[0]+Math.cos(s[2])*SAP,s[1]+Math.sin(s[2])*SAP]}
};
/* ---- çizim ---- */
var RENK={
 kil:{i:"#0d1f47",m:["#7467f1","#524dd6","#5e56dc","#4442c2"],h:"#948afd",a:"#f0f9fb",g:"#d1f0fb",t:"#e2ff3c"},
 kehribar:{i:"#10161f",m:["#8266c3","#5c4aa2","#6a53ab","#4c3c8e"],h:"#a589d2",a:"#fbf1c5",g:"#e7f3cb",t:"#f6ff2f"},
 gece:{i:"#1e244d",m:["#826de3","#584bbf","#6857ca","#483dab"],h:"#a590f1",a:"#ddc8cd",g:"#bcbbc9",t:"#d3d34e"},
 ac:{i:"#091c48",m:["#6a5feb","#4744cd","#534dd4","#3938b9"],h:"#8d86fc",a:"#e8f4fb",g:"#cbebfb",t:"#e2ff44"},
 dun:{i:"#15224f",m:["#e9eee8","#e9eee8","#e9eee8","#e9eee8"],h:"#15224f",a:"#f4f6f0",g:"#cfd6d6",t:"#e9eee8",grav:1}};
function cizgi(c,x0,y0,x1,y1,w,r){c.strokeStyle=r;c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke()}
function oval(c,x,y,rx,ry,r){c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);if(r){c.fillStyle=r;c.fill()}}
var N=15;
function bacak(c,r,hx,hy,fx,fy,bom,koyu){var mx=(hx+fx)/2,my=(hy+fy)/2,vx=fx-hx,vy=fy-hy,l=Math.hypot(vx,vy)+1e-6,nx=-vy/l,ny=vx/l,yk=kisa(Math.sqrt(Math.max(235*235-l*l,0))/2*.8,14,95),kx=mx+nx*bom*yk,ky=my+ny*bom*yk,ax=hx+(kx-hx)*.95,ay=hy+(ky-hy)*.95,bx=kx+(fx-kx)*.25,by=ky+(fy-ky)*.25,E=[],i;
 for(i=0;i<=N;i++){var t=i/N,u=1-t,a=u*u*u,b=3*u*u*t,q=3*u*t*t,w=t*t*t;E.push([a*hx+b*ax+q*bx+w*fx,a*hy+b*ay+q*by+w*fy])}
 function boru(w0,w1,s){c.strokeStyle=s;for(var i=0;i<N;i++){c.lineWidth=2*(w0+(w1-w0)*(i+.5)/N);c.beginPath();c.moveTo(E[i][0],E[i][1]);c.lineTo(E[i+1][0],E[i+1][1]);c.stroke()}}
 boru(12.5,8.6,r.i);boru(8.8,5.2,r.m[koyu?2:0]);
 function yan(i){var p=E[i],q=E[i+1],dx=q[0]-p[0],dy=q[1]-p[1],g=Math.hypot(dx,dy)+1e-6,ux=-dy/g,uy=dx/g;if(uy<0){ux=-ux;uy=-uy}return[p,q,ux,uy]}
 if(r.grav){c.lineCap="butt";c.strokeStyle=r.i;for(i=0;i<N;i++){var y=yan(i),f=1-.4*i/N;for(var n=0;n<2;n++){var x0=y[0][0]+(y[1][0]-y[0][0])*n/2,y0=y[0][1]+(y[1][1]-y[0][1])*n/2;c.lineWidth=koyu?3:2.4;c.beginPath();c.moveTo(x0+y[2]*(koyu?-3:1)*f,y0+y[3]*(koyu?-3:1)*f);c.lineTo(x0+y[2]*9*f,y0+y[3]*9*f);c.stroke()}}c.lineCap="round";return}
 function kay(o,w0,w1,s){c.strokeStyle=s;for(var i=0;i<N;i++){var y=yan(i),k=o*(1-.4*i/N);c.lineWidth=2*(w0+(w1-w0)*i/N);c.beginPath();c.moveTo(y[0][0]+y[2]*k,y[0][1]+y[3]*k);c.lineTo(y[1][0]+y[2]*k,y[1][1]+y[3]*k);c.stroke()}}
 kay(4.4,4.2,2.5,r.m[koyu?3:1]);c.lineCap="butt";kay(-4.8,1.3,.9,r.h);c.lineCap="round"}
function yuz(c,r,p,t,kp){var g=p.goz,kr=t%2.7>1.3&&t%2.7<1.39&&(g==="ciddi"||g==="acik"),bx=p.bak[0],by=p.bak[1],s;
 for(s=-1;s<2;s+=2){var cx=s*32,cy=-17,rx=g==="acik"?38:35,ry=g==="acik"?43:38;
  if(g==="kapali"||kr||g==="tek"&&s<0||g==="sikik"){oval(c,cx,cy,rx,ry,r.grav?r.g:kp);if(r.grav){c.strokeStyle=r.i;c.lineWidth=3;c.stroke()}c.strokeStyle=r.i;c.lineWidth=6;c.beginPath();
   if(g==="sikik"){c.moveTo(cx-s*22,cy-14);c.lineTo(cx+s*12,cy);c.lineTo(cx-s*22,cy+14)}else{c.moveTo(cx-23,cy+2);c.quadraticCurveTo(cx,cy+24,cx+23,cy+2)}c.stroke();continue}
  oval(c,cx,cy,rx,ry,r.a);c.save();c.beginPath();c.ellipse(cx,cy,rx,ry,0,0,TAU);c.clip();oval(c,cx,cy+ry*.95,rx*1.2,ry*.6,r.g);
  var px=cx-s*3+bx*17,py=cy+by*19,b=g==="acik"?9.5:11.5;oval(c,px,py+4,b,b,r.i);oval(c,px+3.5,py,3.2,3.2,"#fff");
  if(g==="ciddi"||g==="tek"){c.fillStyle=r.grav?r.g:kp;c.fillRect(cx-60,cy-80,120,62);cizgi(c,cx-40,cy-18,cx+40,cy-18,5,r.i)}
  c.restore();oval(c,cx,cy,rx,ry);c.strokeStyle=r.i;c.lineWidth=5.5;c.stroke()}
 for(s=-1;s<2;s+=2)cizgi(c,s*12,-54+9*p.kas-(p.kas<0?6:0),s*50,-58-9*p.kas,8,r.i);
 var y=43,a=p.agz;c.strokeStyle=r.i;c.lineWidth=6;c.beginPath();
 if(a==="o")oval(c,0,y+1.5,10,11.5,r.i);else if(a==="bag"){oval(c,0,y+3,17,17,r.i);oval(c,0,y+11,10,6,r.grav?r.g:"rgb(232,90,130)")}else if(a==="nokta")oval(c,0,y+1,6,5,r.i);
 else if(a==="gul"){if(r.grav){c.lineWidth=13;c.strokeStyle=r.m[0];c.moveTo(-20,y-6);c.quadraticCurveTo(0,y+17,20,y-6);c.stroke();c.lineWidth=6;c.strokeStyle=r.i}c.beginPath();c.moveTo(-20,y-6);c.quadraticCurveTo(0,y+17,20,y-6);c.stroke()}
 else if(a==="dis"){c.beginPath();c.rect(-20,y-8,40,17);c.lineJoin="round";c.fillStyle=r.a;c.fill();[-10,0,10].forEach(function(x){cizgi(c,x,y-8,x,y+9,2.5,r.i)});cizgi(c,-19,y,19,y,2.5,r.i);c.beginPath();c.rect(-20,y-8,40,17);c.lineWidth=5;c.stroke()}
 else{c.moveTo(-13,y+2);c.quadraticCurveTo(0,y-4,13,y+2);c.stroke()}}
/* o: {r:renk, im:resim, p:poz, t:saniye, don, z:uyku zamanı, el:çırpma 0..1} */
Kukla.prototype.ciz=function(c,o){var r=o.r,p=o.p,m=this.yer(),L=this.L,don=o.don,arka=don<0,dx=Math.max(Math.abs(don),.12)*(arka?-1:1),i,self=this;
 function R(u,v){return[m.gx+u*m.ca-v*m.sa,m.gy+u*m.sa+v*m.ca]}c.lineCap=c.lineJoin="round";
 [3,7,2,6,1,5,0,4].forEach(function(j){var s=j<4?-1:1,i=j%4,h=R(s*56*m.sx*(.55+.45*Math.abs(don)),(-26+20*i)*m.sy),fx=m.gx+(L[j][0]-m.gx)*(i<3?dx:1),fy=L[j][1],us=fy<h[1]+30;
  bacak(c,r,h[0],h[1],fx,fy,s*(!us||i===3?-1:1),i>=2)});
 function degnek(){var e=self.sap(dx);c.save();c.translate(e[0],e[1]);c.rotate(e[2]);cizgi(c,-14,0,SAP,0,15,r.i);cizgi(c,-14,0,SAP,0,8,r.grav?"#fff":"#fdfff0");oval(c,-14,0,10,10,r.i);oval(c,-14,0,6.4,6.4,r.t);c.restore()}
 if(arka)degnek();
 var q=.455,im=o.im,B=im.naturalHeight,dolu=im.complete&&B;c.save();c.translate(m.gx,m.gy);c.rotate(m.a);c.scale(m.sx*dx,m.sy);if(dolu)c.drawImage(im,0,0,B,B,-359*q,-360*q,720*q,720*q);if(!arka)yuz(c,r,p,o.t,r.m[0]);c.restore();
 var k=R(this.S[0]*.6,-66*m.sy-Math.min(15,Math.abs(this.S[1])*.8)),hr=this.X[2]+kisa(this.S[2],-22,22)-6+this.sp;c.save();c.translate(k[0]+this.sp*.9,k[1]+Math.abs(this.sp)*.45);c.rotate(hr*Math.PI/180);c.scale(dx,1);if(dolu)c.drawImage(im,B,0,B,B,-358*q,-372*q,720*q,720*q);c.restore();
 if(!arka)degnek();
 if(o.el>0){var ex=(L[1][0]+L[5][0])/2,ey=(L[1][1]+L[5][1])/2,g=1-o.el;for(i=0;i<7;i++){var a=-Math.PI*(.02+.16*i),r0=26+34*g,r1=r0+20*(1-g)+4;cizgi(c,ex+Math.cos(a)*r0,ey+Math.sin(a)*r0,ex+Math.cos(a)*r1,ey+Math.sin(a)*r1,7*(1-g)+1.5,r.grav?r.i:r.t)}}
 if(o.z!==undefined)for(i=0;i<3;i++){var f=((o.z*.34+i/3)%1),b=9+15*f,X0=m.gx+92+46*f+9*Math.sin(f*9+i),Y0=m.gy-96-120*f;c.globalAlpha=Math.min(1,f*6)*(1-yum((f-.6)/.4))*(o.za||0);[[12,r.i],[5.5,r.grav?"#f4f6f0":"#fff"]].forEach(function(s){c.strokeStyle=s[1];c.lineWidth=s[0];c.beginPath();c.moveTo(X0-b/2,Y0-b/2);c.lineTo(X0+b/2,Y0-b/2);c.lineTo(X0-b/2,Y0+b/2);c.lineTo(X0+b/2,Y0+b/2);c.stroke()});c.globalAlpha=1}};
/* hangi anda hangi duruş */
function dongu(t){t=((t%DL)+DL)%DL;if(t>=DL+KD[0][0])t-=DL;return(bul(KD,t)||KD[KD.length-1])[1]}
function giris(t){return bul(KG,t)[1]}
function fir(t){var o=[5,12];for(var i=0;i<2;i++){var a=(o[i]-1)*BAR+6*E8-.04,b=a+E8*2.5;if(t>a&&t<b)return Math.cos(yum((t-a)/(b-a))*(i?3:2)*TAU/1)}return 1}
var CIRP=[];[2,4,8,16].forEach(function(o){CIRP.push((o-1)*BAR+6*E8,(o-1)*BAR+8*E8)});
function cirp(t){for(var i=0;i<CIRP.length;i++){var f=t-CIRP[i];if(f>=0&&f<.2)return 1-f/.2}return 0}
var AC_={BAR:BAR,E8:E8,DL:DL,TIK:TIK,KD:KD,KG:KG,Kukla:Kukla,dongu:dongu,giris:giris,fir:fir,cirp:cirp,poz:poz,DUR:DUR,UYKU:UYKU,ESNE:ESNE,BAS:BAS,RENK:RENK};
if(typeof module!=="undefined"){module.exports=AC_;return}
K.HESEF=AC_;
/* ---- sayfa ---- */
var D=document,EN=800,UST=610,mq=matchMedia("(prefers-reduced-motion:reduce)"),L=[],son=0,raf=0,rn=0;
var DEV=POZ_ISARET(1),DEV2=POZ_ISARET(-1),HEP=poz(AC,null,{y:-40,sq:.14,goz:"acik",agz:"bag",kas:-1}),SES=poz([[78,52],[150,78],[205,60],G],[[150,-170],[195,-105],[215,-20],G],{rot:7,x:8,goz:"acik",agz:"gul",kas:-.4,bak:[.9,-.75],a:-.72});
function POZ_ISARET(s){var el=[[232,96],[250,-10],[222,70],G],ob=[[96,-190],[205,-90],[215,0],G];return poz(s<0?el:ob,s<0?[[120,-170],[205,-90],[215,0],G]:el,{x:s*22,y:12,rot:s*13,goz:"acik",agz:"gul",kas:-.6,bak:[s*.95,.9],a:s>0?.75:null})}
/* sahip: ana.js. saat() şarkı anı (0 = ilk vuruş; ses yoksa null), hazir: ses iniyor */
AC_.saat=function(){return null};AC_.hazir=false;AC_.simdi=null;
var est=null,once=null,isT=-1e9,isP=null,isS=0,bos=0,uy=0;
/* yeni çalgı: şef döner, gösterir, göz kırpar */
AC_.goster=function(sol){isP=sol===0?HEP:sol===1?DEV2:DEV;isS=performance.now();isT=isS;bir()};
function zaman(dt){var r=AC_.saat();if(r===null){est=null;return null}if(est===null||Math.abs(r-est-dt)>.05)est=r;else{est+=dt;est+=(r-est)*.08}return est}
/* sessizken: b = sessizliğin kaçıncı saniyesi */
function sessiz(tur,b,g){if(AC_.hazir)return[DUR0,0];if(tur==="duz"){var c=b%26;if(c<5||b<5)return[BEK,0];if(c<7.2)return[SES,0];if(c<9)return[BEK,0];if(c<10.6)return[SES,0];if(c<13)return[BEK,0];if(c<14.6)return[ESNE,1];return[UYKU,1]}
 if(g)return b<.9?[DUR0,1]:b<2.3?[ESNE,1]:[b%11>9.6&&b>8?GOZ:UYKU,1];return[b%11>9.6?GOZ:UYKU,1]}
var DUR0=poz(HAZIR,[[104,-134],[195,-105],[215,-20],G],{goz:"acik",agz:"gul",kas:-.2}),BEK=poz([[196,-60],[222,-20],[210,60],G],[[112,-128],[195,-105],[215,-20],G],{goz:"acik",agz:"gul",kas:-.3}),GOZ={};for(var g_ in UYKU)GOZ[g_]=UYKU[g_];GOZ.goz="tek";GOZ.bak=[.5,-.4];
function Yer(c,tur,renk,q){this.c=c;this.x=c.getContext("2d");this.tur=tur;this.r=RENK[renk];this.k=new Kukla(tur);this.v=!tur_cag(c);this.gor=false;this.im=null;this.renk=renk;this.f=1;this.za=0;this.p=null;this.cag=c.closest(".cag");this.ilk=true;L.push(this)}
function tur_cag(c){return!!c.closest(".cag")}
Yer.prototype={
 acik:function(){return this.gor&&(!this.cag||this.cag.classList.contains("v"))},
 hedef:function(p,t,simdi){var y;if(p===null)y=null;else y=p<0?giris(p):dongu(p);
  var g=(t-isT)/1000;if(isP&&g>=0&&g<1.5&&(p===null||p>=0)){if(p===null&&g>1.25)return DUR0;return isP}return y},
 adimla:function(p,dt,t){var n=Math.max(1,Math.ceil(dt*240)),h=dt/n,b=(t-bos)/1000,s=p===null?sessiz(this.tur,b,uy):null,i,y;
  if(this.ilk){this.ilk=false;this.k.sifirla(p===null?s[0]:this.hedef(p,t));if(p!==null)for(i=0;i<160;i++)this.k.adim(p<0?giris(p-.66+i/240):dongu(p-.66+i/240),1/240)}
  for(i=1;i<=n;i++){y=this.hedef(p===null?null:p-dt+h*i,t);var agir=false;if(!y){y=s[0];agir=s[1]}this.k.adim(y,h,false,agir)}this.p=y;
  if(p===null&&!AC_.hazir){var nf=Math.sin(b*1.9);this.k.V[3]+=dt*nf*(s[1]?9:5);this.k.V[1]-=dt*nf*(s[1]?160:90)}
  this.za+=((p===null&&y===UYKU?1:0)-this.za)*Math.min(1,dt*3)},
 ciz:function(p,t){var w=this.c.clientWidth;if(!w)return;var d=Math.min(devicePixelRatio||1,2),W=Math.round(w*d);if(this.c.width!==W){this.c.width=W;this.c.height=W}
  if(!this.im){var self=this;this.im=new Image();this.im.onload=function(){self.c.classList.add("hz");bir()};this.im.src=AC_.yol+"img/sefp-"+this.renk+".webp"}
  if(!this.im.naturalWidth)return;var c=this.x,q=W/EN;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,W);c.setTransform(q,0,0,q,W/2,q*UST);
  if(this.tur==="asili"){var m=this.k.yer();c.strokeStyle="#e8ecff";c.lineWidth=5;c.beginPath();c.moveTo(0,-UST);c.quadraticCurveTo(m.gx*.4,-330,m.gx,m.gy-60);c.stroke()}
  this.k.ciz(c,{r:this.r,im:this.im,p:this.p,t:t/1000,don:p!==null&&p>=0?fir(p%DL):1,z:this.za>.02?t/1000:undefined,za:this.za,el:p!==null&&p>=0?cirp(p%DL):0})}};
function kare(t){raf=0;if(D.hidden||mq.matches){son=0;return}var ara=son?(t-son)/1000:0,p;son=t;rn++;
 if(ara>.5){L.forEach(function(y){y.ilk=true});ara=0}
 p=zaman(ara);AC_.simdi=p;if((p===null)!==(once===null)){if(p===null){bos=t;uy=1}else if(p>=0)L.forEach(function(y){y.k.V[1]-=500});once=p}
 var var_=false,agir=p===null&&!AC_.hazir&&t-isS>1700;
 L.forEach(function(y){if(!y.acik()){y.ilk=true;return}var_=true;y.adimla(p,ara||1/60,t);if(!agir||rn%2===0||!y.cz)y.ciz(p,t);y.cz=1});
 if(var_)bir()}
function bir(){if(!raf&&!D.hidden&&!mq.matches)raf=requestAnimationFrame(kare)}
AC_.bir=bir;AC_.yerler=L;
/* resmin yanına tuval konur; tuval çizene kadar ve hareket istenmiyorsa resim durur */
AC_.kur=function(yol){AC_.yol=yol;D.querySelectorAll("[data-sef]").forEach(function(e){var a=e.getAttribute("data-sef").split(" "),c=D.createElement("canvas");c.className="sefc sefc-"+a[0]+(a[1]==="gece"?" gc":"");c.setAttribute("aria-hidden","true");e.parentNode.insertBefore(c,e);var y=new Yer(c,a[0],a[1]);if(K.IntersectionObserver)new IntersectionObserver(function(l){y.gor=l[l.length-1].isIntersecting;if(y.gor)bir()}).observe(c);else y.gor=true});
 var cl=D.documentElement.classList;function s(){cl.toggle("sefli",!mq.matches);bir()}s();mq.addEventListener&&mq.addEventListener("change",s);D.addEventListener("visibilitychange",bir)};
})(typeof window==="undefined"?{}:window);
