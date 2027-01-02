# İç sayfaların kabuğu: vapur yolculuğu. build.py'nin en sonunda çalışır, kurulmuş sayfaları giydirir; adres ve metin değiştirmez.
# Çıkanlar: /yolculuk/ic.css, /yolculuk/ic.js, başlık sahnesi olan sayfalarda /yolculuk/bas/*
import re,os,json,hashlib,shutil
OUT,KOK=B["OUT"],B["KOK"]; YD=os.path.join(KOK,"yolculuk"); oku=lambda p:open(p,encoding="utf-8").read()
SAYACSIZ="en/outside-check/index.html"   # çerçevesi 31 Ara'da yenilendi (İdiye "Evet, çerçeveyi yenile"); bu sayfada ziyaret sayacı yok, alt satırı da saydığımızı söylemez
SAYFALAR=[]
for _k,_d,_f in os.walk(OUT):
    if os.sep+"_dh" in _k: continue
    for _n in _f:
        if _n.endswith(".html"):
            _p=os.path.relpath(os.path.join(_k,_n),OUT).replace(os.sep,"/")
            _s=oku(os.path.join(_k,_n))
            if '<header class="ust koyu">' in _s and "/site.css?v=" in _s: SAYFALAR.append((_p,_s))
assert len(SAYFALAR)>380,("kabuk: sayfa az",len(SAYFALAR))

# ---------------------------------------------------------------- hangi sayfa hangi durakta
# bölüm: (çağ, ada resmi, gizli çalgı, menü sırası)
BOL=dict(muze=(0,"dun-muze-3",4,3),sozler=(0,"dun-sozler",2,5),izle=(1,"bugun-izle",3,4),araclar=(1,"bugun-araclar",5,2),dersler=(1,"bugun-dersler",6,1),oyunlar=(1,"bugun-oyunlar",7,0),hakkinda=(0,"dun-kiz-kulesi",8,None),teneffus=(2,"gelecek-kazi",4,None))
ONEK=[("en/inside/","muze"),("icinde-ne-var/","muze"),("atasozleri/","sozler"),("en/proverbs/","sozler"),("unutulmaya","sozler"),("en/tools/","araclar"),("en/outside-check/","araclar"),("en/vitrin/","araclar"),("araclar/","araclar"),("vitrin/","araclar"),("canta/","araclar"),("kontrol/","araclar"),("konu/","araclar"),
 ("atolyeler/","dersler"),("sinif/","dersler"),("brans/","dersler"),("hakkinda/","hakkinda"),("gizlilik/","hakkinda"),("en/about/","hakkinda"),("en/privacy/","hakkinda"),("404","teneffus"),
 ("video/","izle"),("videolar/","izle"),("filmler/","izle"),("iki-yol/","izle"),("emin-misin/","izle"),("en/videos/","izle"),("en/films/","izle"),("en/two-ways/","izle"),("en/are-you-sure/","izle")]
URUN={"ciztahta":"araclar","yaztahta":"araclar","eklenti":"araclar"}
def bolum(p,s):
    if p.startswith("urun/"):
        ad=p.split("/")[1]
        for k,v in URUN.items():
            if k in ad: return v
        return "oyunlar" if re.search(r"oyun|meyve|atasozu",ad) else "dersler"
    if p.startswith("en/tools/") and p.count("/")>2:   # Türkçe eşiyle aynı durak
        return "araclar" if re.search(r"chrome-ext|tahta",p) else "oyunlar" if re.search(r"proverb|fruit",p) else "dersler"
    for k,v in ONEK:
        if p.startswith(k): return v
    print("UYARI: kabuk, durağı yazılmamış sayfa Araçlar'da duruyor:",p); return "araclar"   # yeni klasör gece kurulumunu durdurmaz
MENU={"tr":[("Oyunlar","/#oyunlar"),("Dersler","/atolyeler/"),("Araçlar","/araclar/"),("Müze","/icinde-ne-var/"),("İzle","/videolar/"),("Sözler","/atasozleri/"),("Bilinmeyen","/bilinmeyen/")],
      "en":[("Games","/en/#games"),("Lessons","/en/#lessons"),("Tools","/en/tools/"),("Museum","/en/inside/"),("Watch","/en/videos/"),("Words","/en/proverbs/"),("Unknown","/en/unknown/")]}
