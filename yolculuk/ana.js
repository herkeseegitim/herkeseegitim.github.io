(function(){"use strict";
var YOL=(document.currentScript&&document.currentScript.src||"/yolculuk/").replace(/[^\/]*$/,"");
var K=document.documentElement,q=function(s,k){return(k||document).querySelector(s)},qa=function(s,k){return[].slice.call((k||document).querySelectorAll(s))};
var V=JSON.parse(q("#yv").textContent),az=matchMedia("(prefers-reduced-motion:reduce)");
var ANA="he-vapur",kayit={c:[],ad:""};try{var _k=JSON.parse(localStorage.getItem(ANA));if(_k&&Array.isArray(_k.c))kayit={c:_k.c.map(String),ad:String(_k.ad||"").slice(0,14)}}catch(e){}
function yaz(){try{localStorage.setItem(ANA,JSON.stringify(kayit))}catch(e){}}
var sar=function(x,a,b){return x<a?a:x>b?b:x},yum=function(t){return t*t*t*(t*(t*6-15)+10)};

/* ---- açılış ---- */
var ac=q(".ac"),acs=q(".ac-s"),acg=q(".ac-g"),acy=q(".ac-y"),cer=q(".ac-cer"),vid=q(".ac-v"),oldu=false,acR;
function acSon(){if(oldu)return;oldu=true;ac.classList.add("ac-son");setTimeout(function(){if(vid){vid.remove();vid=null}},700)}
function acOlc(W,H){var dik=matchMedia("(max-width:760px),(max-aspect-ratio:9/10)").matches,sh,sw,sl,st;
 if(dik){sw=Math.min(W*1.24,H*.62*1.075,Math.max(H*.43,(H-acy.offsetTop-acy.offsetHeight-10)/.8)*1.075);sh=sw/1.075;sl=W/2-sw*.47;st=H-sh*.985}
 else{sh=Math.min(H*1.12,W*.62);sw=sh*1.075;sl=Math.min(W-sw*.93,W*.52);st=H-sh*.975}
 var c=cer.style;c.setProperty("--sh",sh+"px");c.setProperty("--sw",sw+"px");c.setProperty("--sl",sl+"px");c.setProperty("--st",st+"px");
 acg.style.setProperty("--ox",sl+sw*.545+"px");acg.style.setProperty("--oy",st+sh*.545+"px")}
/* film ancak sayfa görünürken başlar; başlamazsa vapur katman olarak gelir */
function acYedek(){if(oldu)return;ac.classList.add("ac-gel");acSon()}
if(az.matches)acSon();else{(function(){var oynar=0,bekle=0,son=0,takil=0,gor=function(){return document.visibilityState!=="hidden"};
 vid.muted=true;vid.src=innerWidth<=760?YOL+"img/acilis-fener-k.mp4":YOL+"img/acilis-fener.mp4";vid.addEventListener("ended",acSon);vid.addEventListener("error",acYedek);
 function bas(){if(oldu||!vid||!gor())return;if(oynar&&!vid.paused)return;oynar=1;var oy=vid.play();if(oy&&oy.catch)oy.catch(function(h){if(h&&h.name==="AbortError")oynar=0;else acYedek()})}
 function gorun(){if(oldu||!vid)return;if(gor()){if(oynar||vid.readyState>3)bas()}else if(oynar)vid.pause()}
 vid.addEventListener("canplaythrough",function(){if(!oynar)bas()});document.addEventListener("visibilitychange",gorun);addEventListener("pageshow",gorun);
 var say=setInterval(function(){if(oldu||!vid)return clearInterval(say);if(!gor())return;bekle+=250;if(!oynar&&bekle>=2500)bas();var t=vid.currentTime;
  if(t>son+.01){son=t;takil=0}else if((takil+=250)>=(son?4000:12000))son?acSon():acYedek()},250)})()}

/* ---- yolculuk ---- */
var yol=q(".yol"),ys=q(".yol-s"),yu=q(".yu"),caglar=qa(".cag"),lev=qa(".levha"),n=lev.length,rot=qa(".rota ol button"),nav=qa(".yu nav a");
var ada=qa(".ada"),cr=qa(".cer,.kopuk"),W,H,u,wf,wn,ix,bacak,yT,y0,wx=[],B=[],kap,hedef=0,p=-.4,sonP=9,calis=0,hiz=0,simdi=-1,cagS=[];
lev.forEach(function(l){cagS.push(+l.className.match(/c(\d)/)[1])});
function dalgaKur(){var dip={dun1:"#C9CFD6",dun2:"#A4AEB7",dun3:"#7D8C9D",bugun1:"#0b4d89",bugun2:"#1274a3",bugun3:"#2097b9",gelecek1:"#F0890F",gelecek2:"#F26409",gelecek3:"#F7A21E",gece1:"#0B0A3C",gece2:"#10104A",gece3:"#171558"};
 qa(".dal").forEach(function(d){var c=d.getAttribute("data-c"),m=/^([a-z]+)(\d)$/.exec(c);d._r=YOL+"img/"+m[1]+"-dalga-"+m[2]+".webp";if(c==="dun3"){d._a=3.5;d.style.setProperty("--sa",3.5)}d.style.setProperty("--dip",dip[c]);satir(d)})}
function satir(d){var o=d.classList.contains("o"),m=d.classList.contains("m"),a=!!W&&!d.closest(".son"),bas=a?(o?wn-2.6*u:wf-(m?1.2:6)*u):0,son=a?(o?H:Math.min(H,wn+(m?4:-1)*u)):0,k=a?Math.max(2,Math.ceil((son-bas)/((d._a||4.8)*u))):o?(innerWidth<1101?16:7):m?6:3;if(k===d._n)return;d._n=k;d.style.setProperty("--sr",k);if(d._k)dalgaCiz(d)}
function dalgaCiz(d){var g=[],y=[],r=d._n;while(r--){g.push("url("+d._k+")");y.push("calc(var(--u)*"+(r*23%60)+") calc(var(--u)*"+(r*(d._a||4.8)).toFixed(1)+")")}d.firstChild.style.backgroundImage=g.join();d.firstChild.style.backgroundPosition=y.join()}
dalgaKur();
var yuk=function(k){qa("img[data-src]",k).forEach(function(i){i.src=i.getAttribute("data-src");i.removeAttribute("data-src")});qa(".dal",k).forEach(function(d){if(d._r){d._k=d._r;d._r=0;dalgaCiz(d)}});
 qa(".ufk",k).forEach(function(d){if(!d._o){d._o=1;var a=d.classList.contains("istanbul");d.style.backgroundImage=a?"url("+YOL+"img/dun-istanbul.webp),url("+YOL+"img/dun-istanbul-dolgu.webp)":"url("+YOL+"img/gelecek-ufuk.webp)"}})};
function yukCag(k){var c=caglar[k];if(!c||c._y)return;c._y=1;qa(".ada",c).forEach(function(a){a._bek=qa("img[data-src]",a);a._bek.forEach(function(i){i._s=i.getAttribute("data-src");i.removeAttribute("data-src")})});yuk(c)}
function yukAda(a){if(a._bek){a._bek.forEach(function(i){i.src=i._s});a._bek=null}}
var kat=caglar.map(function(c){return{c:c,ic:q(".ic",c),d:qa(".dny",c),b:q(".dal.b",c),m:q(".dal.m",c),o:q(".dal.o",c),u:q(".ufk",c),g:q(".gemi",c),gun:q(".gun",c),bl:qa(".bul",c)}});
function T(e,x,y){if(e)e.style.transform="translate3d("+x.toFixed(2)+"px,"+(y||0).toFixed(2)+"px,0)"}
function olc(){W=ys.clientWidth||innerWidth;H=ys.clientHeight||innerHeight;acOlc(W,acs.clientHeight);
 kap=matchMedia("(max-width:760px),(max-aspect-ratio:9/10)").matches;var gw,fx,ara;
 if(kap){u=Math.min(W/62,H/134);wf=H*.43;wn=wf+26*u;gw=57.6*.76*u;fx=(W-gw)*.36;ix=W/u/2;ara=Math.max(78,W/u*1.02)}
 else{u=Math.min(H/76,W/112);wn=H*.7;wf=wn-3*u;gw=57.6*u;var bos=W/u-114;fx=Math.max(-2,bos/3)*u;ix=W/u-36-Math.max(0,bos/5);ara=Math.max(100,.98*W/u)}
 var s=ys.style;s.setProperty("--u",u+"px");s.setProperty("--wf",wf+"px");s.setProperty("--wn",wn+"px");s.setProperty("--gw",gw+"px");s.setProperty("--fx",fx+"px");
 wx=[0];B=[-1e6];for(var i=1;i<n;i++){var g=cagS[i]!==cagS[i-1];wx[i]=wx[i-1]+(g?Math.max(ara*1.3,W/u+34):ara);if(g)B.push(wx[i]-ix-9)}B.push(1e6);
 ada.forEach(function(a){var i=+a.getAttribute("data-i"),l=lev[i],b=l?l.offsetTop:1e6;a.style.left=wx[i]*u+"px";
  /* kısa telefonda tabela vapuru örtüyorsa: ada başlığın altına sığar, vapur o durakta tabelanın arkasına iner */
  var dl=a.classList.contains("dolu"),dr=kap&&(dl||l&&l.classList.contains("gr"))&&b<wf+20*u,h=+a.style.getPropertyValue("--h")-5;if(l){l._dar=dr;l._dolu=dl}a.style.scale=dr?sar((wf-yu.offsetHeight-2)/(h*u),.7,1).toFixed(3):""});cr.forEach(function(c){c.style.left=B[+c.getAttribute("data-b")]*u+"px"});
 bacak=H*(kap?.7:.78);yol.style.height=bacak*(n-1)+H*2.25+"px";qa(".yol .dal").forEach(satir);yT=yol.getBoundingClientRect().top+scrollY;y0=yT+H*.9;okYer();sonP=9e9;don()}
/* Oyunlar durağı, dar ekran: başlık düğmesi kendi oyunlarını açar */
qa(".gr-t button").forEach(function(b){b.addEventListener("click",function(){qa("button",b.parentNode).forEach(function(x){var v=x===b;x.setAttribute("aria-pressed",v);document.getElementById(x.getAttribute("aria-controls")).classList.toggle("s",v)})})});
function gemiYer(i){var l=lev[i];ys.classList.toggle("dar",!!(l&&l._dar));ys.classList.toggle("yan",!!(l&&!l._dar&&kap&&l._dolu))}
function okYer(){gemiYer(simdi);if(kap){var l=lev[Math.max(0,simdi)];ys.style.setProperty("--rt",l.offsetTop+(l.firstChild.offsetHeight-48)/2)}}
function pdir(s){var t=(s-y0)/bacak;if(t<=0)return -.42*(1-sar(1+(s-y0)/(H*.9),0,1));t=sar(t,0,n-1);var i=Math.floor(t),f=t-i;return Math.min(n-1,i+yum(sar((f-.1)/.8,0,1)))}
function ciz(){
 var kr=0;for(var j=0;j<n-1;j++)if(p>=j)kr=j;var f=p-kr,cam=(p<0?p*(wx[1]-wx[0]):wx[kr]+f*((wx[kr+1]||wx[kr])-wx[kr]));
 var ort=0;kat.forEach(function(k,i){var L=(ix+B[i]-cam)*u,R=(ix+B[i+1]-cam)*u,gorun=L<W&&R>0;k.c.classList.toggle("v",gorun);
  if(L<W*2.2&&R>-W*1.2)yukCag(i);if(L<W/2&&R>=W/2)ort=i;if(!gorun)return;
  L=Math.max(0,L);T(k.c,L);T(k.ic,-L);
  var x=-cam*u,m=function(c,a){return((-(cam*c*u))%(a*u)-(a*u))%(a*u)};
  k.d.forEach(function(d){T(d,(ix-cam)*u)});T(k.b,m(.8,60));T(k.m,m(1,60));T(k.o,m(1.28,60));T(k.u,m(.3,120));
  var c0=cam-(i?B[i]:0);T(k.gun,-c0*.05*u);k.bl.forEach(function(b){T(b,(+b.getAttribute("data-x")-c0*+b.getAttribute("data-p"))*u)});
  k.g.style.transform="rotate("+sar(hiz*-9,-3.2,3.2).toFixed(2)+"deg)"});
 ada.forEach(function(a){if(Math.abs(+a.getAttribute("data-i")-p)<1.7)yukAda(a)});
 var i=Math.round(sar(p,0,n-1)),yak=Math.abs(p-i)<.3&&p>-.12,yeni=yak?i:-1;
 if(yeni!==simdi){gemiYer(yeni);lev.forEach(function(l,j){l.classList.toggle("v",j===yeni)});simdi=yeni;if(yeni>=0)okYer()}
 rot.forEach(function(r,j){if(j===i)r.setAttribute("aria-current","true");else r.removeAttribute("aria-current")});q(".r-o").disabled=i<=0;
 var son=null;nav.forEach(function(a){var t=lev.findIndex(function(l){return l.id===(a.dataset.lev||a.getAttribute("href").slice(1))});a._i=t;if(t<=i&&cagS[i]<2&&(son===null||t>son._i))son=a});
 var ust={1:0,8:3,9:0,10:0}[i];if(ust!==undefined)son=nav[ust];
 nav.forEach(function(a){if(a===son&&p>-.2&&yu.getAttribute("data-c"))a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});
 ciz.ort=ort}
function kare(){calis=0;var s=scrollY,ah=acs.clientHeight,d=sar(s/(ah*.9),0,1);
 /* dalış */
 if(d!==acR){acR=d;var o=1-sar((d-.52)/.4,0,1);acs.classList.toggle("bitti",o<=0);ys.style.visibility=d>.4?"":"hidden";ys.classList.toggle("dalis",d<.88);
  if(d>0)acSon();acg.style.transform=az.matches?"":"scale("+(1+Math.pow(d,2.1)*7).toFixed(4)+")";acg.style.opacity=o;acs.style.background=d>.5?"transparent":"";acy.style.opacity=1-sar(d/.3,0,1);acy.style.transform=az.matches||kap?"":"translateY(calc(-52% - "+(d*160).toFixed(1)+"px))"}
 hedef=pdir(s);var once=p;if(az.matches){p=Math.max(0,Math.round(hedef))}else{p+=(hedef-p)*(Math.abs(hedef-p)>1.6?1:.13);if(Math.abs(hedef-p)<.0004)p=hedef}
 hiz+=((p-once)*3-hiz)*.12;if(Math.abs(hiz)<.0006)hiz=0;
 var alt=yT+yol.offsetHeight-H;if(s<alt+H&&(p!==sonP||hiz)){sonP=p;ciz()}
 var c=d<.08?"":d<.7||s>alt+H-170?"n":String(ciz.ort||0);if(yu.getAttribute("data-c")!==c){yu.setAttribute("data-c",c);if(s>alt+H-170){sonP=9;nav.forEach(function(a){a.removeAttribute("aria-current")})}}
 if(p!==hedef||hiz)don()}
function don(){if(!calis)calis=requestAnimationFrame(kare)}
addEventListener("scroll",don,{passive:true});var oT;addEventListener("resize",function(){clearTimeout(oT);var i=simdi;oT=setTimeout(function(){olc();if(i>=0)scrollTo(0,yer(i))},140)});
function yer(i){return Math.round(y0+i*bacak+(i?0:2))}
var tw=0;function git(y,anl){cancelAnimationFrame(tw);if(anl||az.matches){scrollTo(0,y);return}var a=scrollY,t0=performance.now(),s=sar(Math.abs(y-a)*.9,350,1200);
 (function ad(t){var k=sar((t-t0)/s,0,1);k=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;scrollTo(0,a+(y-a)*k);if(k<1)tw=requestAnimationFrame(ad)})(t0)}
["wheel","touchstart"].forEach(function(o){addEventListener(o,function(){cancelAnimationFrame(tw)},{passive:true})});
function iskele(i,odak){i=sar(i,0,n-1);var y=yer(i),f=y-scrollY;if(Math.abs(f)>bacak*2.2){var ar=y-(f>0?1:-1)*bacak;scrollTo(0,ar);p=pdir(ar)}git(y);
 if(odak)setTimeout(function(){lev[i].focus({preventScroll:true})},az.matches?60:1250)}
function kim(h){try{return h.length>1?document.getElementById(decodeURIComponent(h.slice(1))):null}catch(x){return null}}
function hash(h,odak){if(h==="#ana"){git(0);return true}var e=kim(h),l=e&&e.closest(".levha"),i=l?lev.indexOf(l):-1;if(i<0)return false;iskele(i,odak);return true}
document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest(".yu-ad")&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();git(0);return}var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&hash(a.getAttribute("href"),e.detail===0)){e.preventDefault();try{history.replaceState(null,"",a.getAttribute("href"))}catch(x){}}});
addEventListener("hashchange",function(){hash(location.hash)});
rot.forEach(function(r){r.addEventListener("click",function(){iskele(+r.getAttribute("data-i"))})});
q(".r-o").addEventListener("click",function(){iskele(Math.round(sar(hedef,0,n-1))-1)});
q(".r-s").addEventListener("click",function(){var i=Math.round(sar(hedef,0,n-1));if(i>=n-1)git(yT+yol.offsetHeight-60);else iskele(i+1)});

