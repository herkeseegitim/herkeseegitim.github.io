/* Atasözleri: damlaya damlaya göl olur. İp bulutu sıkar, her çekişte bir damla düşer, göl yükselir */
ORUMCEK({ad:'sozler',once:'c-',O:OLCU,BIR:BIR,ek:{kobalt:'n-kobalt',sari:'b-sari'},doku:['kobalt','sari'],ses:'sozler-ses',golge:'6,20,90',sg:'20,30,80',kuyruk:3.2,kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,s,DU=.42,KOL=[-.15,13];
function gol(t){var i,q=0,S=[.13,.14,.14];for(i=0;i<3;i++)q+=S[i]*M.yay(t-CEK[i]-DU,8,3.4);q+=.59*M.yay(t-TF-.3,5,2.6);return q}
function yuz(x,t){var i,d=0,v;for(i=0;i<4;i++){v=t-(i<3?CEK[i]:TF-.1)-DU;if(v>0&&v<2.2){var m=Math.abs(x-g.bx)/g.u;d+=Math.exp(-Math.pow((m-v*420)/70,2))*Math.exp(-v*1.8)*(i<3?17:12)}}return g.y0+(g.y1-g.y0)*gol(t)-d*g.u}
return{
olc:function(){var X=g.X,Y=g.Y,u=g.u,d=g.dar;s=g.s=(d?6.6:11.4)*u;g.bx=X(d?262:600);g.by=Y(d?102:236);g.y0=Y(d?418:662);g.y1=Y(d?302:512);g.kn=Y(d?374:592);g.dp=(d?48:74)*u;g.ck=(d?84:170)*u;
  var p=d?[X(68),Y(96)]:[X(236),Y(300)];g.d=[p,p,[p[0],p[1]+8*u],p]},
bak:[.9,.1],goz5:'sikik',agz5:'o',
poz:function(t,P){if(t<TF+1.2)return;var w=Math.sin(t*1.6);return P(3,[[196,-96],[222,-20],[196,66],null],[[132,-168],[196,-40],[214,50],null],{y:-4+w*9,rot:10+w*3,goz:t%5>4.6?'kapali':'acik',agz:'gul',kas:-.7,bak:[.45,1],a:-1.15,sq:.04})},
tut:function(){return[g.bx-15*s,g.by]},
ciz:function(t){
  var u=g.u,i,v,h=g.el,kg=M.yay(t-.1,7,4.2),sik=0,ko=1;
  for(i=0;i<3;i++){v=t-CEK[i]+.04;sik+=v>0?Math.exp(-v*2.6)*(1-Math.exp(-v*40))*1:0}ko=1-.07*(k(CEK[0],CEK[0]+.3,t)+k(CEK[1],CEK[1]+.3,t)+k(CEK[2],CEK[2]+.3,t));
  var pat=t>TF?1:0,pw=M.cik(k(TF,TF+.5,t)),kf=k(TF-2*M.E,TF-.03,t)*(1-pat),x=g.bx+Math.sin(t*.8)*5*u,y=g.by+Math.sin(t*1.1)*5*u-(1-Math.min(1,kg))*330*u,sx=(1-sik*.2)*ko*(1+kf*.12)*(1-pat*.3*pw),sy=(1+sik*.1)*ko*(1+kf*.16)*(1-pat*.3*pw);
  if(pat)y-=26*u*pw;
  var yz=function(X){return yuz(X,t)},ye=yz(g.bx);
  /* ördek, kayık: gölün üstünde */
  function yuzen(n,X,b,bas,yan){v=t-bas;if(v<=0)return;var B=M.BIR[n],q=M.yay(v,6.5,3.4),z=yz(X),eg=(yz(X+30*u)-yz(X-30*u))/(60*u);res(n,X+Math.sin(t*.7+yan)*7*u,z+(1.3+(1-q)*B[1]*1.15)*b,b,null,B[2],Math.atan(eg)*.8+Math.sin(t*1.9+yan)*.045)}
  /* damlalar */
  c.save();
  for(i=0;i<3;i++){v=t-CEK[i];if(v<=0||v>DU)continue;var q=v/DU,dy=g.by+(7+((ye-g.by)/s-11.5)*q*q)*s;res('damla',g.bx+(i-1)*3*s*(1-q),dy,s*.8*Math.min(1,v*14),null,null,0,[1-.12*q,1+.2*q])}
  if(pat)for(i=0;i<16;i++){var vx=(M.rast(i+3)*2-1)*(g.dar?130:230)*u,vy=-(10+90*M.rast(i+11))*u*(g.dar?.6:1),w=t-TF,X=g.bx+vx*w,Y=g.by+vy*w+640*u*w*w*(g.dar?.75:1);if(Y>yz(X)+20*u||w>1.6)continue;res('damla',X,Y,s*(.22+.26*M.rast(i+40)),null,null,Math.atan2(-vx,-(vy+1280*u*w))+Math.PI)}
  c.restore();
  var ip=null;yuzen('kayik',g.dar?g.X(186):g.X(410),(g.dar?6.6:11.5)*u,TF+.45,1);
  yuzen2();
  /* çukur kumda: ilk damla su birikintisi olur, sonra göl taşar */
  var kum=function(X){var m=(X-g.bx)/g.ck;return g.kn+g.dp*Math.exp(-m*m*m*m)*1+(t>TF?M.cik(k(TF+.2,TF+1.2,t))*(g.dar?34:58)*u*(1-Math.exp(-m*m*m*m)):0)};
  if(t>CEK[0]+DU-.05)M.zemin(function(X){return yz(X)},1,'kobalt',{isik:'rgba(190,215,255,.06)',ust:'rgba(23,70,198,.16)'});
  M.zemin(kum,M.cik(k(0,1.1,t)),'sari',{ust:'rgba(116,62,0,.2)'});
  function yuzen2(){v=t-TF-.32;if(v<=0)return;var n='ordek',b=(g.dar?7.6:12.5)*u,X=g.dar?g.X(308):g.X(640),B=M.BIR[n],q=M.yay(v,6.5,3.4),z=yz(X);c.save();res(n,X+Math.sin(t*.7)*9*u,z+(3.6+(1-q)*B[1]*1.1)*b,b,null,B[2],Math.sin(t*1.9)*.05);c.restore()}
  /* balık: bir kez kavis çizer */
  v=(t-TF-.75)%6.4;if(t>TF+.75&&v<1.15){var f=v/1.15,X=g.dar?g.X(256)+(f-.5)*50*u:g.X(530)+(f-.5)*110*u,Y=yz(X)+20*u-Math.sin(f*Math.PI)*(g.dar?130:210)*u;c.save();c.beginPath();c.rect(0,-60,g.W,yz(X)+60+4*u);c.clip();res('balik',X,Y,(g.dar?5:8.4)*u,null,null,-.9+f*1.9);c.restore()}
  /* sıçrama */
  for(i=0;i<3;i++){v=t-CEK[i]-DU;if(v>0&&v<.75)for(var j=0;j<11;j++){var a=-Math.PI*(.1+.8*(j+M.rast(j+i*5)-.5)/10),V=(110+270*M.rast(i*9+j))*u*(g.dar?.7:1);X=g.bx+Math.cos(a)*(16*u+V*v*1.6);Y=ye+Math.sin(a)*V*v*2.4+620*u*v*v;if(Y<ye+6*u)res('damla',X,Y,s*(.16+.3*M.rast(j+i*7))*(1-v*.5),null,null,Math.atan2(-Math.cos(a)*1.6,-(Math.sin(a)*2.4+1240*u*v/V))+Math.PI)}}
  /* atasözü, gölün üstüne yazılır */
  v=t-TF-1;if(v>0){var YZ=M.dil==='en'?'Drop by drop, it becomes a lake.':'Damlaya damlaya göl olur.',bo=(g.dar?20:30)*u,ob;c.save();c.font='700 '+bo+'px BG,sans-serif';c.fillStyle='#fff';c.textBaseline='alphabetic';ob=c.measureText(YZ).width;var x0=g.dar?g.W/2-ob/2:g.X(770)-ob,ta=yz(x0+ob/2)-g.y1;for(i=0;i<YZ.length;i++){var q=M.cik(k(i*.035,i*.035+.5,v));c.globalAlpha=q;c.fillText(YZ[i],x0,g.y1+ta+(g.dar?37:52)*u+(1-q)*16*u+Math.sin(t*1.6+x0*.02)*2.2*u);x0+=c.measureText(YZ.slice(0,i+1)).width-c.measureText(YZ.slice(0,i)).width}c.restore()}
  /* bulut ve belindeki kement */
  M.golge(g.bx,ye+20*u,13*s*sx,.28*Math.min(1,kg));
  var ge=(1-M.gergin(t))*22*u,Bx=x,By=y,rw=11.6*s*sx,kn=[Bx-rw,By+.6*s];
  if(t>.3&&!pat){c.save();c.globalAlpha=1;M.hat(M.yayN(0,0,1,0,0).map(function(){return kn}).concat(yari(Bx,By,rw,-1.9*s)));c.restore()}
  res('bulut',Bx,By,s,null,null,M.son(t-TF,12,3)*.08+sik*.03*Math.sin(t*50),[sx,sy]);
  function yari(X,Y,r,e){var P=[],m;for(m=0;m<=16;m++){var a=Math.PI-Math.PI*m/16;P.push([X+Math.cos(a)*r,Y+.6*s+Math.sin(a)*e])}return P}
  if(t>.3){if(!pat){M.hat(yari(Bx,By,rw,2.3*s));M.iplik(h,kn,ge,g.tg*.7);M.dugum(kn[0],kn[1],g.w*1.6)}
    else{var w=t-TF,bk=(g.dar?6.6:11.5)*u,KX=(g.dar?g.X(186):g.X(410))+Math.sin(t*.7+1)*7*u,KB=M.BIR.kayik,kq=M.yay(w-.45,6.5,3.4),dx=KX+KOL[0]*bk+Math.sin(t*1.9+1)*-.045*KOL[1]*bk,dy=yz(KX)+(1.3+(1-kq)*KB[1]*1.15-KOL[1])*bk,a=M.yum(k(.35,1.05,w)),
      sx0=h[0]+(kn[0]-h[0])*.3,sy0=h[1]+(kn[1]-h[1])*(1-k(0,.5,w))+k(0,.8,w)*70*u,ux=sx0+(dx-sx0)*a,uy=sy0+(dy-sy0)*a-Math.sin(a*Math.PI)*60*u;
      M.hat(M.parca(h,[ux,uy],(12+20*a)*u,M.son(w,20,3)*20*u+Math.sin(t*1.8)*3*u));M.dugum(ux,uy,g.w*1.5)}}
}}}});