L={"tr":dict(ev="/",eva="Herkese Eğitim ana sayfa",ana="Ana menü",ses="Müziği açın",kapa="Müziği kapatın",cal="Gizli çalgı",yine="Baştan oynat",sa="Sesi açın",sk="Sesi kapatın"),
   "en":dict(ev="/en/",eva="Herkese Eğitim, English home",ana="Main",ses="Turn the music on",kapa="Turn the music off",cal="A hidden instrument",yine="Play again",sa="Turn the sound on",sk="Turn the sound off")}
CALGI={2:("dun-klarnet","Klarnet","Clarinet"),3:("bugun-darbuka","Darbuka","Darbuka"),4:("gelecek-kadehler","Kehribar kadehler","Amber glasses"),5:("bugun-saksofon","Bariton saksofon","Baritone sax"),6:("bugun-kanun","Kanun","Kanun"),7:("bugun-akordeon","Akordeon","Accordion"),8:("bugun-kasik","Tahta kaşık","Wooden spoons")}
YER={6:(28.5,80.2,13.4),2:(14.2,83.9,10.4),3:(19.4,84.2,9.8),4:(28.2,84.4,9),5:(53.2,84.6,10),8:(58.6,84.6,7.6),7:(67.4,87.2,14.5)}
GEMI=("ic-gemi-dun-kadran","ic-gemi-kil-kadran","ic-gemi-kehribar-kadran")

# ---------------------------------------------------------------- renkler: eski kahverengi takım, çağın takımına çevrilir
RENK={}
def _r(h,ad):
    for x in h.split(): RENK[x.upper()]=f"var(--{ad})"
_r("#FFF4DE #EFE3CC #F7F0E1 #FAF2E7 #FFE7DD #FFF3D6 #EDE3D6 #EDE1CB #E9E1CF #E9DCC4 #E6D8BD #CFE0E8","ak"); _r("#CDBFAE #CDBFA8 #BFAF95 #BFAF92 #C2B5A2 #A8987E","ak2")
_r("#9A1B15 #A3480A #A0520A","kirk"); _r("#6B5E55 #8A7660 #6B5E52 #6B5B4E #5A4632 #6B4A00 #231B1B","yum"); _r("#FCE9C4 #FBE3CF","z2"); _r("#E9DCCB #F7EEDC #FFF9F0","z1"); _r("#4D433B #6B5D52 #4A403A #4A3826","sahne2"); _r("#2F3A33","sahne"); _r("#8B5A2B #8A5A2B","cet")
RGBA=[(r"42,\s*28,\s*16","var(--mrgb)"),(r"42,\s*36,\s*32","var(--srgb)"),(r"255,\s*244,\s*222","255,255,255"),(r"255,\s*251,\s*242","255,255,255"),(r"242,\s*138,\s*30","var(--trgb)")]
def cevir(v):
    v=re.sub(r"#[0-9A-Fa-f]{6}\b",lambda m:RENK.get(m[0].upper(),m[0]),v)
    for a,b in RGBA: v=re.sub(r"rgba\("+a+",",f"rgba({b},",v)
    return v
def kurallar(css):
    """site.css'ten yalnız sabit renkli bildirimler: aynı seçici, çağ rengiyle"""
    css=re.sub(r"/\*.*?\*/","",css,flags=re.S); cik=[];i=0;n=len(css)
    def blok(i):
        d=0
        for j in range(i,n):
            if css[j]=="{": d+=1
            elif css[j]=="}":
                d-=1
                if not d: return j
        raise AssertionError("kabuk: css kapanmıyor")
    def coz(par):
        o=[]
        for sec,bil in re.findall(r"([^{}]+)\{([^{}]*)\}",par):
            sec=sec.strip()
            if sec.startswith((":root","@font","from","to")) or re.match(r"[\d.%,\s]+$",sec): continue
            y=[]
            for b in re.split(r";(?![^(]*\))",bil):
                if ":" in b and (c:=cevir(b))!=b: y.append(c.strip())
                elif re.match(r"\s*color:var\(--krem\)",b): y.append("color:var(--ak)")
            if y: o.append(sec+"{"+";".join(y)+"}")
        return "".join(o)
    while (a:=css.find("{",i))>=0:
        bas_=css[i:a].strip(); son_=blok(a)
        if bas_.startswith("@media"):
            ic=coz(css[a+1:son_])
            if ic: cik.append(bas_+"{"+ic+"}")
        elif not bas_.startswith("@"): cik.append(coz(css[i:son_+1]))
        i=son_+1
    return "".join(cik)
