/* Dürbünlü arama: menüdeki düğme açar. Sonuçlar tekneyle gelir. Aramalar cihazdan çıkmaz. */
(function(){"use strict";
var B=document.querySelector(".yu .dur");if(!B)return;
var EN=(document.documentElement.lang||"tr").slice(0,2)==="en"||/^\/en\//.test(location.pathname),YOL=(document.currentScript.src||"/yolculuk/durbun.js").replace(/[^\/]*$/,""),KOK=YOL.replace(/yolculuk\/$/,"");
var M=EN?{ad:"Search the site",ne:"What are you looking for?",kap:"Close",ip:"Type a word and the view comes into focus",or:["cassette","bird","holidays"],or_:"For example",yok:"Nothing on the horizon. Try another word: a topic, a grade or a tool.",bir:"1 result",say:function(n){return n+" results"},cok:function(n,a,b){return a===b?"The last of "+n+" results":a+"–"+b+" of "+n+" results"},son:"Next ones",bas:"Back to the first",hata:"The search list did not load. Close this and try again."}
:{ad:"Sitede ara",ne:"Ne arıyorsunuz?",kap:"Kapat",ip:"Bir sözcük yazın, görüntü netleşsin",or:["kaset","yüzdeler","yoğurt"],or_:"Örneğin",yok:"Ufukta bir şey görünmüyor. Başka bir sözcük deneyin: konu, sınıf ya da ürün adı.",bir:"1 sonuç",say:function(n){return n+" sonuç"},cok:function(n,a,b){return a===b?n+" sonucun sonuncusu":n+" sonuç, "+a+"–"+b+" arası"},son:"Sonrakiler",bas:"Baştakiler",hata:"Arama listesi açılmadı. Kapatıp yeniden deneyin."};
/* tür: [tekne rengi, ufuktaki ada] */
var T={"Müze":[1,"m"],"Museum":[1,"m"],"Video":[2,"v"],"Film":[2,"v"],"Story":[2,"v"],"Oyun":[3,"o"],"Game":[3,"o"],"Sınıf":[4,"d"],"Branş":[4,"d"],"Atölye":[4,"d"],"Workshop":[4,"d"],"Sayfa":[4,""],"Page":[4,""],"Atasözü":[5,"s"],"Proverb":[5,"s"],"Araç":[6,"a"],"Tool":[6,"a"],"2050":[7,"k"],"Bilinmeyen":[7,""],"Unknown":[7,""]};
var ADA={m:"ic-dun-muze-3",v:"ic-bugun-izle",o:"ic-bugun-oyunlar",d:"ic-bugun-dersler",s:"ic-dun-sozler",a:"ic-bugun-araclar",k:"ic-gelecek-kazi"};
var K,I,O,D,S,A,TK,X=null,bek=0,kalan={},son=[],kare=0,zam=0,once=null,EN_COK=8,TUM=[],bas=0,NX,az=window.matchMedia("(prefers-reduced-motion: reduce)");
function el(a,c,p){var e=document.createElement(a);if(c)e.className=c;if(p)p.appendChild(e);return e}
function sade(s){return(s||"").toLocaleLowerCase("tr").replace(/[âàá]/g,"a").replace(/î/g,"i").replace(/û/g,"u").replace(/ı/g,"i").replace(/i̇/g,"i").replace(/ş/g,"s").replace(/ç/g,"c").replace(/ğ/g,"g").replace(/ü/g,"u").replace(/ö/g,"o").replace(/[^a-z0-9%+]+/g," ").trim()}
function kur(){
 K=el("dialog","du");K.setAttribute("aria-label",M.ad);
 K.innerHTML='<div class="du-ic" aria-hidden="true"><div class="du-gok"><i class="du-gn"></i><i class="du-b1"></i><i class="du-b2"></i><img class="du-ada sol" alt=""><img class="du-ada sag" alt=""><div class="du-vp"><img src="'+YOL+'img/ic-gemi-kil-kadran.webp" alt=""></div></div><div class="du-su"><div class="du-dl a"></div><div class="du-dl b"></div><div class="du-dl c"></div></div></div><div class="du-son"></div><div class="du-cam" aria-hidden="true"></div><img class="du-cer" alt=""><div class="du-tk" aria-hidden="true"><img src="'+YOL+'img/sef-kil.webp" width="398" height="249" alt=""><i></i></div><form class="du-f" role="search"><label class="du-gz" for="du-ara"></label><input id="du-ara" type="search" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></form><div class="du-dw"><p class="du-d" role="status"></p><button class="du-nx" type="button" hidden></button></div><div class="du-or" role="group"></div><button class="du-x" type="button"><svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" aria-hidden="true"><path d="M3 3l12 12M15 3L3 15"/></svg><span></span></button>';
 var q=function(s){return K.querySelector(s)};I=q("input");O=q(".du-son");D=q(".du-d");S=q(".du-cer");A=[q(".du-ada.sol"),q(".du-ada.sag")];TK=q(".du-tk");
 q("label").textContent=M.ad;I.placeholder=M.ne;q(".du-x span").textContent=M.kap;q(".du-x").title=M.kap;q(".du-or").setAttribute("aria-label",M.or_);
 M.or.forEach(function(s){var b=el("button","",q(".du-or"));b.type="button";b.textContent=s;b.addEventListener("click",function(){I.value=s;bul();cevir();if(!K.classList.contains("dik"))I.focus()})});
 NX=q(".du-nx");NX.addEventListener("click",function(){bas=bas+EN_COK<TUM.length?bas+EN_COK:0;kalan={};goster(TUM.length,sade(I.value));cevir()});
 q(".du-x").addEventListener("click",kapat);K.addEventListener("cancel",function(e){e.preventDefault();kapat()});
 q("form").addEventListener("submit",function(e){e.preventDefault();var a=O.querySelector("a");if(!a)return;if(window.matchMedia("(pointer:coarse)").matches)I.blur();else a.click()});
 I.addEventListener("input",function(){bul();cevir()});
 K.addEventListener("keydown",function(e){var y={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key],l=[].slice.call(O.querySelectorAll("a")),i=l.indexOf(document.activeElement);
  if(e.key==="Escape"){e.preventDefault();kapat();return}
  if(y&&l.length){if(document.activeElement===I){if(e.key!=="ArrowDown")return;e.preventDefault();l[0].focus();return}if(i<0)return;e.preventDefault();var s=(e.key==="ArrowDown"||e.key==="ArrowUp")?i+y*(+K.getAttribute("data-s")||1):i+y;if(s<0)I.focus();else l[Math.min(s,l.length-1)].focus();return}
  if(i>=0&&e.key.length===1&&e.key!==" "&&!e.ctrlKey&&!e.metaKey&&!e.altKey)I.focus()});
 document.body.appendChild(K);window.addEventListener("resize",function(){if(K.hasAttribute("open")){olc();bul()}})}
function getir(){if(X||bek)return;bek=1;fetch(KOK+"ara.json").then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){X=d.filter(function(o){return(o.t==="en"||o.u.indexOf("/en/")===0)===EN}).map(function(o){return{o:o,s:" "+sade(o.b+" "+o.a+" "+o.k)+" ",b:sade(o.b),t:" "+sade((o.kd||"")+" "+(o.tl||"")),r:o.kd||o.tl}});bul()}).catch(function(){bek=0;D.textContent=M.hata})}
/* ölçü: çerçevenin camı ekrana göre; tekneler ona sığar */
function olc(){var W=K.clientWidth,H=K.clientHeight,dik=W/H<1.02,s=K.style,p=function(k,v){s.setProperty("--"+k,typeof v==="number"?Math.round(v*10)/10+"px":v)},kes=dik?H*.123:H*.212,sut,tw,rh,yh,kh,t,hz;
 K.classList.toggle("dik",dik);var y=YOL+"durbun/"+(dik?"cerceve-dik":"cerceve")+".webp";if(S.getAttribute("src")!==y)S.src=y;
 var tk=dik?Math.min(92,W*.2,H*.12):Math.min(150,H*.165);p("tkw",tk);p("tt",kes-tk*(dik?1.05:1.13)+(dik?4:3));
 var ih=dik?52:Math.max(46,Math.min(62,H*.075)),it=kes+(dik?10:8),iw=dik?Math.min(W-54,560):Math.min(560,W*.39);p("ih",ih);p("it",it);p("iw",iw);p("dt",it+ih+11);
 if(dik){sut=W>=680?2:1;t=it+ih+(H<620?52:112);tw=Math.min(380,(W-(sut>1?90:42))/sut-6);yh=Math.max(112,tw*.345);kh=tw*.215;rh=yh+kh*.66;p("t",t);p("ks",it+ih+34);hz=t-6;p("aw",Math.min(130,W*.27));p("ah",Math.max(20,hz-(it+ih)-2));p("a1",W*.085)}
 else{t=it+ih+52;var al=H*.875-t;sut=W*.78/4-10>=214?4:W*.8/3-10>=190?3:2;tw=W*.8/sut-6;rh=al/2;var uz=tw*.84<rh-2;tw=Math.min(tw,uz?rh/.84:rh/.66,300);K.classList.toggle("uzun",uz);yh=tw*(uz?.688:.493);kh=tw*.312;p("t",t);hz=t+rh*.2;p("aw",Math.min(W*.165,(hz-H*.09)*1.2));p("ah",hz-H*.1);p("a1",W*.115)}
 if(dik)K.classList.remove("uzun");
 p("hz",hz);p("tw",tw);p("yh",yh);p("kh",kh);p("th",K.classList.contains("uzun")?tw*.838:dik?yh+kh*.62:tw*.657);p("rh",dik?rh+6:rh);p("bo",dik?8:Math.max(6,Math.min(26,(W*.79-tw*sut)/Math.max(1,sut-1))));p("fb",dik?17.5:Math.max(15.5,Math.min(19,tw*.066)));p("sc",K.classList.contains("uzun")?"2":"1");K.setAttribute("data-s",sut);EN_COK=dik?8:sut+2;p("or",W*.39)}