/* ---- vapurun adı ---- */
function bayrak(){var ad=(kayit.ad||V.merhaba).toLocaleUpperCase(K.lang),h=Array.from(ad),N=h.length,f=Math.min(5.8,50/N);
 qa(".fla").forEach(function(k){k.textContent="";h.forEach(function(c,i){if(c===" ")return;var t=N<2?.5:.5+(i/(N-1)-.5)*Math.min(.86,N*.1),a=1-t,x=a*a*12.4+2*a*t*40.7+t*t*61,y=a*a*62.9+2*a*t*64.5+t*t*36,b=document.createElement("b");
  b.textContent=c;b.style.cssText="left:"+x.toFixed(2)+"%;top:"+y.toFixed(2)+"%;width:"+f.toFixed(2)+"%;margin-left:"+(-f/2).toFixed(2)+"%;font-size:calc(var(--gw)*"+(f*.0083).toFixed(4)+");animation-delay:"+(-i*.23)+"s";k.appendChild(b)})})}
bayrak();
var gad=q("#gad");if(gad){gad.value=kayit.ad;gad.addEventListener("input",function(){kayit.ad=gad.value.trim();yaz();bayrak()});gad.form.addEventListener("submit",function(e){e.preventDefault();gad.blur()})}

/* ---- orkestra ---- */
var SEF=window.HESEF,ses=q(".ses"),ctx,ana,kan={},yol_={},t0,acik=false,sonda=false,BAR=2.0766667,D0=.25,DL=33.2266667;
var STEM={1:["1-sef-taban",0],2:["2-klarnet",-.35],3:["3-darbuka",.2],4:["4-kehribar-kadehler",.15],5:["5-bariton-saksofon",0],6:["6-kanun",-.55],7:["7-akordeon",.45],8:["8-tahta-kasik",-.15]};
if(window.AudioContext){ses.hidden=false}
if(SEF){SEF.saat=saat;SEF.kur(YOL)}
function calar(k){return k==="1"||sonda||kayit.c.indexOf(k)>=0}
function karis(h){if(!ctx)return;var t=ctx.currentTime,say=0;Object.keys(STEM).forEach(function(k){if(!calar(k))return;say++;if(t0)getir(k)});Object.keys(kan).forEach(function(k){kan[k].gain.setTargetAtTime(calar(k)?1:0,t,h?.02:.18)});ana.gain.setTargetAtTime(acik?[0,1.7,1.5,1.32,1.2,1.1,1.02,.96,.92][say]:0,t,.12)}
/* her çalgı yalnız gerektiğinde iner, çalan şarkıya tam yerinden katılır */
function indir(k){return fetch(YOL+"muzik/"+STEM[k][0]+".mp3").then(function(r){return r.arrayBuffer()}).then(function(b){return ctx.decodeAudioData(b)})}
function cal(k,b){var s=ctx.createBufferSource(),g=ctx.createGain(),pn=ctx.createStereoPanner(),t=Math.max(ctx.currentTime+.08,t0);s.buffer=b;s.loop=true;s.loopStart=D0;s.loopEnd=D0+DL;pn.pan.value=STEM[k][1];g.gain.value=0;s.connect(g);g.connect(pn);pn.connect(ana);s.start(t,D0+(t-t0)%DL);kan[k]=g;g.gain.setTargetAtTime(calar(k)?1:0,t,.05)}
function getir(k){if(kan[k]||yol_[k])return;yol_[k]=1;indir(k).then(function(b){cal(k,b)},function(){yol_[k]=0})}
function calYukle(){try{ctx=new AudioContext()}catch(e){return Promise.reject(e)}ana=ctx.createGain();ana.gain.value=0;var kom=ctx.createDynamicsCompressor();kom.threshold.value=-8;kom.ratio.value=3;ana.connect(kom);kom.connect(ctx.destination);
 return Promise.all(Object.keys(STEM).filter(calar).map(function(k){yol_[k]=1;return indir(k).then(function(b){return[k,b]})})).then(function(l){t0=ctx.currentTime+(SEF?2.05:.1);l.forEach(function(x){cal(x[0],x[1]);if(SEF&&x[0]==="1")SEF.TIK.forEach(function(e,i){tik(x[1],i%2?3.92:3.465,t0+e)})});vur();karis(1)})}