anac=oku(os.path.join(YD,"ana.css"))
def al(onek):
    """ana.css'ten seçicisi verilen başlangıçlardan birine uyan kurallar (ortam kuralları içinde de)"""
    css=re.sub(r"/\*.*?\*/","",anac,flags=re.S); o=[]
    def uy(sec): return all(any(p.strip().startswith(x) for x in onek) or re.match(r"html\[lang=en\] \.cikis",p.strip()) for p in re.split(r",(?![^(\[]*[)\]])",sec))
    for m in re.finditer(r"(@media[^{]+)\{((?:[^{}]+\{[^{}]*\})*)\s*\}|(@keyframes[^{]+)\{((?:[^{}]+\{[^{}]*\})*)\s*\}|([^{}@]+)\{([^{}]*)\}",css):
        if m[1]:
            ic="".join(a.strip()+"{"+b+"}" for a,b in re.findall(r"([^{}]+)\{([^{}]*)\}",m[2]) if uy(a))
            if ic: o.append(m[1].strip()+"{"+ic+"}")
        elif m[3]:
            if m[3].split()[1] in ("zil","kuy","dalga","yan","fla"): o.append(m[3].strip()+"{"+m[4]+"}")
        elif m[5] and uy(m[5]): o.append(m[5].strip()+"{"+m[6]+"}")
    return "".join(o)
ic_css=kurallar(oku(os.path.join(OUT,"site.css")))+al((".yu",".ses",".son",".isk",".pano",".zil-b",".cikis-",".odev",".mik",".ayak",".fn",".dal",".alt-c",".fla"))+oku(os.path.join(YD,"ic.css"))
ic_css=re.sub(r"(^|[{},])\.son(?=[\s.{:>,])",r"\1footer.son",ic_css)
def damga(*b): return hashlib.sha256("".join(b).encode()).hexdigest()[:8]
OY=os.path.join(OUT,"yolculuk"); open(os.path.join(OY,"ic.css"),"w",encoding="utf-8").write(ic_css); _js=oku(os.path.join(YD,"ic.js")); open(os.path.join(OY,"ic.js"),"w",encoding="utf-8").write(_js)
VC,VJ=damga(ic_css),damga(_js); _sef=re.search(r"/yolculuk/sef\.js\?v=\w+",oku(os.path.join(OUT,"index.html")))[0]

# ---------------------------------------------------------------- örümcekli başlıklar
BD=os.path.join(YD,"bas"); BASL=json.loads(oku(os.path.join(BD,"sayfa.json"))); os.makedirs(os.path.join(OY,"bas"),exist_ok=True)
_mot=oku(os.path.join(BD,"orumcek.js")); open(os.path.join(OY,"bas","orumcek.js"),"w",encoding="utf-8").write(_mot); VM=damga(_mot); BJ={}
for ad,s in BASL.items():
    j=oku(os.path.join(BD,ad+".js")); i=j.index("ORUMCEK("); j="(function(){var OLCU="+json.dumps(s["OLCU"],separators=(",",":"))+",BIR="+json.dumps(s["BIR"],separators=(",",":"))+";\n"+j[i:]+"})();\n"
    open(os.path.join(OY,"bas",ad+".js"),"w",encoding="utf-8").write(j); BJ[ad]=damga(j)
