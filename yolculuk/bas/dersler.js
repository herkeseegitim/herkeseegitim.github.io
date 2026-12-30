/* Dersler: örümcek ipi makaradan çeker, fil çantasıyla yükselir, altından dersler çıkar */
ORUMCEK({ad:'dersler',once:'b-',O:OLCU,BIR:BIR,doku:['sari'],ses:'dersler-ses',golge:'116,62,0',sg:'4,12,70',kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,f,NS;
return{
olc:function(){
  var X=g.X,Y=g.Y,u=g.u;f=g.f=(g.dar?7.6:12.8)*u;g.zem=Y(g.dar?392:592);
  g.ex=X(g.dar?240:566);g.tk=f*1.18;g.R=2.42*g.tk*.98;g.ax=g.ex-g.R;g.ay=g.dar?Math.max(g.ust+30*u,Y(38)):Math.max(116,Y(142));
  g.as=Math.max(f*.8,(g.W-g.ax+20)/26);g.son=g.ay+(g.dar?46:52)*u;g.yer=g.zem+12*u-20*f;g.yuk=Math.max(40,g.yer-g.son);
  NS=g.dar?[['ekran',X(50),5.8],['pasta',X(136),5.8],['disli',X(342),6.6]]:[['ekran',X(262),9],['pasta',X(396),8.8],['disli',X(738),9]];
  var p=g.dar?[X(80),Y(150)]:[X(180),Y(322)];g.d=[p,p,[p[0],p[1]+10*u],p];
},
tut:function(){return[g.ax-g.R,g.ay]},goz5:'sikik',agz5:'dis',
poz:function(t,P){if(t<TF+1.5)return;var w=t*Math.PI/(M.E*4.5),a=Math.sin(w),b=Math.cos(w*2);return P(3,[[170+a*40,-150+b*24],[222,-30+a*18],[196,66],null],[[150+a*46,-160-b*22],[196,-62],[214,50],null],{y:-8+Math.abs(a)*-10,rot:a*6,goz:t%6<4.4?'kapali':'acik',agz:'gul',kas:-.7,bak:[.6,.8],a:-1.15+a*.7,sq:.04})},
ciz:function(t){
  var u=g.u,i,al=0,z=g.zem,v,ka=1-M.cik(k(0,.75,t)),kx=ka*(g.W-g.ax+80*u);
  for(i=0;i<3;i++)al+=M.yay(t-CEK[i]+.03,13,6.2)/3;var in_=M.yum(k(TF-.04,TF+.5,t));al*=1-in_;
  var ey=g.yer-g.yuk*al,h=g.el,kon=t-TF-.46,ezf=kon>0?Math.exp(-kon*6)*Math.cos(kon*15)*.16+Math.sin(t*3.02)*.012:0,sal=(1-in_)*(M.son(t-CEK[0],5.5,.9)*.05+M.son(t-CEK[1],5.5,.9)*.06+M.son(t-CEK[2],5.5,.9)*.07+Math.sin(t*1.3)*.012);
  res('kol',g.ax+kx,g.ay,g.as,7.4,2.1,0,null,g.kay>>1);
  /* ip: el -> makaranın solu -> üstünden -> filin kancası */
  var a=[g.ax+kx,g.ay],R=g.R,dx=a[0]-h[0],dy=a[1]-h[1],L=Math.hypot(dx,dy),yo=Math.atan2(dy,dx),of=Math.acos(Math.min(1,R/L)),b0=yo+Math.PI+of;
  while(b0>0)b0-=M.TAU;if(b0<-M.TAU*.75)b0+=M.TAU;
  var P=M.parca(h,[a[0]+Math.cos(b0)*R,a[1]+Math.sin(b0)*R],((1-M.gergin(t))*30+in_*34)*u,g.tg*.7).concat(M.yayN(a[0],a[1],R,b0,0),[[g.ex+kx,ey+4*u+20*f*ezf]]);
  M.zemin(function(x){return z},M.cik(k(0,1.15,t)),'sari');
  M.golge(g.ex+kx,z+10*u,f*(8.6-al*2.2),.62-al*.3);
  if(in_>=1)res('fil',g.ex+kx,ey+19.99*f,f,9.5,1.2,Math.sin(t*3.02)*.02,[1+ezf*.7,1-ezf]);else res('fil',g.ex+kx,ey,f,9.5,21.19,sal);M.hat(P);
  /* her çekişte çantadan bir ders fırlar; sonunda fil de yanlarına iner */
  for(i=0;i<3;i++){v=t-CEK[i]-.05;if(v<=0)continue;var N=NS[i],B=M.BIR[N[0]],s=N[2]*u,uc=k(0,.62,v),yer2=v-.62,x0=g.ex-1.2*f,y0=ey+6.5*f,b=.25+.75*M.cik(k(0,.45,v)),hx=x0+(N[1]-x0)*uc,hy=y0+(z+8*u-y0)*uc-Math.sin(uc*Math.PI)*(g.dar?70:120)*u-(yer2>0?Math.abs(Math.sin(yer2*8))*Math.exp(-yer2*4.6)*34*u:0),ez=yer2>0?Math.exp(-yer2*7)*Math.cos(yer2*16)*.24:0,don=uc<1?(1-uc)*(i===2?1:-1)*M.TAU*.9:Math.sin(t*1.7+i*2)*.02;
    M.golge(hx,z+4*u,B[0]*s*.5,.5*k(.4,1,uc));
    if(uc<1){c.save();c.translate(hx,hy-B[1]*s*.45*b);c.rotate(don);res(N[0],0,B[1]*s*.45*b,s*b,null,B[2],0);c.restore()}else res(N[0],hx,hy,s,null,B[2],don,[1+ez*.8,1-ez])}
  res('teker',a[0],a[1],g.tk,2.5,2.42,al*g.yuk/R);
}}}});