/* şefin üç hazırlık vuruşu: şarkının kendi değnek sesinden */
function tik(b,yer,an){var s=ctx.createBufferSource(),g=ctx.createGain();s.buffer=b;g.gain.setValueAtTime(0,an-.012);g.gain.linearRampToValueAtTime(1,an-.004);g.gain.setValueAtTime(1,an+.05);g.gain.exponentialRampToValueAtTime(.001,an+.17);s.connect(g);g.connect(ana);s.start(an-.012,D0+yer-.012,.2)}
/* şarkının şimdiki anı, kulağa vardığı hâliyle; 0 = ilk vuruş. Ses yoksa null */
function saat(){return!ctx||!t0||!acik||ctx.state!=="running"?null:ctx.currentTime-(ctx.outputLatency||ctx.baseLatency||0)-t0}
/* çizimler şarkının vuruşuna otursun: her biri şarkının anına kurulur, sekiz ölçüde bir tazelenir */
var vT;function vurus(){var p=saat();if(p===null||!document.getAnimations)return;document.getAnimations().forEach(function(a){if(/^(sef|zip|fin|sar)$/.test(a.animationName||""))a.currentTime=(p+DL*2)*1000})}
function vur(){clearInterval(vT);var k=saat()!==null||(acik&&t0);document.documentElement.toggleAttribute("data-cal",!!(acik&&ctx&&t0));if(SEF){SEF.hazir=acik&&!t0;SEF.bir()}if(k){[60,400,2100].forEach(function(x){setTimeout(vurus,x)});vT=setInterval(vurus,BAR*8000)}}
ses.addEventListener("click",function(){acik=!acik;ses.setAttribute("aria-pressed",acik);ses.setAttribute("aria-label",acik?V.kapa:V.ac);ses.title=acik?V.kapa:V.ac;
 if(acik&&!ctx){ses.setAttribute("aria-busy","true");if(SEF){SEF.hazir=true;SEF.bir()}calYukle().then(function(){ses.removeAttribute("aria-busy")},function(){acik=false;ctx=null;yol_={};vur();ses.setAttribute("aria-pressed","false");ses.removeAttribute("aria-busy")})}else if(ctx){if(acik)ctx.resume().then(vur);karis();vur();if(!acik)setTimeout(function(){if(!acik)ctx.suspend()},600)}});
