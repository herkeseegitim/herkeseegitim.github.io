/* Filmler: ip kadife perdeyi üç çekişte açar; karanlıkta gözler kırpışır, ışık yanınca bütün oyuncular selam verir */
ORUMCEK({ad:'filmler',once:'c-',O:OLCU,BIR:BIR,ek:{sari:'b-sari',fil:'b-fil',ekran:'b-ekran',disli:'b-disli',pasta:'b-pasta'},doku:['sari'],ses:'filmler-ses',golge:'116,62,0',sg:'0,60,70',kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,s,KD;
return{
olc:function(){var X=g.X,Y=g.Y,u=g.u,d=g.dar;s=g.s=(d?6.3:11.4)*u;g.cx=X(d?244:532);g.zem=Y(d?352:566);g.yer=g.zem+6*u;g.gen=21.2*s;g.boy=30*s;g.ip=g.yer-25.2*s;
  /* oyuncular: ad, yer, birim boy, sıra */
  KD=[['ekran',-14.6,.62,1],['ordek',-7.6,.68,2],['fil',.6,.92,0],['pasta',8,.62,3],['disli',14.4,.66,4]];
  var p=d?[X(56),Y(76)]:[X(128),Y(286)];g.d=[p,p,[p[0],p[1]+10*u],p]},
bak:[.9,.5],goz5:'acik',agz5:'gul',
tut:function(){return[g.cx-g.gen,g.ip]},
poz:function(t,P){if(t<TF+1.05)return;var v=(t-TF-1.05)%5.2,e=v<1.5?Math.sin(v/1.5*Math.PI):0;return P(3,[[196-60*e,-96+90*e],[222,-20],[196,66],null],[[132+40*e,-168+70*e],[196,-62],[214,50],null],{y:-10+e*26,rot:e*20,goz:e>.35?'kapali':'acik',agz:'gul',kas:-.8,bak:[.7,.3],a:-1.15+e*1.5,sq:.05-e*.1})},
ciz:function(t){
  var u=g.u,i,h=g.el,z=g.zem,kg=M.yay(t-.1,8,5),dy=-(1-Math.min(1,kg))*g.boy*1.15,ac=0,v,S=[.2,.22,.5],yan=M.cik(k(CEK[2]+.12,CEK[2]+.42,t)),cx=g.cx,G=g.gen;
  for(i=0;i<3;i++)ac+=S[i]*M.yay(t-CEK[i]+.03,8.5,4.6);ac=Math.max(0,Math.min(1.04,ac));
  M.zemin(function(x){return z},M.cik(k(0,1.1,t)),'sari');
  M.golge(cx,g.yer+5*u,G*1.16,.6*Math.min(1,kg));
  /* sahnenin içi: gece, sonra spot ışığı */
  c.save();var K=[[cx-G,g.yer-g.boy+dy],[cx+G,g.yer-g.boy+dy],[cx+G,g.yer+dy],[cx-G,g.yer+dy]];M.yirtik(K,'#141B4A',1.6*u);c.clip();
  if(yan>0){c.globalAlpha=yan;c.fillStyle='#FF9FB9';c.fillRect(cx-G*1.1,g.yer-g.boy*1.1,G*2.2,g.boy*1.2);c.globalAlpha=1;
    for(i=0;i<9;i++){var a0=-Math.PI*(i*2+.5)/18-t*.12*0,a1=-Math.PI*(i*2+1.5)/18,R=G*1.9;M.yirtik([[cx,g.yer-6*s],[cx+Math.cos(a0)*R,g.yer-6*s+Math.sin(a0)*R],[cx+Math.cos(a1)*R,g.yer-6*s+Math.sin(a1)*R]],'rgba(255,208,46,'+.85*yan+')',1.2*u)}
    c.fillStyle='#8a3b1c';M.yirtik([[cx-G*1.05,g.yer-3.4*s],[cx+G*1.05,g.yer-3.4*s],[cx+G*1.05,g.yer+2*s],[cx-G*1.05,g.yer+2*s]],'rgba(23,70,198,'+yan+')',1.3*u)}
  for(i=0;i<5;i++){var o=KD[i],B=M.BIR[o[0]],b=o[2]*s,x=cx+o[1]*s,sr=o[3],zp=yan>0?Math.max(0,Math.sin((t-CEK[2]-.2-sr*.09)*7))*Math.exp(-Math.max(0,t-CEK[2]-.2-sr*.09)*2.2)*26*u:0,
      e=(t-TF-.1-sr*.1)%5.2,sel=t>TF+.1+sr*.1&&e<1.1?Math.sin(e/1.1*Math.PI):0,yy=g.yer-(i%2?1.2:2.6)*s-zp;
    if(yan>.02){c.globalAlpha=yan;M.golge(x,yy+2*u,B[0]*b*.55,.5,'20,20,80');c.globalAlpha=yan;res(o[0],x,yy,b,null,B[2],(o[1]<0?1:-1)*sel*.2+Math.sin(t*1.6+i*1.7)*.02,[1+sel*.1,1-sel*.17]);c.globalAlpha=1}
    /* karanlıkta yalnız gözler */
    if(yan<1&&ac>.03){var kr=(t*1.3+i*.37)%1.6<.12?.12:1,gy=yy-B[1]*b*.62,gx=x,gr=1.05*s;c.globalAlpha=(1-yan)*Math.min(1,ac*6);for(var m=-1;m<2;m+=2){c.fillStyle='#fff';c.beginPath();c.ellipse(gx+m*gr*1.05,gy,gr,gr*1.15*kr,0,0,7);c.fill();if(kr>.5){var dx=h[0]-gx,dd=h[1]-gy,L=Math.hypot(dx,dd)||1;c.fillStyle='#141B4A';c.beginPath();c.arc(gx+m*gr*1.05+dx/L*gr*.4,gy+dd/L*gr*.4,gr*.5,0,7);c.fill()}}c.globalAlpha=1}}
  c.restore();
  /* perde: iki yarım, kenara toplanır */
  var en=1-.74*ac,dal=0;for(i=0;i<3;i++)dal+=M.son(t-CEK[i],7,2.6)*.03;
  c.save();c.beginPath();c.rect(-60,-80,g.W+120,g.yer+80+3*u);c.clip();
  for(i=-1;i<2;i+=2){c.save();c.translate(cx+i*G,g.yer+1.2*s+dy);c.scale(-i*en*(G/(21*s)),1);c.transform(1,0,dal*(1-ac*.4),1,0,0);res('kadife',0,0,s,1.2,1,0,[1,1]);c.restore()}
  c.restore();
  /* tek ip: el -> sol makara -> kornişin üstünden perdelerin ortasına */
  var y0=g.ip+dy,xa=cx-G,sol=cx-G+G*en,sag=cx+G-G*en;
  var P=M.parca(h,[xa,y0],(1-M.gergin(t))*26*u,g.tg*.7).concat(M.parca([xa,y0],[sol,y0],3*u+(1-M.gergin(t))*3*u,g.tg*.3),M.parca([sol,y0],[sag,y0],(8+40*(1-M.gergin(t))*ac)*u,g.tg*.4));
  if(t>.35){M.hat(P);M.dugum(sol,y0,g.w*1.5);M.dugum(sag,y0,g.w*1.5)}
  res('kornis',cx,g.yer-27.4*s+dy,s*.98,null,1,M.son(t-TF,9,4)*.012);
  if(t>.35)M.dugum(xa,y0,g.w*1.5);
}}}});
