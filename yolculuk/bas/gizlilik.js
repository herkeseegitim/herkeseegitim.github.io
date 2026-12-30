/* Gizlilik: örümcek dev gözün kapağını jaluzi gibi üç çekişte indirir, göz bir daha aralanır, sonunda "sus" der */
ORUMCEK({ad:'gizlilik',once:'g-',O:OLCU,BIR:BIR,doku:['tur'],ses:'gizlilik-ses',golge:'2,58,84',sg:'90,10,50',kuyruk:3,kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,E=M.E;
var N=null;function kapan(t){var i,S=[0,.35,.69,.93],a=0;for(i=0;i<3;i++)a+=(S[i+1]-S[i])*M.yay(t-CEK[i]+.03,12,7);
  a-=.045*(k(CEK[0]+.3,CEK[1]-.25,t)-k(CEK[1]-.08,CEK[1],t))+.045*(k(CEK[1]+.3,CEK[2]-.25,t)-k(CEK[2]-.08,CEK[2],t));
  a-=.3*M.yum(k(TF-3*E,TF-1.2*E,t))*(1-k(TF-.05,TF+.02,t));a+=.09*M.yay(t-TF+.03,14,7);return Math.max(0,Math.min(1,a))}
function uc(kp){return g.cy-g.r*Math.cos((18+94*kp)*Math.PI/180)}
return{
olc:function(){
  var X=g.X,Y=g.Y,u=g.u;g.zem=Y(g.dar?394:590);g.r=(g.dar?103:186)*u;g.cx=X(g.dar?246:528);g.cy=g.zem+14*u-g.r*.98;
  var p=g.dar?[X(72),Y(104)]:[X(165),Y(330)];g.d=[p,p,[p[0],p[1]+14*u],p];
},
bak:[.9,.1],
tut:function(){return[g.cx-g.r*.45,g.cy-g.r*.3]},
poz:function(t,P){if(t<TF+1.05)return;
  var w=Math.sin(t*2.1);return P(3,[[196,-96],[9,33],[196,66],N],[[132,-168],[196,-62],[214,50],N],{y:-8+Math.sin(t*1.5)*6,rot:-5+w*2,goz:t%4.2>4?'kapali':(t%6<3?'acik':'tek'),agz:'nokta',kas:-.7,bak:[.12,.1],a:-1.15,sq:.05})},
ciz:function(t){
  var r=g.r,u=r/9,U=g.u,kg=M.yay(t-.1,7.5,4.2),kp=kapan(t),cx=g.cx,cy=g.cy+(1-kg)*r*(kg>1?.5:2.6),tb=g.zem+14*U,i,vv=0,v,h=g.el;
  for(i=0;i<3;i++){v=t-CEK[i];if(v>0)vv+=M.son(v,15,5)*.035}vv+=M.son(t-TF,14,4)*.06;
  var tit=k(CEK[0]+.25,CEK[1]-.3,t)*(1-k(CEK[1]-.1,CEK[1],t))+k(CEK[1]+.25,CEK[2]-.3,t)*(1-k(CEK[2]-.1,CEK[2],t))+k(TF-3*E,TF-2*E,t)*(1-k(TF-.05,TF,t));
  var zy=g.zem+6*U,vb=t>TF?Math.min(1,(t-TF)/.7):0;
  M.zemin(function(x){var d=Math.abs(x-cx)/r;return zy-Math.exp(-Math.pow((g.W-x)/(g.W*.1),2))*r*(g.dar?.2:.4)-(vb&&vb<1?Math.exp(-Math.pow((d-1.05-vb*3)/.5,2))*Math.sin(vb*Math.PI)*24*U:0)},M.cik(k(0,1.1,t)),'tur',{isik:'rgba(215,255,250,.05)',ust:'rgba(150,20,80,.2)'});
  if(kg>.02)M.golge(cx,tb-r*.02,r*1.12*Math.min(1,kg),.85);
  c.save();c.beginPath();c.rect(0,-80,g.W,tb+80+(kg>=.97?r*.5:0));c.clip();
  c.translate(cx+Math.sin(t*47)*r*.008*tit,tb);c.scale(1-vv*.7,1+vv+(t>TF+1?Math.sin(t*1.7)*.008:0));c.translate(-cx,-tb);
  res('ak',cx,cy,u);
  if(kp<.985){
    var hx=g.gb[0],hy=g.gb[1];if(tit>.4&&Math.sin(t*9)>.55){hx=g.W/2;hy=g.H*1.3}
    var dx=hx-cx,dy=hy-cy,L=Math.hypot(dx,dy)||1,m=Math.min(1,L/(r*2.2))*r*.44*k(.1,.6,t),ix=cx+dx/L*m,iy=cy+dy/L*m*.86+r*.06*kp,ez=Math.sqrt(1-Math.pow(Math.min(.8,m/r*.95),2)),a=Math.atan2(iy-cy,ix-cx),bo=1.12-.24*tit;
    c.save();c.beginPath();c.ellipse(cx,cy,r*1.03,r*.97,0,0,7);c.clip();
    c.save();c.translate(ix,iy);c.rotate(a);c.scale(ez,1);c.rotate(-a);res('iris',0,0,u*1.12);res('bebek',dx/L*m*.05,dy/L*m*.05,u*1.12*bo);c.restore();
    var ky=uc(kp)-g.cy+cy;c.translate(0,r*.1);c.beginPath();c.moveTo(cx-r*1.2,cy-r*1.4);c.lineTo(cx-r*1.05,cy);c.quadraticCurveTo(cx-r*.92,(ky-cy)*1.18+cy,cx,ky+(ky-cy)*.05);c.quadraticCurveTo(cx+r*.92,(ky-cy)*1.18+cy,cx+r*1.05,cy);c.lineTo(cx+r*1.2,cy-r*1.4);c.closePath();c.fillStyle='rgba(20,27,90,.2)';c.fill();c.restore();
  }
  res('alt',cx,cy,u,null,null,0,null,kp<.35?0:kp<.75?1:2);
  var ki=Math.round(kp*6*.999-.3),ka=ki<=0?g.kay:ki>=6?9+g.kay:3+ki;res('kapak',cx,cy,u,null,null,0,null,ka);
  c.restore();
  /* ip kapağın kirpik ortasına bağlı */
  var ux=cx-r*.12,uy=uc(kp)-g.cy+cy+r*(kp<.6?-.02:.05);g.uc=[ux,uy];
  if(t>.35){M.iplik(h,[ux,uy],(1-M.gergin(t))*26*U*(t>TF?.5:1),g.tg*.7);M.dugum(ux,uy,g.w*1.5)}
}}}});