for f in os.listdir(os.path.join(BD,"img")): shutil.copy(os.path.join(BD,"img",f),os.path.join(OY,"bas",f))
for f in ("sefp-kil.webp","sefp-gece.webp"): shutil.copy(os.path.join(YD,"img",f),os.path.join(OY,"bas",f))
BAS_SAYFA={"atolyeler/index.html":"dersler","araclar/index.html":"araclar","en/tools/index.html":"araclar","icinde-ne-var/index.html":"muze","en/inside/index.html":"muze","videolar/index.html":"izle","en/videos/index.html":"izle","atasozleri/index.html":"sozler","en/proverbs/index.html":"sozler","filmler/index.html":"filmler","en/films/index.html":"filmler","hakkinda/index.html":"hakkinda","en/about/index.html":"hakkinda","gizlilik/index.html":"gizlilik","en/privacy/index.html":"gizlilik"}
YINE='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.6-5.7M17.6 2.6v4.3h-4.3" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------------------------------------------------------------- parçalar
def _parca(dil):
    a=oku(os.path.join(OUT,"en/index.html" if dil=="en" else "index.html")); ses=re.search(r'<button class="ses".*?</button>',a,re.S)[0]; son=a[a.rindex('<footer class="son"'):a.index("</footer>",a.rindex('<footer class="son"'))+9]
    i=son.index('<div class="dal m"'); j=son.index('<div class="ayak">'); son=son[:i]+'<div class="dal m" data-c="gece2"><i></i></div><div class="dal o" data-c="gece1"><i></i></div></div>\n'+son[j:]
    assert son.count("<div")==son.count("</div>"),"kabuk: alt bölüm dengesiz"
    return re.sub(r' id="[^"]*"',"",ses),son.replace('<footer class="son" id="son">','<footer class="son ksa cikis">')
SES,SON={},{}
for _d in ("tr","en"): SES[_d],SON[_d]=_parca(_d)
DUR={_d:re.search(r'<button class="dur".*?</button>',oku(os.path.join(OUT,"en/index.html" if _d=="en" else "index.html")),re.S)[0] for _d in ("tr","en")}  # dürbünlü arama düğmesi (yolculuk/durbun.js, durbun.css)
def ust(dil,bol,cag,dug,sahneli):
    l=L[dil]; k=BOL[bol][3]; nav="".join(f'<a href="{h}"'+(' aria-current="true"' if i==k else "")+f">{a}</a>" for i,(a,h) in enumerate(MENU[dil]))
    ses=SES[dil]
    if sahneli: ses=re.sub(r'aria-label="[^"]*" title="[^"]*"',f'aria-label="{l["sa"]}" title="{l["sa"]}" data-a="{l["sa"]}" data-k="{l["sk"]}"',ses)
    return f'<header class="yu"{"" if sahneli else f" data-c={chr(34)}{cag}{chr(34)}"}><a class="yu-ad" href="{l["ev"]}" aria-label="{l["eva"]}"><img class="ev" src="/yolculuk/img/gulen-gemi.svg" width="34" height="34" alt="">Herkese Eğitim</a><nav aria-label="{l["ana"]}">{nav}</nav>{dug}{DUR[dil]}{ses}</header>'
def kiyi(dil,bol,kapak=None):
    cag,ada,cal,_=BOL[bol]; c=CALGI[cal]; ad=c[2 if dil=="en" else 1]
    alt="".join(f'<img class="alt-c" data-c="{k}" hidden data-src="/yolculuk/img/{CALGI[k][0]}.webp" alt="" style="left:{x}%;top:{y}%;width:{w}%">' for k,(x,y,w) in YER.items())
    perde_=f'<img class="ky-p" src="{kapak}" alt="">' if kapak else ""
    return (f'<div class="kiyi"><div class="ky-g" aria-hidden="true"><i></i></div><div class="ky-d d1" aria-hidden="true"></div><img class="ky-a" src="/yolculuk/img/ic-{ada}.webp" alt="" width="760" height="720">{perde_}<div class="ky-d d2" aria-hidden="true"></div>'
      f'<div class="ky-v" aria-hidden="true"><img src="/yolculuk/img/{GEMI[cag]}.webp" alt="" width="520" height="433">{alt}<p class="fla"></p></div><div class="ky-d d3" aria-hidden="true"></div>'
      f'<button class="ky-c" type="button" data-c="{cal}" data-ad="{ad}" aria-label="{L[dil]["cal"]}: {ad}" hidden><img src="/yolculuk/img/{c[0]}.webp" alt=""></button></div>')
def baslik(dil,ad,sayfa):
    t=BASL[ad][dil]; return (f'<section class="bs b-{ad}" data-bas="{ad}" data-yol="/yolculuk/bas/"><canvas aria-hidden="true"></canvas><div class="bs-y"><h1>{t["h1"]}</h1><p>{t["p"]}</p><button class="oy" type="button">{YINE}{L[dil]["yine"]}</button></div></section>')