function cevir(){TK.classList.remove("don");void TK.offsetWidth;TK.classList.add("don");if(az.matches)return;clearInterval(zam);var n=5;zam=setInterval(function(){kare=(kare+1)%4;TK.lastElementChild.style.backgroundPosition=kare*100/3+"% 0";if(--n<1)clearInterval(zam)},45)}
function ara_(w,s){return X.map(function(x,i){var t=0;w.forEach(function(k){var j=x.s.indexOf(k);t+=j<0?(x.t.indexOf(" "+k)>=0?1:-100):x.s.indexOf(" "+k)>=0?3:1;if((" "+x.b).indexOf(" "+k)>=0)t+=2});if(x.b.indexOf(s)>=0)t+=5;if(x.b===s)t+=4;return[x,t,i]}).filter(function(z){return z[1]>0}).sort(function(a,b){return b[1]-a[1]||a[2]-b[2]})}
function bul(){bas=0;TUM=[];var s=sade(I.value);if(s.length<2){goster(0,s);return}if(!X){getir();return}
 var w=s.split(" "),r=ara_(w,s);if(!r.length){var kok=w.map(function(k){return k.length>5?k.replace(EN?/(ies|es|s)$/:/(lari|leri|lar|ler|nin|nun|si|su)$/,""):k});if(kok.join()!==w.join())r=ara_(kok,kok.join(" "))}
 TUM=r.map(function(z){return z[0]});goster(r.length,s)}