document.addEventListener("visibilitychange",function(){if(ctx&&acik)document.hidden?ctx.suspend():ctx.resume().then(vur)});
var sz=q(".soz-c"),sT;function soyle(m){sz.textContent=m;sz.classList.add("v");clearTimeout(sT);sT=setTimeout(function(){sz.classList.remove("v")},3600)}
function goster(k){qa('.alt-c[data-c="'+k+'"]').forEach(function(a){a.hidden=false});qa('.calgi[data-c="'+k+'"]').forEach(function(a){a.classList.add("al")});qa('.calgi-d[data-c="'+k+'"]').forEach(function(a){a.parentNode.hidden=true})}
kayit.c.forEach(goster);
function bin(k){if(kayit.c.indexOf(k)>=0)return;kayit.c.push(k);yaz();var kay=q('.calgi[data-c="'+k+'"]').getBoundingClientRect();goster(k);karis();
 soyle(V.calgi[k][2]+(acik?"":" "+V.ipucu));if(SEF)SEF.goster(k<"7"||k==="8"?1:2);setTimeout(vurus,950);
 var c=caglar.filter(function(x){return x.classList.contains("v")})[0],al=c&&q('.alt-c[data-c="'+k+'"] img',c);if(!al)return;yuk(al.parentNode);if(az.matches||!al.animate)return;
 al.parentNode.style.opacity=0;var h=al.parentNode.getBoundingClientRect(),y=al.cloneNode();y.className="ucan";y.style.width=h.width+"px";y.style.zIndex=30;ys.appendChild(y);var o=ys.getBoundingClientRect(),x0=kay.left+kay.width/2-h.width/2-o.left,y0=kay.top-o.top,x1=h.left-o.left,y1=h.top-o.top;
 y.animate([{transform:"translate("+x0+"px,"+y0+"px) scale(1.1)"},{transform:"translate("+(x0+x1)/2+"px,"+(Math.min(y0,y1)-90)+"px) scale(1.7) rotate(-14deg)",offset:.45},{transform:"translate("+x1+"px,"+y1+"px) scale(1)"}],{duration:900,easing:"cubic-bezier(.45,0,.3,1)"}).onfinish=function(){y.remove();al.parentNode.style.opacity=""}}