# ---------------------------------------------------------------- giydir
# sahnenin söylediği başlık ve ilk cümle gövdede ikinci kez durmaz; gerisi olduğu yerde kalır
_LB='<div class="liste-bas"><div class="makale"><h1>%s</h1><p>%s</p></div>'
BAS_SIL={
"atolyeler/index.html":[(_LB%("Dersler","Öğrenme çıktılarına bağlı atölyeler ve oyunlar. Sınıfa ya da branşa göre süzün."),'<div class="liste-bas tek">')],
"araclar/index.html":[(_LB%("Araçlar","Tahtada ve tarayıcıda açılan araçlar."),'<div class="liste-bas tek">')],
"icinde-ne-var/index.html":[(_LB%("Müze","Bir zamanlar her evde olan aletler. Vitrine girin, içini açın, bugünküyle karşılaştırın.")+"</div>","")],
"en/tools/index.html":[("<h1>Tools</h1>",""),("They open in your browser. Most need no install, none asks for an account.</p>","</p>")],
"en/inside/index.html":[('<section class="en-pbas"><h1>Museum</h1>\n<p>Tools every home once had. Step up to a case, open it up and compare it with today.</p></section>',"")],
"videolar/index.html":[("<h1>Videolar</h1><p>Kısa sorular, atasözleri, özel günler ve tanıtımlar. ","<p>")],
"en/videos/index.html":[("<h1>In English · Videos</h1><p>Videos made in English, one shop for each series.</p>","")],
"atasozleri/index.html":[("<h1>Unutulan sözler,<br>söylendikçe yaşar</h1>","")],
"en/proverbs/index.html":[("<h1>Turkish proverbs, word for word</h1>\n<p>Old Turkish sayings, first translated literally, then explained. ","<p>")],
"filmler/index.html":[('<h1>Seri filmler</h1><p class="fl-giris">Her dizi 14 bölüm, bölümler tek filmde bir arada. ','<p class="fl-giris">')],
"en/films/index.html":[('<h1>Films</h1><p class="fl-giris">Each series has 14 episodes, put together in one film. ','<p class="fl-giris">')],
"hakkinda/index.html":[("<h1>İdiye Ökten</h1>",'<h2 class="hk-ad">İdiye Ökten</h2>')],
"en/about/index.html":[('<h1 lang="tr">İdiye Ökten</h1>','<h2 class="hk-ad" lang="tr">İdiye Ökten</h2>')],
"gizlilik/index.html":[("<h1>Gizlilik</h1>","")],
"en/privacy/index.html":[("<h1>Privacy</h1>","")]}
def tur(p,y):
    """sayfa biçimi: tek video sinemada, tek söz kitapta durur"""
    if re.match(r"video/|en/two-ways/.+/index",p) and '<div class="soz-sayfa' in y: return " s-sinema"
    if re.match(r"(filmler|en/films)/.+/index",p) and '<article class="fl-sayfa' in y: return " s-sinema s-film"
    if '<ul class="kartlar' in y and bolum(p,y)=="dersler": return " s-raf"
    if re.match(r"urun/|en/tools/.+/index|emin-misin/|en/are-you-sure/|iki-yol/|en/two-ways/index|konu/|kontrol/|en/outside-check/|canta/",p): return " s-tez"
    if re.match(r"(atasozleri|en/proverbs)/.+/index",p) and '<div class="soz-sayfa' in y: return " s-kitap"
    return ""
TERS={}   # İngilizce sayfa -> Türkçe eşi: Türkçe sayfanın dil düğmesinden
for _p,_s in SAYFALAR:
    _m=re.search(r'<a class="dil" href="(/en/[^"]+)"',_s)
    if _m: TERS.setdefault(_m[1],"/"+_p.replace("index.html",""))
