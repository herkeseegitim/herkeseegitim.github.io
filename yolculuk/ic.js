/* iç sayfalar: çalgılar, müzik, menü rengi. Bulunanlar yalnız bu tarayıcıda kalır (he-vapur) */
(function(){
"use strict";
var D=document,B=D.body,EN=D.documentElement.lang==="en",q=function(s){return D.querySelector(s)},qa=function(s){return[].slice.call(D.querySelectorAll(s))},ANA="he-vapur",kayit={c:[],ad:""},AZ=matchMedia("(prefers-reduced-motion:reduce)");
try{var k0=JSON.parse(localStorage.getItem(ANA));if(k0&&Array.isArray(k0.c))kayit={c:k0.c.map(String),ad:String(k0.ad||"").slice(0,14)}}catch(e){}
function yaz(){try{localStorage.setItem(ANA,JSON.stringify(kayit))}catch(e){}}
var bas=q(".bs");
if(bas){q(".oy").addEventListener("click",function(){window.BASLIK&&BASLIK.bastan()});
  var kay=function(){B.classList.toggle("kay",scrollY>24)};addEventListener("scroll",kay,{passive:true});kay()}
/* menüde bulunulan bölüm dar ekranda görünür kalsın */
var cur=q('.yu nav [aria-current]');if(cur){var n=cur.parentNode;if(n.scrollWidth>n.clientWidth)n.scrollLeft=cur.offsetLeft-n.clientWidth/2+cur.offsetWidth/2}
/* güvertedeki çalgılar ve adı taşıyan bayraklar */
function guverte(){qa(".ky-v .alt-c").forEach(function(e){var v=kayit.c.indexOf(e.getAttribute("data-c"))>=0;if(v&&!e.src)e.src=e.getAttribute("data-src");e.hidden=!v})}
guverte();
var fla=q(".ky-v .fla");if(fla&&kayit.ad){[].slice.call(kayit.ad.toLocaleUpperCase(EN?"en":"tr")).forEach(function(h,i,a){var f=a.length>1?i/(a.length-1):.5,b=D.createElement("b");b.textContent=h;b.style.left=(14+f*66)+"%";b.style.top=(20+Math.sin(f*Math.PI)*7)+"%";if(h===" ")b.style.visibility="hidden";fla.appendChild(b)})}
/* gizli çalgı */
var cg=q(".ky-c"),not;
function soyle(t){if(!not){not=D.createElement("p");not.className="ky-y";not.setAttribute("role","status");B.appendChild(not)}not.textContent=t;requestAnimationFrame(function(){not.classList.add("v")});clearTimeout(soyle.z);soyle.z=setTimeout(function(){not.classList.remove("v")},4200)}
if(cg&&kayit.c.indexOf(cg.getAttribute("data-c"))<0){cg.hidden=false;cg.addEventListener("click",function(){var c=cg.getAttribute("data-c"),v=q(".ky-v"),a=cg.getBoundingClientRect(),b=v.getBoundingClientRect();kayit.c.push(c);yaz();
  cg.style.transform="translate("+(b.left+b.width*.45-a.left-a.width/2)+"px,"+(b.top+b.height*.7-a.top-a.height/2)+"px) scale(.35)";cg.classList.add("al");
  soyle(EN?cg.getAttribute("data-ad")+" is aboard. The spider’s orchestra is one player bigger.":cg.getAttribute("data-ad")+" vapura bindi. Örümceğin orkestrası bir kişi büyüdü.");setTimeout(function(){guverte();cg.hidden=true;karis()},AZ.matches?0:850)})}
/* müzik: yalnız düğmeye basılınca iner. Başlık sahnesi olan sayfada düğme sahnenindir */
var ses=bas?null:q(".ses"),ctx,ana,kan={},yol_={},t0,acik=false,D0=.25,DL=33.2266667,STEM={1:["1-sef-taban",0],2:["2-klarnet",-.35],3:["3-darbuka",.2],4:["4-kehribar-kadehler",.15],5:["5-bariton-saksofon",0],6:["6-kanun",-.55],7:["7-akordeon",.45],8:["8-tahta-kasik",-.15]};
function calar(k){return k==="1"||kayit.c.indexOf(k)>=0}
function indir(k){return fetch("/yolculuk/muzik/"+STEM[k][0]+".mp3").then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){return ctx.decodeAudioData(b)})}
function ekle(k,b){var s=ctx.createBufferSource(),g=ctx.createGain(),t=Math.max(ctx.currentTime+.08,t0);s.buffer=b;s.loop=true;s.loopStart=D0;s.loopEnd=D0+DL;g.gain.value=0;s.connect(g);if(ctx.createStereoPanner){var p=ctx.createStereoPanner();p.pan.value=STEM[k][1];g.connect(p);p.connect(ana)}else g.connect(ana);s.start(t,D0+(t-t0)%DL);kan[k]=g}
function karis(){if(!ctx||!t0)return;var t=ctx.currentTime,say=0;Object.keys(STEM).forEach(function(k){if(!calar(k))return;say++;if(!yol_[k]){yol_[k]=1;indir(k).then(function(b){ekle(k,b);karis()}).catch(function(){yol_[k]=0})}});Object.keys(kan).forEach(function(k){kan[k].gain.setTargetAtTime(1,t,.18)});ana.gain.setTargetAtTime(acik?Math.min(1,1.5/Math.sqrt(say)):0,t,.09)}
function dug(){var ad=acik?(EN?"Turn the music off":"Müziği kapatın"):(EN?"Turn the music on":"Müziği açın");ses.setAttribute("aria-pressed",acik);ses.setAttribute("aria-label",ad);ses.title=ad}
if(ses&&window.AudioContext){ses.hidden=false;ses.addEventListener("click",function(){acik=!acik;dug();
  if(!ctx){try{ctx=new AudioContext()}catch(e){acik=false;dug();ses.hidden=true;return}ana=ctx.createGain();ana.gain.value=0;ana.connect(ctx.destination);var l=Object.keys(STEM).filter(calar);l.forEach(function(k){yol_[k]=1});Promise.all(l.map(function(k){return indir(k).then(function(b){return[k,b]})})).then(function(r){t0=ctx.currentTime+.1;r.forEach(function(x){ekle(x[0],x[1])});karis()}).catch(function(){acik=false;dug();ctx.close();ctx=null;yol_={}})}
  else{ctx.resume();karis()}});
  D.addEventListener("visibilitychange",function(){if(ctx)D.hidden?ctx.suspend():acik&&ctx.resume()})}
/* son iskele görününce zil çalar */
var son=q(".son.ksa");if(son){var ge=function(){B.classList.toggle("gece",son.getBoundingClientRect().top<70)};addEventListener("scroll",ge,{passive:true});ge()}
if(son&&window.IntersectionObserver)new IntersectionObserver(function(l,o){l.forEach(function(e){if(e.isIntersecting){son.classList.add("gor");o.disconnect()}})},{threshold:.25}).observe(son);
})();
