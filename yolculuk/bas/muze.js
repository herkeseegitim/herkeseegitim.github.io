/* İçinde ne var?: ip telefonun içinden geçer, her çekişte parçalar boncuk gibi ayrılır */
ORUMCEK({ad:'muze',once:'c-',O:OLCU,BIR:BIR,ek:{kobalt:'n-kobalt'},doku:['kobalt'],ses:'muze-ses',golge:'4,12,60',sg:'0,40,60',kur:function(M){
var g=M.g,c=M.c,k=M.k,res=M.res,CEK=M.CEK,TF=M.TF,s,Q;
/* parça: toplu hâl, açılmış hâl (birim: telefonun taban ortası), dönüş, hangi çekişte */
function T(n,a,b,r,z){return{n:n,a:a,b:b,r:r,z:z}}
function yer(p,t){var v=t-p.z+.03,q=M.yay(v,9.5,4.6),i,x=p.a[0]+(p.b[0]-p.a[0])*q,y=p.a[1]+(p.b[1]-p.a[1])*q,w=0;for(i=0;i<3;i++)if(CEK[i]>p.z)w+=M.son(t-CEK[i],13,5)*.8;
  if(t>TF)w+=M.son(t-TF,30,2.4)*(p.n==='zil'?1.6:.7);if(q>.5)w+=Math.sin(t*1.7+p.b[0])*.18;return[g.cx+x*s,g.zy-(y+w)*s-hop,p.r*q+(p.n==='zil'?M.son(t-Math.max(p.z,t>TF?TF:p.z),26,2.6)*.3:w*.012),q]}
var hop=0;
return{
olc:function(){var X=g.X,Y=g.Y,u=g.u,d=g.dar;s=g.s=(d?6.6:11)*u;g.zy=Y(d?398:602);g.cx=X(d?250:572);g.zem=Y(d?372:562);
  var C=CEK;Q=d?{ah:T('ahize',[0,18.6],[-3,46.5],-.1,C[0]),gv:T('govde',[0,3],[3,27.5],.07,C[0]),kd:T('kadran',[0,9.2],[-24,25],-.2,C[1]),z1:T('zil',[-6,8],[-24.5,9.5],-.12,C[1]),z2:T('zil',[6,8],[14.5,14.5],.12,C[1]),ya:T('yay',[0,7],[1,16],0,C[2])}
   :{ah:T('ahize',[0,18.6],[-11,39],-.2,C[0]),gv:T('govde',[0,3],[4,24.5],.08,C[0]),kd:T('kadran',[0,9.2],[-22.5,24],-.2,C[1]),z1:T('zil',[-6,8],[-20,8.5],-.12,C[1]),z2:T('zil',[6,8],[15.4,12.5],.14,C[1]),ya:T('yay',[0,7],[2,14.6],0,C[2])};
  var p=d?[X(66),Y(136)]:[X(168),Y(306)];g.d=[p,p,[p[0],p[1]+10*u],p]},
bak:[.9,.4],goz5:'acik',agz5:'o',
poz:function(t,P){if(t<TF+.12)return;var v=t-TF,w=Math.sin(t*34)*Math.exp(-v*.9);
  if(v<2)return P(3,[[74,-96],[92,-70],[196,66],null],[[84,-104],[92,-70],[214,50],null],{y:-16,sq:.1,rot:w*7,goz:'sikik',agz:'dis',kas:1,bak:[0,0],a:-1.5});
  return P(3,[[196,-96],[74,-64],[196,66],null],[[132,-168],[196,-62],[214,50],null],{y:-8+Math.sin(t*1.5)*8,rot:7,goz:t%5>4.6?'kapali':'tek',agz:'gul',kas:-.4,bak:[.8,.6],a:-1.15,sq:.04})},
tut:function(){var p=yer(Q.ah,1.2);return[p[0]-13*s,p[1]]},
ciz:function(t){
  var u=g.u,kg=M.yay(t-.12,9,5),z=g.zem;hop=-(1-Math.min(1,kg))*300*u+(kg>1?(kg-1)*60*u:0);var h=g.el;
  M.zemin(function(x){return z},M.cik(k(0,1.1,t)),'kobalt',{isik:'rgba(150,190,255,.05)',ust:'rgba(0,40,70,.22)'});
  c.save();c.beginPath();c.rect(-60,-60,g.W+120,g.zy+60+2*s);c.clip();
  M.golge(g.cx,g.zy-.6*s,18*s,.7*Math.min(1,kg));
  var a=yer(Q.ah,t),b=yer(Q.gv,t),d=yer(Q.kd,t),z1=yer(Q.z1,t),z2=yer(Q.z2,t),y=yer(Q.ya,t),acik=k(CEK[2]-.05,CEK[2]+.35,t),ta=[g.cx,g.zy-hop];
  res('taban',ta[0],ta[1],s,null,3,0,[1,1]);
  if(t>CEK[2]-.04)res('yay',y[0],y[1]+(1-y[3])*2*s,s*.95,null,null,-Math.PI/2+Math.sin(t*9)*.03*Math.exp(-(t-CEK[2])),[(.35+.65*y[3]+M.son(t-TF,16,2.6)*.12)*1.22,1]);
  /* tek ip bütün parçalardan sırayla geçer */
  var kx=d[0]+(1-d[3])*(b[0]-g.cx),ky=d[1]+(1-d[3])*(b[1]-(g.zy-3*s-hop)),ge=1-M.gergin(t),N=[[a[0]-11.5*s*Math.cos(a[2]),a[1]-11.5*s*Math.sin(a[2])],[a[0]+11.5*s*Math.cos(a[2]),a[1]+11.5*s*Math.sin(a[2])],[b[0]+(6.6*Math.cos(b[2])+11.6*Math.sin(b[2]))*s,b[1]+(6.6*Math.sin(b[2])-11.6*Math.cos(b[2]))*s],[kx+3*s,ky-3*s],[kx,ky+4*s],[z1[0],z1[1]-6*s],[ta[0]-6*s,ta[1]-3*s],[ta[0]+7*s,ta[1]-3*s],[z2[0],z2[1]-6*s]],P=M.parca(h,N[0],ge*24*u,g.tg*.7),i,W2=[];
  function bag(i,j){var q=M.parca(N[i],N[j],ge*(6+Math.hypot(N[i][0]-N[j][0],N[i][1]-N[j][1])*.12)+3*u,g.tg*.35);if(t>.3)M.hat(q)}
  if(d[3]>.02){bag(4,5);bag(5,6);bag(7,8)}
  if(d[3]>.02||t<CEK[1]){res('zil',z1[0],z1[1],s,null,null,z1[2]);res('zil',z2[0],z2[1],s,null,null,z2[2],[-1,1])}
  if(b[3]>.02)bag(1,2);
  res('govde',b[0],b[1],s,null,2.5,b[2]);
  if(d[3]>.02)bag(2,3);
  res('kadran',kx,ky,s,null,null,d[2]+M.son(t-TF,9,1.6)*.7);
  res('ahize',a[0],a[1],s,null,null,a[2]+(t>TF?M.son(t-TF,34,2.6)*.05:0));
  if(t>.3)M.hat(P);if(t>.3)M.dugum(N[0][0],N[0][1],g.w*1.4);
  c.restore();
  if(t>TF){var v=t-TF,m;for(m=0;m<2;m++){var p=m?z2:z1,e=1-k(0,1.5,v);if(e<=0)break;c.lineCap='round';c.strokeStyle='#F7F3EA';c.lineWidth=g.w*.9*e+.5;for(i=0;i<5;i++){var an=-Math.PI*(.15+.7*i/4),r0=(6.5+5*M.cik(k(0,.5,v)))*s*.9,r1=r0+3.2*s*e;c.beginPath();c.moveTo(p[0]+Math.cos(an)*r0,p[1]-2*s+Math.sin(an)*r0);c.lineTo(p[0]+Math.cos(an)*r1,p[1]-2*s+Math.sin(an)*r1);c.stroke()}}}
}}}});