qa(".calgi,.calgi-d").forEach(function(b){b.addEventListener("click",function(){bin(b.getAttribute("data-c"))})});

/* ---- son iskele ---- */
var sn=q(".son");if(sn&&window.IntersectionObserver){new IntersectionObserver(function(l){l.forEach(function(x){if(x.isIntersecting){yuk(sn);bayrak()}})},{rootMargin:"900px"}).observe(sn);
 new IntersectionObserver(function(l){l.forEach(function(x){if(SEF&&x.isIntersecting&&!sonda&&acik)setTimeout(function(){SEF.goster(0)},500);sonda=x.isIntersecting;karis();setTimeout(vurus,60);sn.classList.toggle("gor",sonda);qa(".alt-c",sn).forEach(function(a){a.hidden=!(sonda||kayit.c.indexOf(a.getAttribute("data-c"))>=0)})})},{threshold:.12}).observe(q(".pano"))}else if(sn)yuk(sn);
qa(".miknatis .m").forEach(function(m){var t=0,k=0,bx,by,ox=0,oy=0,dx=0,dy=0;m.draggable=false;
 m.addEventListener("pointerdown",function(e){if(e.button)return;t=1;k=0;bx=e.clientX;by=e.clientY;ox=dx;oy=dy;try{m.setPointerCapture(e.pointerId)}catch(x){}});
 m.addEventListener("pointermove",function(e){if(!t)return;var x=e.clientX-bx,y=e.clientY-by;if(!k&&Math.hypot(x,y)<6)return;k=1;m.classList.add("surukle");var P=q(".pano").getBoundingClientRect(),r=m.getBoundingClientRect(),l=r.left-dx,s=r.top-dy;dx=sar(ox+x,P.left-l+4,P.right-l-r.width-4);dy=sar(oy+y,P.top-s+4,P.bottom-s-r.height-4);m.style.transform="translate("+dx+"px,"+dy+"px)"});
 ["pointerup","pointercancel"].forEach(function(o){m.addEventListener(o,function(){t=0;m.classList.remove("surukle")})});
 m.addEventListener("click",function(e){if(k){e.preventDefault();k=0}})});
