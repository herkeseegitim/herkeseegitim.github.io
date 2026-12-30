/* Hakkında: yumak yuvarlanır, tek ip arkasında el yazısıyla selam yazar, sonunda kalp olur */
ORUMCEK({ad:'hakkinda',once:'c-',O:OLCU,BIR:BIR,ek:{pem:'g-pem'},doku:['pem'],ses:'hakkinda-ses',golge:'150,60,0',sg:'120,60,0',kuyruk:3,kur:function(M){
var g=M.g,c=M.c,k=M.k,CEK=M.CEK,TF=M.TF;
var H={
m:[1.85,[[0,.05],[.22,.7],[.42,1],[.55,.75],[.55,0],[.6,.35],[.82,.92],[1.02,.98],[1.1,.7],[1.1,0],[1.15,.35],[1.36,.92],[1.56,.98],[1.64,.68],[1.64,.2],[1.76,0]]],
e:[.95,[[0,.1],[.3,.34],[.62,.66],[.55,.96],[.28,.94],[.12,.55],[.2,.1],[.5,-.02],[.8,.12]]],
r:[1.05,[[0,.3],[.16,.72],[.28,1.12],[.38,.9],[.62,.88],[.66,.6],[.62,.2],[.78,-.02]]],
h:[1.3,[[0,.15],[.36,.95],[.6,1.8],[.48,2.22],[.3,1.95],[.24,1],[.22,0],[.3,.45],[.55,.92],[.8,.88],[.86,.5],[.88,.12],[1.05,-.02]]],
a:[1.28,[[0,.15],[.4,.72],[.82,.92],[.5,1],[.2,.78],[.1,.38],[.3,0],[.62,.2],[.88,.9],[.86,.3],[1,-.02]]],
b:[1.12,[[0,.15],[.36,.95],[.56,1.8],[.44,2.22],[.26,1.95],[.22,1],[.26,.2],[.52,-.02],[.82,.2],[.86,.66],[.66,.92],[.52,.74],[.78,.66]]],
l:[.82,[[0,.15],[.36,.95],[.56,1.8],[.44,2.22],[.26,1.95],[.24,.8],[.34,.1],[.58,-.02]]],
o:[1.2,[[0,.2],[.34,.76],[.66,.98],[.36,.96],[.12,.56],[.26,.06],[.62,0],[.84,.42],[.68,.92],[.7,.8],[.98,.84]]],
k:[1.75,[[0,.3],[.5,.1],[.98,-.1],[1.5,.45],[1.72,.95],[1.42,1.28],[1.05,.98],[.98,.8],[.92,1],[.56,1.3],[.24,.98],[.42,.5],[.98,-.12]]]};
function cr(P){var o=[],i,j,n=9,Q=[P[0]].concat(P,[P[P.length-1]]);for(i=1;i<Q.length-2;i++)for(j=0;j<n;j++){var t=j/n,a=Q[i-1],b=Q[i],d=Q[i+1],e=Q[i+2];o.push([0,1].map(function(m){return .5*(2*b[m]+(d[m]-a[m])*t+(2*a[m]-5*b[m]+4*d[m]-e[m])*t*t+(3*b[m]-a[m]-3*d[m]+e[m])*t*t*t)}))}o.push(P[P.length-1]);return o}
var YOL,UZ,KES;
return{
olc:function(){var X=g.X,Y=g.Y,u=g.u,d=g.dar,en=M.dil==='en',W=(en?'hellok':'merhabak').split(''),x=0,P=[],bol=[],i;
  for(i=0;i<W.length;i++){var L=H[W[i]],kk=W[i]==='k'?.35:0;L[1].forEach(function(p){P.push([x+kk+p[0]+p[1]*.16,p[1]])});x+=L[0]+kk;bol.push(P.length)}
  var a=(d?330:640)/x*u*(en?.86:1),x0=X(d?195:436)-(en&&d?10*u:0)-x*a/2+(d?12:6)*u,y0=Y(d?346:548);g.a=a;P=[[-.35,.5]].concat(P);
  YOL=cr(P).map(function(p){return[x0+p[0]*a,y0-p[1]*a]});UZ=[0];for(i=1;i<YOL.length;i++)UZ.push(UZ[i-1]+Math.hypot(YOL[i][0]-YOL[i-1][0],YOL[i][1]-YOL[i-1][1]));
  var n=UZ.length-1,o=function(j){return UZ[Math.min(n,bol[j]*9)]/UZ[n]};KES=en?[0,o(1),o(3),o(4),1]:[0,o(2),o(4),o(6),1];
  g.zem=Y(d?376:596);g.bas=YOL[0];var p=d?[X(62),Y(108)]:[X(136),Y(318)];g.d=[p,p,[p[0],p[1]+8*u],p]},
bak:[.9,.8],goz5:'acik',agz5:'gul',
tut:function(){return[g.bas[0]+20*g.u,g.bas[1]]},
poz:function(t,P){if(t<TF+1.2)return;var w=Math.sin(t*5.4),v=t%7<3;return P(3,v?[[150+w*42,-196],[222,-20],[196,66],null]:[[196,-96],[222,-20],[196,66],null],[[132,-168],[150,-10],[214,50],null],{y:-10,rot:v?w*3:0,goz:t%4.4>4.1?'kapali':'acik',agz:v?'bag':'gul',kas:-.9,bak:v?[.1,.2]:[.8,.8],a:-1.15,sq:.05})},
ciz:function(t){
  var u=g.u,i,h=g.el,z=g.zem,q=0,n=UZ[UZ.length-1],A=[CEK[0],CEK[1],CEK[2],TF],SU=[.78,.78,.95,1.15];
  M.zemin(function(x){return z},M.cik(k(0,1.1,t)),'pem',{isik:'rgba(255,240,245,.05)',ust:'rgba(150,40,60,.2)'});
  for(i=0;i<4;i++)q+=(KES[i+1]-KES[i])*M.yum(Math.pow(k(A[i]-.02,A[i]+SU[i],t),.72));
  var kal=q*n,P=[],j=0;while(j<YOL.length&&UZ[j]<=kal){P.push(YOL[j]);j++}
  if(j<YOL.length&&j>0){var o=(kal-UZ[j-1])/(UZ[j]-UZ[j-1]);P.push([YOL[j-1][0]+(YOL[j][0]-YOL[j-1][0])*o,YOL[j-1][1]+(YOL[j][1]-YOL[j-1][1])*o])}
  var uc=P[P.length-1]||g.bas,gel=M.yay(t-.15,8,4.6),r=(g.dar?1:1.62)*u*(4.6-2.5*q),ti=0;for(i=0;i<3;i++)ti+=M.son(t-CEK[i],20,5)*5*u;
  /* yazı: gölge, sonra ip */
  var w0=g.w,kal2=g.dar?1.55:2.05;
  if(P.length>1){c.save();c.lineCap=c.lineJoin='round';c.strokeStyle='rgba(150,60,0,.22)';c.lineWidth=w0*kal2;c.beginPath();P.forEach(function(p,m){c[m?'lineTo':'moveTo'](p[0]+3*u,p[1]+6*u)});c.stroke();c.restore();
    var kp=t>TF?1+M.son(t-TF-.9,9,3)*.0:1;c.save();c.translate(0,ti*.4);g.w=w0*kal2;M.hat(P.map(function(p,m){return[p[0]+Math.sin(m*.31+g.kay*1.7)*.7*u,p[1]+Math.cos(m*.27+g.kay*1.3)*.7*u]}));g.w=w0;c.restore()}
  /* el ile yazının başı arası */
  if(t>.35){M.iplik(h,[g.bas[0],g.bas[1]+ti*.4],(1-M.gergin(t))*30*u,g.tg*.7);M.dugum(g.bas[0],g.bas[1]+ti*.4,g.w*1.9)}
  /* yumak: yazının ucu */
  var yx=uc[0],yy=uc[1]-(1-Math.min(1,gel))*360*u+(gel>1?(gel-1)*-40*u:0),don=kal/(5*r)+(1-Math.min(1,gel))*-4,sz=M.son(t-TF-1.2,16,4)*.12;
  if(t<CEK[0])yy-=0;M.golge(yx+3*u,Math.min(z+8*u,yy+5*r),r*6,.35*Math.min(1,gel));M.res('yumak',yx,yy,r,7,7,don,[1+sz,1-sz]);
}}}});