_say={}
for p,s in SAYFALAR:
    dil="en" if re.search(r'<html[^>]*lang="en"',s) else "tr"; bol=bolum(p,s); cag=BOL[bol][0]; bas_=BAS_SAYFA.get(p); h1o=len(re.findall(r"<h1\b",s)); y=s
    if bas_:
        for a,b in BAS_SIL[p]:
            if y.count(a)==1: y=y.replace(a,b,1)
            else:   # metin değişmiş: gövdedeki başlık ikinci derece başlık olarak kalır, yayın durmaz
                print("UYARI: kabuk, başlık metni değişmiş:",p); i=y.find("<main"); y=y[:i]+re.sub(r"<h1\b([^>]*)>(.*?)</h1>",r"<h2\1>\2</h2>",y[i:],count=1,flags=re.S)
    _k=re.search(r'<button class="vid[^>]*>\s*<img src="([^"]+)"',y) or re.search(r'<main.*?<img src="(/img/[^"]+)"',y,re.S); kap=_k[1] if bol=="izle" and _k else None
    m=re.search(r'<header class="ust koyu">.*?</header>',y,re.S); dug=re.search(r'<a class="dil"[^>]*>.*?</a>',m[0]); assert dug,("kabuk: dil düğmesi",p)
    es=re.search(r'<link rel="alternate" hreflang="tr" href="https://herkeseegitim\.com(/[^"]*)"',y)
    if dil=="en": es=es[1] if es else TERS.get("/"+p.replace("index.html",""))
    dug=dug[0].replace('class="dil"','class="dil yu-d"')
    if dil=="en": dug=re.sub(r">T[^<]*</a>$",' aria-label="Türkçe">TR</a>',dug)
    if dil=="en" and es: dug=re.sub(r'href="[^"]*"','href="'+es+'"',dug,count=1)
    y=y.replace(m[0],ust(dil,bol,cag,dug,bool(bas_))+(baslik(dil,bas_,p) if bas_ else kiyi(dil,bol,kap)),1)
    f=re.search(r'<footer class="cikis".*?</footer>',y,re.S); assert f,("kabuk: alt bölüm",p); y=y.replace(f[0],SON[dil],1)
    if p==SAYACSIZ:
        a=" We count how many times each page is opened. Videos load only when you tap them."; assert y.count(a)==1,p; y=y.replace(a,"",1); assert "goatcounter" not in y and "count.js" not in y,p
    y,n=re.subn(r"<body(?: class=\"([^\"]*)\")?",lambda q:f'<body class="{(q[1]+" ") if q[1] else ""}vp c{cag} k-{bol}{" bsl z-"+bas_ if bas_ else ""}{tur(p,y)}"',y,1); assert n==1,p
    y=re.sub(r'(<link rel="stylesheet" href="/site\.css\?v=\w+">)',rf'\1<link rel="stylesheet" href="/yolculuk/ic.css?v={VC}">',y,1)
    _bit=(f'<script src="{_sef}"></script><script src="/yolculuk/bas/orumcek.js?v={VM}"></script><script src="/yolculuk/bas/{bas_}.js?v={BJ[bas_]}"></script>' if bas_ else "")+f'<script src="/yolculuk/ic.js?v={VJ}"></script></body>'
    y=y.replace("</body>",_bit,1); y=re.sub(r'<meta name="theme-color" content="[^"]*">','<meta name="theme-color" content="'+("#B9CEDB","#6CC8E6","#FFC04A")[cag]+'">',y)
    if re.match(r"urun/|en/tools/.+/index",p):   # ana düğme ilk cümlenin hemen altında
        d=re.search(r'<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px">.*?</div>\n?',y,re.S); k=re.search(r'</h1>\s*<p.*?</p>',y,re.S)
        if d and k and 'class="kur' not in y: y=y.replace(d[0],"",1); k=re.search(r'</h1>\s*<p.*?</p>',y,re.S); y=y[:k.end()]+d[0].strip().replace("margin-top:24px","margin:20px 0 24px")+y[k.end():]
    if p=="404.html": y,_n=re.subn(r'<p class="tebesir">(.*?)</p>',r'<h1 class="tebesir">\1</h1>',y,count=1,flags=re.S); h1o+=_n
    if p=="urun/basit-makineler/index.html":
        assert y.count('<div class="kutu"><h2>Kimin için')==1,p; y=y.replace('<div class="kutu"><h2>Kimin için','<p class="dar-not">Bu atölye tahtada ve bilgisayarda rahat çalışır.</p><div class="kutu"><h2>Kimin için',1)
    # gövdeye yazılmış eski renkler
    y=re.sub(r'(\sstyle=")([^"]*)(")',lambda q:q[1]+cevir(q[2])+q[3],y); y=re.sub(r"(<style[^>]*>)(.*?)(</style>)",lambda q:q[1]+cevir(q[2])+q[3],y,flags=re.S)
    y=re.sub(r'<p style="margin-top:36px;display:flex;[^"]*">','<p class="onson">',y); y=y.replace('<a href="/#kitaplik">Kitaplık</a>','<a href="/araclar/">Araçlar</a>')
    assert len(re.findall(r"<h1\b",y))==h1o,("kabuk: h1",p,h1o)
    assert y.count("<main")==1 and "ust koyu" not in y,p
    open(os.path.join(OUT,p),"w",encoding="utf-8").write(y); _say[bol]=_say.get(bol,0)+1