if("scrollRestoration"in history)history.scrollRestoration="manual";
/* adresteki bölüm: yolculuğun boyu ve yazı tipi oturunca yeri değişir, ziyaretçi dokunana kadar yeniden bulunur */
var dokundu=false;["wheel","touchstart","pointerdown","keydown"].forEach(function(o){addEventListener(o,function(){dokundu=true},{passive:true,once:true})});
function salona(){var h=location.hash,e=!dokundu&&h!=="#ana"&&kim(h);if(e&&!e.closest(".levha,.ac,.yu"))e.scrollIntoView()}
function otur(){olc();salona()}
olc();if(location.hash&&location.hash!=="#ana")setTimeout(function(){if(!hash(location.hash))salona()},60);
addEventListener("load",otur);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(otur);
window.__git=iskele;
})();
/* ================= bekleme salonu ================= */
(function(){"use strict";
var YOL=(document.currentScript&&document.currentScript.src||"/yolculuk/").replace(/[^\/]*$/,"");
var S=document.getElementById("salon");if(!S)return;
var V=JSON.parse(document.getElementById("veri").textContent),q=function(s,o){return(o||S).querySelector(s)},qa=function(s,o){return[].slice.call((o||S).querySelectorAll(s))};
var az=matchMedia("(prefers-reduced-motion:reduce)"),TR=S.classList.contains("tr");
function gun(n){return Math.floor((Date.now()+108e5)/864e5)%n}
/* televizyon: gelince açılan kanallar */
var ek=q(".tv-e"),gb=q(".tv-e .bul"),gn=q(".tv-e .net"),yz=q(".tv-y"),sat=qa(".prog ol a"),kan=[],su=0,don=0;
(V.film||[]).forEach(function(f){if(Date.now()>=new Date(f[0]+":00+03:00"))kan=[{g:YOL+f[1],k:f[2],b:f[3],u:f[4]}]});
if(!kan.length)kan=[{g:gn.getAttribute("src"),k:q("small",yz).textContent,b:q("a",yz).textContent,u:ek.getAttribute("href")}];
sat.forEach(function(a){kan.push({g:YOL+a.getAttribute("data-g"),k:q("small",a).textContent,b:q("b",a).textContent,u:a.getAttribute("href"),a:a})});
if(!TR)for(var z=kan.length-1;z>0;z--)if(kan[z].u===kan[0].u){kan[z].a._k=0;kan.splice(z,1);break}
function kanal(i){i=(i+kan.length)%kan.length;su=i;var k=kan[i];gb.src=gn.src=k.g;ek.href=k.u;q(".gizli",ek).textContent=(TR?"İzle: ":"Watch: ")+k.b;q("small",yz).textContent=k.k;var a=q("a",yz);a.textContent=k.b;a.href=k.u;
 sat.forEach(function(x){x.classList.toggle("sec",x===k.a)});if(!az.matches){ek.classList.remove("kan");void ek.offsetWidth;ek.classList.add("kan")}}
kanal(0);ek.classList.remove("kan");
function cevir(y){don+=y;qa(".dug").forEach(function(d,j){d.style.setProperty("--r",(j?-1:1)*don*34+"deg")});kanal(su+y)}
q(".d1").addEventListener("click",function(){cevir(1)});q(".d2").addEventListener("click",function(){cevir(-1)});
sat.forEach(function(a){var i=kan.findIndex(function(k){return k.a===a});if(i<0)i=0;["mouseenter","focus"].forEach(function(o){a.addEventListener(o,function(){if(su!==i)kanal(i)})})});
/* #v-<video>: eski bağlantıdaki video televizyonda açılır */
function vh(){var m=/^#(v-[\w-]+)$/.exec(location.hash),l=m&&document.getElementById(m[1]),a=l&&q("a",l),i=a?kan.findIndex(function(k){return k.a===a}):-1;if(i>=0)kanal(i)}
vh();addEventListener("hashchange",vh);
qa(".yak li").forEach(function(l){if(Date.now()>=new Date(l.getAttribute("data-t")+":00+03:00"))l.hidden=true});
if(q(".yak")&&!qa(".yak li").some(function(l){return!l.hidden})){q(".yak").hidden=true;q(".prog h5").hidden=true}
/* kara tahta */
var kr=q(".kara"),cv=q("canvas",kr),cx=cv.getContext("2d"),km=q("#t-kalem"),ciz=0,kl=0,sx,sy,mx,my,cz=[];
function boy(){var r=cv.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);if(!r.width)return;cv.width=r.width*d;cv.height=r.height*d;cx.setTransform(d,0,0,d,0,0);cx.lineCap=cx.lineJoin="round";cx.strokeStyle="rgba(255,250,235,.93)";cx.lineWidth=5;cz.forEach(function(s){cx.beginPath();s.forEach(function(p,i){if(!i)cx.moveTo(p[0],p[1]);else{var o=s[i-1];cx.quadraticCurveTo(o[0],o[1],(o[0]+p[0])/2,(o[1]+p[1])/2)}});cx.stroke()})}
function alt(e){cv.style.pointerEvents="none";var a=document.elementFromPoint(e.clientX,e.clientY);cv.style.pointerEvents="";return a&&a.closest("a,button")}
function kalem(v){kl=v;kr.classList.toggle("kalem",v);km.setAttribute("aria-pressed",v)}
km.addEventListener("click",function(){kalem(!kl)});q("#t-temizle").addEventListener("click",function(){cz=[];boy()});
addEventListener("keydown",function(e){if(e.key==="Escape"&&kl)kalem(false)});
cv.addEventListener("pointerdown",function(e){if(e.button||(e.pointerType!=="mouse"&&!kl))return;var r=cv.getBoundingClientRect();ciz=[[e.clientX-r.left,e.clientY-r.top]];cz.push(ciz);cv.setPointerCapture(e.pointerId)});
cv.addEventListener("pointermove",function(e){if(!ciz){if(e.pointerType==="mouse")cv.style.cursor=!kl&&alt(e)?"pointer":"";return}var r=cv.getBoundingClientRect(),o=ciz[ciz.length-1],n=[e.clientX-r.left,e.clientY-r.top];if(Math.hypot(n[0]-o[0],n[1]-o[1])<2)return;var p=ciz[ciz.length-2]||o;cx.beginPath();cx.moveTo((p[0]+o[0])/2,(p[1]+o[1])/2);cx.quadraticCurveTo(o[0],o[1],(o[0]+n[0])/2,(o[1]+n[1])/2);cx.stroke();ciz.push(n)});
["pointerup","pointercancel"].forEach(function(o){cv.addEventListener(o,function(e){if(ciz&&ciz.length<2)cz.pop();var t=o==="pointerup"&&!kl&&(!ciz||ciz.length<3)?alt(e):null;ciz=0;if(t)t.click()})});
if(window.ResizeObserver)new ResizeObserver(boy).observe(kr);boy();
if(TR){
/* günün sözü */
var sz=V.soz[gun(V.soz.length)];qa(".ts a,.ts-a").forEach(function(a,i){a.href=sz.u;if(!i)a.textContent=sz.s});
/* günün sorusu */
var g=V.gs[gun(V.gs.length)],B=qa(".gs-l button"),cv2=q(".gs-c"),sb=q(".saat-b"),sd=q(".saat-d"),ss=q("span",sd),bt=0,say=0;
q(".gs-s").textContent=g.s;B.forEach(function(b,i){q("span",b).textContent=g.se[i];b.addEventListener("click",function(){bitir(i)})});q(".gs-v").href=g.u;q(".gs-v").hidden=true;
function bitir(i){if(bt)return;bt=1;clearInterval(say);sb.classList.remove("cal");B.forEach(function(b,j){b.disabled=true;b.classList.toggle("dog",j===g.c);b.classList.toggle("sec",j===i)});ss.textContent="ABC"[g.c];q("small",sd).textContent="cevap";sd.disabled=true;
 cv2.textContent=(i===g.c?"Doğru. ":"Cevap "+"ABC"[g.c]+". ")+g.a;q(".gs-v").hidden=false;if(!az.matches&&i!==undefined){sb.classList.add("cal");setTimeout(function(){sb.classList.remove("cal")},420)}}
sd.addEventListener("click",function(){if(bt||say)return;var n=3;ss.textContent=n;say=setInterval(function(){n--;if(n>0)ss.textContent=n;else bitir()},1000)});
/* gişe: üç soru rafı dizer */
var F=q("#kapi"),L=q(".raf-l"),U=qa("li",L),sy2=q("#kapi-sonuc");
function kapi(){var s={},v=0;["kim","kademe","ihtiyac"].forEach(function(n){var e=q("[name="+n+"]:checked",F);s[n]=e?e.value:"";if(e)v++});var k=0,p=U.map(function(l,i){var t=0,K=l.getAttribute("data-kademe");
 if(s.kademe)t+=K==="hepsi"||K===s.kademe?2:-3;["ihtiyac","kim"].forEach(function(n){if(s[n]&&(" "+l.getAttribute("data-"+n)+" ").indexOf(" "+s[n]+" ")>=0)t+=2});
 var u=v&&t>=Math.max(2,v*2-1);if(u)k++;var y=q(".uy",l);y.hidden=!u;y.textContent=u?"Size uygun":"";l.classList.toggle("az",!!v&&!u);return[l,t,i]});
 p.sort(function(a,b){return b[1]-a[1]||a[2]-b[2]}).forEach(function(x){L.appendChild(x[0])});
 sy2.textContent=!v?"":k?k+" ürünü rafın başına aldım."+(s.kademe==="lise"?" Lise için iki araç var: ÇizTahta ve eklentisi.":""):"Bu seçime uyan ürün henüz yok.";
 try{if(v)localStorage.setItem("he-kapi",JSON.stringify(s));else localStorage.removeItem("he-kapi")}catch(e){}}
F.addEventListener("change",kapi);F.addEventListener("reset",function(){setTimeout(kapi,0)});
try{var ks=JSON.parse(localStorage.getItem("he-kapi")||"null");if(ks){for(var kk in ks){var ke=ks[kk]&&q("[name="+kk+'][value="'+String(ks[kk]).replace("ı","i")+'"]',F);if(ke)ke.checked=true}kapi()}}catch(e){}
/* arama */
var I=q("#ara"),O=q("#ara-sonuc"),D=q("#ara-durum"),X=null,sc=-1,bek=0;
function sade(s){return(s||"").toLocaleLowerCase("tr").replace(/[âàá]/g,"a").replace(/î/g,"i").replace(/û/g,"u").replace(/ı/g,"i").replace(/ş/g,"s").replace(/ç/g,"c").replace(/ğ/g,"g").replace(/ü/g,"u").replace(/ö/g,"o").replace(/[^a-z0-9%+]+/g," ").trim()}
function getir(){if(X||bek)return;bek=1;fetch("/ara.json").then(function(r){return r.json()}).then(function(d){X=d.map(function(o){o._s=" "+sade(o.b+" "+o.a+" "+o.k)+" ";o._b=sade(o.b);return o});if(I.value)bul()}).catch(function(){bek=0})}
function kapat(){O.hidden=true;sc=-1;I.setAttribute("aria-expanded","false");I.removeAttribute("aria-activedescendant")}
function sec(i){var a=qa("a",O);if(!a.length)return;sc=(i+a.length)%a.length;a.forEach(function(x,j){x.setAttribute("aria-selected",j===sc)});I.setAttribute("aria-activedescendant",a[sc].id);a[sc].scrollIntoView({block:"nearest"})}
function bul(){var s=sade(I.value);if(s.length<2||!X){kapat();D.textContent="";return}var w=s.split(" "),r=X.map(function(o){var t=0;w.forEach(function(k){var i=o._s.indexOf(k);t+=i<0?-100:o._s.indexOf(" "+k)>=0?3:1});if(o._b.indexOf(s)>=0)t+=5;return[o,t]}).filter(function(x){return x[1]>0}).sort(function(a,b){return b[1]-a[1]}).slice(0,8);
 O.textContent="";sc=-1;r.forEach(function(x,i){var a=document.createElement("a");a.id="as-"+i;a.href=x[0].u;a.setAttribute("role","option");a.setAttribute("aria-selected","false");a.tabIndex=-1;[["small","tl"],["b","b"],["small","a"]].forEach(function(p){if(x[0][p[1]]){var n=document.createElement(p[0]);n.textContent=x[0][p[1]];a.appendChild(n)}});O.appendChild(a)});
 if(!r.length){var p=document.createElement("p");p.textContent="Bulamadım. Başka bir sözcük deneyin: konu, sınıf ya da ürün adı.";O.appendChild(p)}
 D.textContent=r.length?r.length+" sonuç":"Sonuç yok";O.hidden=false;I.setAttribute("aria-expanded","true")}
I.addEventListener("focus",getir);I.addEventListener("input",function(){getir();bul()});
I.addEventListener("keydown",function(e){if(e.key==="ArrowDown"||e.key==="ArrowUp"){if(!O.hidden){e.preventDefault();sec(sc+(e.key==="ArrowDown"?1:sc<0?0:-1))}}else if(e.key==="Enter"){e.preventDefault();var a=qa("a",O)[Math.max(0,sc)];if(a&&!O.hidden)a.click()}else if(e.key==="Escape"&&!O.hidden){e.preventDefault();kapat()}});
document.addEventListener("pointerdown",function(e){if(!e.target.closest(".ara"))kapat()});q(".ara").addEventListener("focusout",function(e){if(e.relatedTarget&&!e.relatedTarget.closest(".ara"))kapat()});
/* son ziyaretten beri yeni: yalnız bu tarayıcıda */
(function(){var o=null,b=new Date().toISOString().slice(0,10);try{o=localStorage.getItem("he-son");localStorage.setItem("he-son",b)}catch(e){}if(!o)return;
 qa("[data-tarih]").forEach(function(l){var t=l.getAttribute("data-tarih"),h=q("h4 a,b",l);if(t&&t>o&&t<=b&&h){var s=document.createElement("span");s.className="yeni-etk";s.textContent="Yeni";h.appendChild(s)}})})();
/* gizli sürpriz: T tuşu ya da ada üç dokunuş, kara tahtaya başka bir atasözü yazılır */
(function(){var n=0,z=0,k=0,za=0,a=q(".ts a"),b=q(".ts-a"),T=q("#tahta");if(!a||!T)return;n=V.soz.indexOf(sz);
 function soz(){n=(n+1)%V.soz.length;var x=V.soz[n],h=x.s.split(""),i=0;clearInterval(za);a.href=b.href=x.u;T.scrollIntoView({behavior:az.matches?"auto":"smooth",block:"center"});
  if(az.matches){a.textContent=x.s;return}a.setAttribute("aria-label",x.s);a.textContent="";za=setInterval(function(){a.textContent+=h[i++];if(i>=h.length){clearInterval(za);a.removeAttribute("aria-label")}},45)}
 document.addEventListener("keydown",function(e){var t=e.target;if(t&&t.closest&&t.closest("input,textarea,[contenteditable]"))return;if((e.key==="t"||e.key==="T")&&!e.ctrlKey&&!e.metaKey&&!e.altKey)soz()});
 var ad=document.querySelector(".yu-ad");if(ad)ad.addEventListener("click",function(e){var s=Date.now();k=s-z<600?k+1:1;z=s;if(k>=3){e.preventDefault();k=0;soz()}})})();
/* karekod */
var K=q("#kare");qa("[data-q]").forEach(function(b){b.addEventListener("click",function(){var k=b.getAttribute("data-q"),x=V.qr[k],t=document.getElementById("qr-"+k);q("#kare-b").textContent=x[0];var o=q(".kare-q",K);o.textContent="";if(t)o.appendChild(t.content.cloneNode(true));q(".kare-a",K).textContent=x[1].replace(/^https:\/\//,"").replace(/\/$/,"");q("a.qr",K).href=x[1];K.showModal()})});
q(".kare-k",K).addEventListener("click",function(){K.close()});K.addEventListener("click",function(e){if(e.target===K)K.close()});
}else{
/* söz söz atasözü */
var P=qa(".sz button"),lt=q("#eb-lit");P.forEach(function(b){b.addEventListener("click",function(){b.classList.add("on");if(P.every(function(x){return x.classList.contains("on")}))lt.hidden=false})});
q("#eb-again").addEventListener("click",function(){P.forEach(function(b){b.classList.remove("on")});lt.hidden=true;P[0].focus()})}
})();
/* ================= biyografi bağlantısı: ?ig ?tt ?yt ?x ?li ?v=ID ================= */
(function(){"use strict";
var YOL=(document.currentScript&&document.currentScript.src||"/yolculuk/").replace(/[^\/]*$/,"");
var K=document.documentElement,izl=document.getElementById("izledin");if(!izl)return;
if(/[?&](lang|dil)=en(&|$)/.test(location.search)){location.replace("/en/"+location.hash);return}
var plat=null,vid=null;location.search.replace(/^\?/,"").split("&").forEach(function(p){var k=p.split("=");if(["ig","tt","yt","x","li"].indexOf(k[0])>-1)plat=k[0];if(k[0]==="v"&&/^[\w-]{6,20}$/.test(k[1]||""))vid=k[1]});
if(!plat&&!vid)return;
var ad={ig:"Instagram'daki",tt:"TikTok'taki",yt:"Kanalımızdaki",x:"X'teki",li:"LinkedIn'deki"},q=function(s){return izl.querySelector(s)};
fetch(YOL+"son.json").then(function(r){return r.json()}).then(function(son){
 var s=vid?(son.hepsi||[]).filter(function(o){return o.id===vid})[0]:null;if(!s)s=(son[plat]||son.yt||[])[0],vid=null;if(!s)return;
 izl.href=s.sayfa;q("img").src=s.kapak;q(".iz-k").textContent=vid?"Az önce izlediğiniz video":son[plat]?ad[plat]+" son videomuz":"Son videomuz";
 q(".iz-b").textContent=s.baslik;q(".iz-i").textContent=s.ileri;izl.hidden=false;K.classList.add("izl")}).catch(function(){});
})();
