/* Araçlar: her çekiş dev çakıdan bir araç açar; sonunda hepsi tavus kuşu gibi yelpaze olur */
ORUMCEK({ad:'araclar',once:'c-',O:OLCU,BIR:BIR,ek:{sari:'b-sari'},doku:['sari'],ses:'araclar-ses',golge:'116,62,0',sg:'90,10,50',kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,s,
A=[['kalem',-158,19.5,-4.6],['cetvel',-122,21,-2.3],['buyutec',-88,20.4,0],['firca',-52,21,2.3],['anahtar',-17,20,4.6]],Z=[CEK[0],CEK[1],CEK[2],TF,TF+.09];
function aci(i,t){var v=t-Z[i]+.03,q=M.yay(v,i<3?11:12,i<3?6:4.6),j,sal=0;for(j=i+1;j<5;j++)sal+=M.son(t-Z[j],17,6)*.05;return A[i][1]*Math.PI/180*q-sal}
function uc(i,t){var a=aci(i,t),L=A[i][2]*s*.93,o=ok(i);return[o[0]+Math.cos(a)*L,o[1]+Math.sin(a)*L]}
var hy=0;function ok(i){return[g.cx+A[i][3]*s,g.cy-1.2*s-hy]}
return{
olc:function(){var X=g.X,Y=g.Y,u=g.u;s=g.s=(g.dar?7.3:12)*u;g.zem=Y(g.dar?372:556);g.cx=X(g.dar?204:492);g.cy=g.zem-1.6*s;
  var p=g.dar?[X(76),Y(96)]:[X(146),Y(320)];g.d=[p,p,[p[0],p[1]+10*u],p]},
goz5:'acik',agz5:'gul',
poz:function(t,P){if(t<TF+1.05)return;var w=Math.sin(t*2.6);return P(3,[[196,-96],[222,-20],[196,66],null],[[132,-168],[110,46],[214,50],null],{y:-14+Math.abs(w)*-10,rot:w*5,goz:t%3.4>3?'kapali':'acik',agz:'dis',kas:-.8,bak:[.7,.35],a:-1.15,sq:.05+w*.03})},
tut:function(i){return i<3?[g.cx-A[0][2]*s*.6,g.cy-14*s]:[g.cx-A[0][2]*s*.8,g.cy-9*s]},
ciz:function(t){
  var u=g.u,i,j,h=g.el,kg=M.yay(t-.15,9,5),z=g.zem;hy=Math.max(0,M.son(t-TF,9,3))*26*u-(1-Math.min(1,kg))*260*u;
  M.zemin(function(x){return z-14*u},M.cik(k(0,1.1,t)),'sari');
  M.golge(g.cx,g.cy+5.4*s,19*s,.62*Math.min(1,kg)*(1-Math.max(0,hy)/90/u));
  c.save();c.beginPath();c.rect(-60,-60,g.W+120,g.cy+6.5*s+60);c.clip();
  var S=[4,3,0,1,2];for(j=0;j<5;j++){i=S[j];var o=ok(i),n=A[i][0],B=M.BIR[n];if(t<Z[i]-.05&&i>2)continue;res(n,o[0],o[1],s,null,B[2],aci(i,t),[1,1])}
  c.restore();
  /* ip: el -> açılan araçların uçları; açılmayanlar kabın içinde bekler */
  var P=[],son3=t<CEK[0]-.05?0:t<CEK[1]-.05?1:t<CEK[2]-.05?2:t<TF?3:5,q=[];for(i=0;i<Math.max(1,son3);i++)q.push(uc(i,t));
  P=M.parca(h,q[0],(1-M.gergin(t))*22*u,g.tg*.7);for(i=1;i<q.length;i++)P=P.concat(M.parca(q[i-1],q[i],(1-M.gergin(t))*(t>TF?16:9)*u,g.tg*.4));
  c.save();c.beginPath();c.rect(-60,-80,g.W+120,g.cy+80+1*s);c.clip();if(t>.4)M.hat(P);c.restore();
  res('cakigov',g.cx,g.cy-hy,s,null,null,M.son(t-TF,8,3)*.05+M.son(t-CEK[0],10,5)*.02+M.son(t-CEK[1],10,5)*.02+M.son(t-CEK[2],10,5)*.02);
  if(t>.4)for(i=0;i<q.length;i++){if(i<son3||(t>=Z[i]))M.dugum(q[i][0],q[i][1],g.w*1.5)}
  for(i=0;i<14&&t>TF;i++){var v=t-TF,a=-Math.PI*(.06+.88*(i+.5)/14),r=(280+70*M.rast(i))*(g.dar?.52:1)*u*M.cik(k(0,.8,v)),b=(5+6*M.rast(i+30))*u*M.yay(v-.05,9,4);if(b<=0)continue;var zf=g.zem+(18+22*M.rast(i+50))*u,dv=Math.max(0,v-.5-.25*M.rast(i+7)),ky=Math.min(zf,g.cy+Math.sin(a)*r*.98+420*u*dv*dv),kx=g.cx+Math.cos(a)*r+Math.sin(dv*5+i)*7*u*(ky<zf?1:0);if(ky>=zf&&Math.abs(kx-g.cx)<17*s)continue;M.leke(kx,ky,b*(g.dar?.7:1),i,ky>=zf?.5:1);c.fillStyle=['#19B8C4','#E8243A','#FFD02E','#1746C6','#F7F3EA'][i%5];c.fill()}
}}}});