print("kabuk:",sum(_say.values()),"sayfa",_say,"| ic.css",len(ic_css)//1024,"KB")

# ---------------------------------------------------------------- BİLİNMEYEN: sayfa kendi güvenlik kuralını (CSP) taşır, tek dosyadır. Yalnız başlığı ve menüsü değişir, kutunun kendisi aynı kalır
import base64
_ozet=lambda t:"'sha256-"+base64.b64encode(hashlib.sha256(t.encode()).digest()).decode()+"'"
_bcss,_bjs=oku(os.path.join(BD,"bilinmeyen.css"))+".atla{position:fixed;left:12px;top:-80px;z-index:60;background:#D9F23B;color:#10122e;padding:12px 16px;border-radius:10px;font-weight:700}.atla:focus{top:12px}",oku(os.path.join(BD,"_bilinmeyen.js"))+'document.querySelector(".oy").addEventListener("click",function(){BASLIK.bastan()});\n'
open(os.path.join(OY,"bas","bilinmeyen.css"),"w",encoding="utf-8").write(_bcss); open(os.path.join(OY,"bas","bilinmeyen.js"),"w",encoding="utf-8").write(_bjs)
def _kutu(p,dil):
    f=os.path.join(OUT,p); y=oku(f); l=L[dil]; en=dil=="en"
    if 'data-bas="bilinmeyen"' in y: return
    menu="".join(f'<a href="{h}"'+(' aria-current="page"' if i==6 else "")+f">{a}</a>" for i,(a,h) in enumerate(MENU[dil]))
    ses=re.sub(r'aria-label="[^"]*" title="[^"]*"',f'aria-label="{l["sa"]}" title="{l["sa"]}" data-a="{l["sa"]}" data-k="{l["sk"]}"',SES[dil])
    dug=f'<a class="yu-d" href="{"/bilinmeyen/" if en else "/en/unknown/"}" hreflang="{"tr" if en else "en"}" lang="{"tr" if en else "en"}" aria-label="{"Türkçe" if en else "English"}">{"TR" if en else "EN"}</a>'
    ust_=f'<header class="yu"><a class="yu-ad" href="{l["ev"]}" aria-label="{l["eva"]}"><img class="ev" src="/yolculuk/img/gulen-gemi.svg" width="34" height="34" alt="">Herkese Eğitim</a><nav aria-label="{l["ana"]}">{menu}</nav>{dug}{DUR[dil]}{ses}</header>'
    soz=[re.sub("<[^>]+>","",re.search(r'id="soz%d">(.*?)</p>'%i,y)[1]).strip().rstrip(".") for i in (1,2)]
    bs=f'<section class="bs" data-bas="bilinmeyen" data-yol="/yolculuk/bas/"><canvas aria-hidden="true"></canvas><div class="bs-y"><h1>{"The Unknown" if en else "Bilinmeyen"}</h1><p>{soz[0]}. {soz[1]}.</p><button class="oy" type="button">{YINE}<span>{l["yine"]}</span></button></div></section>'
    y,n=re.subn(r'(?:<a class="siteye[^>]*>.*?</a>)+',lambda m:ust_+"\n"+bs,y,count=1,flags=re.S); assert n==1,p
    a='<h1><a href="#" id="ev">'; assert y.count(a)==1,p; y=y.replace(a,'<div><a href="#" id="ev">').replace("</a></h1>\n","</a></div>\n",1)
    y,n=re.subn(r"<body([^>]*)>",lambda m:'<body class="vp b-bil"'+m[1]+'><a class="atla" href="#f">'+('Skip to the box' if en else 'Kutuya geç')+'</a>',y,count=1); y=y.replace("</head>",f'<link rel="stylesheet" href="/yolculuk/bas/bilinmeyen.css?v={damga(_bcss)}"></head>',1)
    a="if((window.pageYOffset||0)>80){try{window.scrollTo({top:0,"; assert y.count(a)==1,p
    esk=next(t for t in re.findall(r"<script>(.*?)</script>",y,re.S) if a in t); yeni=esk.replace(a,"{try{window.scrollTo({top:$('f').getBoundingClientRect().top+window.pageYOffset-28,",1)
    a="\n$('q').focus();\n"; assert yeni.count(a)==1,p; yeni=yeni.replace(a,"\n$('q').focus({preventScroll:true});\n",1)  # telefonda sayfa başlıktan başlasın
    assert _ozet(esk) in y,("kutu CSP",p); y=y.replace(_ozet(esk),_ozet(yeni),1).replace(esk,yeni,1)
    m=re.search(r'content="(default-src[^"]*)"',y)[1]; c=m.replace("script-src ","script-src 'self' ").replace("style-src ","style-src 'self' ").replace("img-src ","img-src 'self' ").replace("font-src ","font-src 'self' ").replace("connect-src 'none'","connect-src 'self'"); assert c.count("'self'")==5,p; y=y.replace(m,c,1)
    y=y.replace("</body>",f'<script src="{_sef}"></script><script src="/yolculuk/bas/bilinmeyen.js?v={damga(_bjs)}"></script></body>',1)
    assert len(re.findall(r"<h1\b",y))==1,p; open(f,"w",encoding="utf-8").write(y)
for _p,_d in (("bilinmeyen/index.html","tr"),("en/unknown/index.html","en")):
    try: _kutu(_p,_d)
    except (AssertionError,StopIteration,TypeError) as _h: print("UYARI: kutu sayfası değişmiş, eski başlığıyla kaldı:",_p,_h)
print("kutu: başlık ve menü yeni, soru ve cevap kutusu aynı")

# ---------------------------------------------------------------- kutu sayfalarının paylaşım resmi (kaynaktaki eski og.png yerinde durur, sayfa yenisini söyler)
for _p,_r,_a in (("bilinmeyen/index.html","paylas-bilinmeyen.png","Bilinmeyen: örümcek, soru işaretli hamur kutular ve gece göğü"),
                 ("en/unknown/index.html","paylas-bilinmeyen-en.png","The Unknown: a spider, clay boxes with question marks and the night sky")):
    _f=os.path.join(OUT,*_p.split("/")); y=oku(_f); _u=B["SITE"].rstrip("/")+"/img/"+_r
    shutil.copy(os.path.join(KOK,"data","marka",_r),os.path.join(OUT,"img",_r))
    y=re.sub(r'\s*<meta\s[^>]*(?:property|name)="(?:og:image(?::[a-z_]+)?|twitter:image(?::[a-z]+)?)"[^>]*>',"",y)
    y=y.replace("</title>",f'</title>\n<meta property="og:image" content="{_u}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{_a}">\n<meta name="twitter:image" content="{_u}">',1)
    if y.count(_u)==2: open(_f,"w",encoding="utf-8").write(y)
    else: print("UYARI: paylaşım resmi yenilenemedi:",_p)

# ---------------------------------------------------------------- dürbünlü arama: menüsü olan her sayfaya aynı css ve js
_dc,_dj=oku(os.path.join(YD,"durbun.css")),oku(os.path.join(YD,"durbun.js")); _n=0
for _k,_,_fs in os.walk(OUT):
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _p=os.path.join(_k,_f); y=oku(_p)
        if '<button class="dur"' not in y or "/yolculuk/durbun.js" in y: continue
        y=y.replace("</head>",f'<link rel="stylesheet" href="/yolculuk/durbun.css?v={damga(_dc)}"></head>',1); i=y.rindex("</body>")
        open(_p,"w",encoding="utf-8").write(y[:i]+f'<script src="/yolculuk/durbun.js?v={damga(_dj)}"></script>'+y[i:]); _n+=1
print("dürbün:",_n,"sayfa")