function goster(n,s){son=TUM.slice(bas,bas+EN_COK);NX.hidden=n<=EN_COK;NX.textContent=bas+EN_COK<n?M.son:M.bas;K.classList.toggle("net",!!son.length);K.classList.toggle("yok",s.length>1&&!son.length&&!!X);
 D.textContent=son.length?(n===1?M.bir:n>son.length?M.cok(n,bas+1,bas+son.length):M.say(n)):s.length>1&&X?M.yok:M.ip;
 var g=[];son.forEach(function(x){var a=(T[x.r]||[4,""])[1];if(a&&g.indexOf(a)<0)g.push(a)});
 A.forEach(function(e,i){if(g[i]){var u=YOL+"img/"+ADA[g[i]]+".webp";if(e.getAttribute("src")!==u){e.classList.remove("var");e.src=u;void e.offsetWidth}e.classList.add("var")}else e.classList.remove("var")});
 diz();O.scrollTop=0}
function tekne(x){var a=el("a","du-t yeni k"+(T[x.r]||[4])[0]),g=el("span","du-g",a),k=el("span","du-k",g),y=el("span","du-y",g),b=el("b","",y);a.href=x.o.u;b.textContent=x.o.b;a.className+=x.o.b.length>40?" uz":"";if(x.o.a){el("small","",y).textContent=x.o.a}k.textContent=x.r.toLocaleUpperCase(EN?"en":"tr");a.addEventListener("animationend",function(e){if(e.target===a)a.classList.remove("yeni")});return a}
function diz(){var s=+K.getAttribute("data-s")||1,yeni={},f=document.activeElement,r=null;O.textContent="";
 son.forEach(function(x,i){if(i%s===0){r=el("div","du-sr",O)}var a=kalan[x.o.u]||tekne(x);yeni[x.o.u]=a;a.style.setProperty("--i",i);a.style.setProperty("--dy",(i<s?-60:-230)+"px");a.style.setProperty("--dx",((s-1)/2-i%s)*90+"px");r.appendChild(a);a.classList.remove("oy","ob");if(i===s&&!K.classList.contains("dik"))a.classList.add(son.length-s===1?"ob":"oy");if(i%s===s-1||i===son.length-1){el("div","du-dl "+"bca"[Math.floor(i/s)%3],r).setAttribute("aria-hidden","true")}});
 O.querySelectorAll(".du-t:not(.uz)").forEach(function(a){var b=a.querySelector("b");a.classList.toggle("ks",b.offsetHeight<parseFloat(getComputedStyle(b).fontSize)*1.7)});
 kalan=yeni;if(f&&f.parentNode&&f!==document.activeElement&&O.contains(f))f.focus()}
function ac(){if(!K)kur();once=B;document.documentElement.classList.add("du-acik");K.classList.add("ac");if(K.showModal)K.showModal();else K.setAttribute("open","");olc();if(!I.value)D.textContent=M.ip;getir();I.focus();I.select();setTimeout(function(){K.classList.remove("ac")},700)}
function kapat(){if(K.close)K.close();else K.removeAttribute("open");document.documentElement.classList.remove("du-acik");if(once&&once.focus)once.focus()}
B.setAttribute("data-hazir","");B.addEventListener("click",ac);
})();
