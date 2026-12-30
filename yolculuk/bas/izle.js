/* İzle: ip makaranın çevresine sarılıdır, çekince film ilerler; sonunda vapur perdeden dışarı atlar */
ORUMCEK({ad:'izle',once:'c-',O:OLCU,BIR:BIR,ek:{pem:'g-pem',ay:'n-ay',fil:'b-fil',yil1:'n-yil1'},doku:['pem'],ses:'izle-ses',golge:'90,10,50',sg:'0,0,20',kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,s,ps;
return{
olc:function(){var X=g.X,Y=g.Y,u=g.u,d=g.dar;g.zem=Y(d?330:560);s=g.s=(d?5:7.7)*u;ps=g.ps=(d?5.3:9)*u;
  g.px=X(d?92:292);g.py=Y(d?408:596);g.ex=X(d?282:610);g.ey=Y(d?376:556);g.rx=g.px-9*s;g.ry=g.py-(15.6+5.6)*s;
  var p=d?[X(60),Y(92)]:[X(176),Y(236)];g.d=[p,p,[p[0],p[1]+8*u],p]},
bak:[.6,.8],goz5:'kapali',agz5:'gul',
poz:function(t,P){if(t<TF+.5)return;var v=t-TF,w=Math.sin(t*3.4);if(v<3.2)return P(3,[[196,-96],[222,-20],[196,66],null],[[132,-168],[196,-62],[214,50],null],{y:-14,rot:-6,goz:'acik',agz:'bag',kas:-1,bak:[.85,.95],a:-1.15,sq:.08});
  return P(3,[[190,-170+w*34],[222,-20],[196,66],null],[[132,-168],[196,-62],[214,50],null],{y:-6+Math.sin(t*1.5)*8,rot:-5+w*2,goz:t%4.6>4.3?'kapali':'acik',agz:'gul',kas:-.6,bak:[.8,.9],a:-1.15,sq:.05})},
tut:function(){return[g.rx+6*s,g.ry-3*s]},
ciz:function(t){
  var u=g.u,i,h=g.el,kg=M.yay(t-.12,9,5),z=g.zem,dy=(1-Math.min(1,kg))*300*u,don=0,yan=0,v;
  for(i=0;i<3;i++){don+=M.cik(k(CEK[i]-.04,CEK[i]+.8,t))*3.4;yan+=[1,0,0][i]*M.yay(t-CEK[i]+.02,12,7)}don+=M.cik(k(TF-.04,TF+1.6,t))*9+Math.max(0,t-TF)*.5;
  var kare=t<CEK[1]?0:t<CEK[2]?1:2,tk=[CEK[0],CEK[1],CEK[2]][kare],kay=M.cik(k(tk,tk+.32,t)),r=7.1*s,kp=M.yay(t-.42,9,5.5);
  /* ikinci renk: ışık huzmesi */
  var lx=g.px+10.4*s,ly=g.py-8.6*s,ex=g.ex,ey=g.ey-17.6*ps,yk=13.5*ps;
  function isik(on){if(yan<=.01||!!on!==!!g.dar)return;var q=Math.min(1.06,yan),ti=1+.012*Math.sin(t*31);
    {var sx=ex-16.6*ps;M.yirtik([[lx,ly-1.8*s],[lx+(sx-lx)*q,ly-1.8*s+(ey-11.4*ps*ti-ly+1.8*s)*q],[lx+(sx+3*ps-lx)*q,ly-1.8*s+(ey-11.4*ps*ti-ly+1.8*s)*q],[lx+(sx+3*ps-lx)*q,ly+1.8*s+(ey+11.2*ps*ti-ly-1.8*s)*q],[lx+(sx-lx)*q,ly+1.8*s+(ey+11.2*ps*ti-ly-1.8*s)*q],[lx,ly+1.8*s]],'#FFD02E',2*u)}
    for(i=0;i<9;i++){var a=(t*.06+M.rast(i))%1,b=M.rast(i+20)*2-1;if(a>q)continue;M.leke(lx+(ex-(16*ps)-lx)*a,ly+(ey-ly)*a+b*yk*a*.7,(2+3*M.rast(i+9))*u,i);c.fillStyle='rgba(255,244,190,.8)';c.fill()}}
  isik(0);
  M.zemin(function(x){return z},M.cik(k(0,1.1,t)),'pem',{isik:'rgba(255,240,245,.06)',ust:'rgba(0,0,30,.3)'});isik(1);
  /* perde */
  c.save();c.beginPath();c.rect(-60,-60,g.W+120,Math.max(g.ey,g.py)+60+3*s);c.clip();
  M.golge(g.ex,g.ey+.4*ps,21*ps,.55*Math.min(1,kp));
  var bo=g.ey-7.2*ps+dy;c.save();c.beginPath();c.rect(-60,bo,g.W+120,g.H);c.clip();res('perde',g.ex,g.ey+dy,ps,null,2);c.restore();
  /* perde alttaki çubuktan yukarı açılır */
  c.save();c.beginPath();c.rect(-60,-60,g.W+120,bo+60.5);c.clip();res('perde',g.ex,g.ey+dy+(1-Math.min(1,kp))*22.6*ps,ps,null,2,0,[1,kp>.98?1+M.son(t-TF,16,4)*.05:1]);c.restore();
  if(yan>.8){var gx=16.4*ps,gy=10.9*ps,P=[[-gx,-gy],[gx,-gy],[gx,gy],[-gx,gy]].map(function(p){return[ex+p[0],ey+p[1]]}),R=['#19B8C4','#FF9FB9','#1746C6'];
    c.save();M.yirtik(P,'#FFD02E',1.6*u);c.clip();
    for(i=Math.max(0,kare-1);i<=kare;i++){var ox=i===kare?(1-kay)*gx*2.1:-kay*gx*2.1;c.save();c.translate(ox,0);c.fillStyle=R[i];c.fillRect(ex-gx*1.03,ey-gy*1.1,gx*2.06,gy*2.2);
      if(i===0){res('yil1',ex-9*ps,ey-4*ps,ps*.42,6,6,t*.3);res('yil1',ex+10*ps,ey-6*ps,ps*.34,6,6,-t*.3);res('ay',ex+Math.sin(t*1.2)*ps,ey+.6*ps+Math.sin(t*2)*.3*ps,ps*.86,10,10,Math.sin(t*1.4)*.1)}
      if(i===1)res('fil',ex+Math.sin(t*2.3)*1.2*ps,ey+10.6*ps+Math.abs(Math.sin(t*5))*-.8*ps,ps*1.2,null,1.2,Math.sin(t*5)*.05);
      if(i===2){c.fillStyle='#FFD02E';M.leke(ex+9*ps,ey-5*ps,3.4*ps,2);c.fill();if(t<TF)res('vapur',ex-(1-kay)*3*ps,ey+6.5*ps,ps*.62,null,3,Math.sin(t*2.6)*.05);
        c.fillStyle='#19B8C4';c.beginPath();c.moveTo(ex-gx*1.1,ey+gy*1.2);for(var x=-12;x<=12;x++)c.lineTo(ex+gx*x/11,ey+5.8*ps+Math.sin(x*1.1+t*4)*.7*ps);c.lineTo(ex+gx*1.1,ey+gy*1.2);c.closePath();c.fill()}
      c.restore()}
    c.restore()}
  /* projeksiyon ve makara */
  M.golge(g.px,g.py-.3*s,17*s,.6*Math.min(1,kg));
  res('proj',g.px,g.py+dy,s,null,3,M.son(t-CEK[0],16,6)*.03+M.son(t-CEK[1],16,6)*.03+M.son(t-CEK[2],16,6)*.03+M.son(t-TF,20,3)*.04);
  var rx=g.rx,ry=g.ry+dy;res('reel',rx,ry,s,null,null,-don);
  var dx=rx-h[0],dy2=ry-h[1],L=Math.hypot(dx,dy2),ya=Math.atan2(dy2,dx),of=Math.acos(Math.min(1,r*.72/L)),b0=ya+Math.PI-of*(h[0]<rx?-1:1);
  if(t>.35)M.hat(M.parca(h,[rx+Math.cos(b0)*r*.72,ry+Math.sin(b0)*r*.72],(1-M.gergin(t))*22*u,g.tg*.6).concat(M.yayN(rx,ry,r*.72,b0,b0+(h[0]<rx?1:-1)*5.2)));
  c.restore();
},
on:function(t){                                         /* vapur perdeden atlar: en öne */
  if(t<TF)return;var v=t-TF,u=g.u,q=k(0,.75,v),e=M.yum(q),x0=g.ex,y0=g.ey-(17.6-6.5)*g.ps,x1=g.X(g.dar?276:596),y1=g.Y(g.dar?430:640),b=g.ps*.62+(g.dar?7.6*u:13*u-g.ps*.62)*M.yay(v,g.dar?7:7,5),x=x0+(x1-x0)*e,y=y0+(y1-y0)*e-Math.sin(q*Math.PI)*190*u*(g.dar?.5:1);
  if(g.dar)b=g.ps*.62+(7.4*u-g.ps*.62)*M.yay(v,7,5);
  if(q>.6)M.golge(x,g.Y(g.dar?428:640),b*13*k(.6,1,q),.6*k(.6,1,q));
  M.res('vapur',x,y,b,null,3,-.32*Math.sin(q*Math.PI)+(q>=1?M.son(v-.75,9,2.4)*.09+Math.sin(v*1.6)*.02:0),[1,1]);
}}}});
