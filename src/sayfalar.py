# build.py içinden exec ile çalışır: liste, sınıf, branş, video sayfaları, çanta, RSS, gizlilik
BRANS_AD = {"fen":"Fen bilimleri","matematik":"Matematik","bilisim":"Bilişim teknolojileri ve yazılım","sinif":"Sınıf öğretmenliği","turkce":"Türkçe","hepsi":"Her branş"}
EK_YOLLAR = []
def yaz(yol, icerik):
    p = os.path.join(OUT, yol.strip("/"), "index.html") if yol.endswith("/") else os.path.join(OUT, yol.strip("/"))
    if "yy_ekle" in globals(): icerik = yy_ekle(icerik)  # g154: planlı video saati gelince açılır
    if "fl_ekle" in globals(): icerik = fl_ekle(icerik)  # g192: film saati gelince açılır
    if "sk_ekle" in globals(): icerik = sk_ekle(icerik)  # KARAR #279: Sokak betiği yalnız sokak olan sayfaya
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p,"w",encoding="utf-8").write(icerik)
    if yol.endswith("/"): EK_YOLLAR.append(yol)
def sayfa(baslik, aciklama, yol, govde, sema=None, yolcuk="", og=None, og_baslik=None, og_aciklama=None, alt=None):
    return bas(baslik, aciklama, yol, sema=sema, og=og, og_baslik=og_baslik, og_aciklama=og_aciklama, alt=alt) + ust_koyu() + f'<main id="ana" class="sayfa"><div class="w"><p class="yol"><a class="eve" href="/" title="Ana sayfa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10M10 20v-6h4v6"/></svg>Ana sayfa</a>{yolcuk}</p>{govde}</div></main>{qr_gizli()}{ALT}'
def kart(u):
    durum = "" if u["durum"]=="yayinda" else f'<span class="etk">{tarih_tr(u["lansman"]) if u.get("lansman") else "Yakında"}</span>'
    img = f'<img src="{u["kapak_w"]}" alt="" loading="lazy">' if u.get("kapak_w") else f'<span class="kart-soru">{E(u["kisa"])}</span>'
    return f'<li class="kart" data-sinif="{" ".join(u["siniflar"])}" data-brans="{" ".join(u["branslar"])}"><a href="{u.get("adres") or urun_sayfa(u)}">{img}<b>{E(u["ad"])}</b><span>{E(u["sinif"])}</span>{durum}</a></li>'
def vkart(v):
    return f'<figure>{vid_btn(v)}<figcaption><a href="{video_sayfa(v)}">{E(v.get("kisa_ad"))}</a></figcaption></figure>'
def uv(u): return [v for v in videolar if v.get("urun")==u["id"]]

def son_ad(l):
    y=[u for u in l if u['durum']=='yayinda']
    y=sorted(y,key=lambda u:u.get('lansman') or '')
    return y[-1]['ad'] if y else '-'
# g147 (İdiye 12 Ara 22:19 "öğretmen olabilir"): bağlantısız /ogretmenim/ Araçlar sayfasının altında görünür
_OGR_NOT = '<h2 class="ara-b">Öğretmenler için</h2><p class="ats-trs"><a href="/ogretmenim/">Öğretmene hediye: isimli Öğretmenler Günü kartı, adından şarkı ve video</a></p>'
# g175: Vapur kalkıyor (3B oyun) Araçlar sayfasında Atölyeler ve oyunlar altında tek kart; İngilizcesi /en/tools/ içinde (src/en_ekler.py)
# "Nasıl kullanılır?": yapay zekâ ve sınıf araçlarının adım adım videoları (data/araclar.json), Araçlar sayfasında raf raf
def _nasil():
    o = '<h2 class="ara-b" id="nasil-kullanilir">Nasıl kullanılır?</h2>'
    for A in json.load(open(os.path.join(KOK,'data','araclar.json'),encoding='utf-8'))['araclar']:
        l = [VBY[b["id"]] for b in sorted(A["bolumler"], key=lambda b: b["no"]) + A.get("kisalar", []) if b.get("id") in VBY]
        if l: o += f'<h3 class="ara-k" id="{A["k"]}">{E(A["ad"])}</h3><div class="dizi gen"><div class="raf">{"".join(vkart(v) for v in l)}</div></div>'
    return o
_VP_TR, _VP_EN = resim("vapur/vapur-onizleme-tr.jpg", "vapur-kart-tr", 960), resim("vapur/vapur-onizleme-en.jpg", "vapur-kart-en", 960)
VAPUR_LI = f'<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/oyna/vapur/"><img src="{_VP_TR}" alt="" loading="lazy"><b>Vapur kalkıyor</b><span>{OYUN_AMAC["/oyna/vapur/"]}. Tarayıcıda oynanır, sesli</span><span class="etk">Yeni</span></a></li>'
_TU_K = resim(os.path.join(KOK,"oyna","tuttum","og.png"), "tuttum", 960)
TUTTUM_LI = f'<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/oyna/tuttum/"><img src="{_TU_K}" alt="" loading="lazy" width="960" height="504" style="height:auto"><b>Tuttum!</b><span>{OYUN_AMAC["/oyna/tuttum/"]}. Tek tuşla oynanır, sesli</span><span class="etk">Yeni</span></a></li>'
_CE_K = resim(os.path.join(KOK,"oyna","cekmece","og.png"), "cekmece", 960)
_CE_ALT, _CE_ALT_EN = "Petrol yeşili eski bir dolap. Açık çekmecede bandı kaçmış bir kaset var, bant yukarı uzanıp soru işareti olmuş. Yanındaki çekmecelerde “Yaşını saklayabilir misin” yazıyor", "An old teal chest of drawers. In the open one sits a cassette, its loose tape rises into a question mark. The drawers beside it read “Can you hide your age”"
CEKMECE_LI = f'<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/oyna/cekmece/"><img src="{_CE_K}" alt="{_CE_ALT}" loading="lazy" width="960" height="504" style="height:auto"><b>Çekmece seni tanıyor</b><span>{OYUN_AMAC["/oyna/cekmece/"]}</span><span class="etk">Yeni</span></a></li>'
BUNU_VAR = os.path.exists(os.path.join(KOK,"oyna","bunu-kim-soyledi","index.html"))  # oyun klasörü yoksa kapısı da konmaz
_BK_K = BUNU_VAR and resim(os.path.join(KOK,"oyna","bunu-kim-soyledi","og.png"), "bunu-kim-soyledi", 960)
BUNU_LI = f'<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/oyna/bunu-kim-soyledi/"><img src="{_BK_K}" alt="" loading="lazy" width="960" height="504" style="height:auto"><b>Bunu Kim Söyledi?</b><span>Yapay zekâ oyunu. {OYUN_AMAC["/oyna/bunu-kim-soyledi/"]}</span><span class="etk">Yeni</span></a></li>' if BUNU_VAR else ""
_TI_K = resim(os.path.join(KOK,"oyna","tek-isik","og.png"), "tek-isik", 960)
TEK_ISIK_LI = f'<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/oyna/tek-isik/"><img src="{_TI_K}" alt="" loading="lazy" width="960" height="504" style="height:auto"><b>Kaç fener lazım?</b><span>Matematik oyunu. {OYUN_AMAC["/oyna/tek-isik/"]}</span><span class="etk">Yeni</span></a></li>'  # kuralın kendisi hiçbir yerde yazmaz, oyuncu bulur
_HL_K = resim(os.path.join(KOK,"en","play","how-many-lanterns","og.png"), "how-many-lanterns", 960)
LANTERN_LI = f'<li class="kart"><a href="/en/play/how-many-lanterns/"><img src="{_HL_K}" alt="" loading="lazy" width="960" height="504" style="height:auto"><b>How Many Lanterns?</b><span>A maths game. {OYUN_AMAC["/en/play/how-many-lanterns/"]}</span><span class="etk">New</span></a></li>'
# Çekmece, müzenin çıkışındaki kapı (İdiye 31 Ara "müzeye de koy"): /icinde-ne-var/ ve /en/inside/ odaları; koridordaki eşi data/icinde-ne-var/muze-kapi.html cekmece()
SAYS_VAR = os.path.exists(os.path.join(KOK,"en","play","says-who","index.html"))
_SW_K = SAYS_VAR and resim(os.path.join(KOK,"en","play","says-who","og.png"), "says-who", 960)
SAYS_LI = f'<li class="kart"><a href="/en/play/says-who/"><img src="{_SW_K}" alt="" loading="lazy" width="960" height="504" style="height:auto"><b>Says Who?</b><span>A game about AI. {OYUN_AMAC["/en/play/says-who/"]}</span><span class="etk">New</span></a></li>' if SAYS_VAR else ""
_CE_KP, _CE_KP_EN = resim("cekmece/muze-kapisi-tr.webp", "cekmece-kapi", 640), resim("cekmece/muze-kapisi-en.webp", "the-drawer-kapi", 640)
VAPUR_EN_LI = f'<li class="kart"><a href="/en/play/ferry/"><img src="{_VP_EN}" alt="" loading="lazy"><b>All aboard the Istanbul ferry</b><span>{OYUN_AMAC["/en/play/ferry/"]}. Plays in your browser, with sound</span><span class="etk">New</span></a></li>'
# g175 v3 (İdiye 20 Ara 11:21 "ana sayfaya, müzeye de link"): üç yer daha. 1) ana sayfa sarı yığının en üstü (VAPUR_NOT, telefonda Vitrin gibi tam genişlik);
# 2) ana sayfa müze bandının sonu, örtülü vitrinden sonra İskele kartı (VAPUR_ISKELE, vitrin sayılmaz); 3) müze sayfaları: data/icinde-ne-var/muze-kapi.html koridorun sonuna İskele.
# İngilizce ana sayfada sarı yığın ve müze bandı yok: bilet şeridinin başına bilet (_EB_BILET). Biçim yalnız ana sayfanın başında (ANA_KART_CSS); site.css değişmez.
_VP_YG, _VP_BT = resim("vapur/vapur-yigin.jpg", "vapur-yigin", 640), resim("vapur/vapur-jeton-bant.jpg", "vapur-jeton-bant", 640)
VAPUR_NOT = (f'<a class="cuma-not iy-not vp-not" href="/oyna/vapur/"><img src="{_VP_YG}" alt=""><small>Oyun</small><b>Vapur kalkıyor</b>'
  '<span>Jetonunu at, güverteye çık, martıları doyur.</span><span class="bul">Buldunuz. Jetonunuz hazır.</span></a>')
VAPUR_ISKELE = (f'<li class="mb-vk mb-isk"><a class="mb-v mb-iskele" href="/oyna/vapur/"><span class="mb-cam"><img src="{_VP_BT}" alt="" loading="lazy" width="640" height="460"></span>'
  '<span class="mb-no">İskele</span><b>Vapur jetonu</b><span class="mb-s">Jeton cebinizde. Vapur kalkmadan yetişir misiniz?</span></a>'
  '<a class="mb-vid" href="/oyna/vapur/" aria-label="Vapur kalkıyor oyununu oynayın"><i aria-hidden="true">▶</i> Oyna</a></li>')
ANA_KART_CSS += ("<style>"
  # yığında altı kart (1001 px ve üstü): kartlar biraz incelir, yığın biraz genişler, ekrana sığar
  "@media (min-width:1241px){.cuma-grup:has(>.cuma-not:nth-child(6)){width:460px}}"
  "@media (min-width:1001px){.cuma-grup:has(>.cuma-not:nth-child(6)){gap:9px;top:54%}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not{padding:7px 12px;grid-template-columns:104px 1fr;gap:0 14px}"
  ".cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not small{font-size:13.5px}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not b{font-size:17.5px}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not span{font-size:13.5px;line-height:1.25}"
  ".cuma-grup .cuma-not:nth-child(6){transform:rotate(-1.5deg)}}"
  "@media (min-width:901px) and (max-width:1000px){.cuma-grup:has(>.cuma-not:nth-child(6)){gap:10px;top:55%}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not{padding:8px 12px}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not b{font-size:18px}}"
  "@media (min-width:901px) and (max-height:720px){.cuma-grup:has(>.cuma-not:nth-child(6)){gap:7px;top:56%}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not span:not(.bul){display:none}.cuma-grup:has(>.cuma-not:nth-child(6)) .cuma-not img{width:96px}}"
  # telefonda iki "Yeni" kart (Vapur, Vitrin) tam genişlik, altında ikişerli dört kart
  "@media (max-width:900px){.cuma-grup .vp-not{transform:rotate(-.8deg)}.cuma-grup .vp-not+.iy-not{transform:rotate(.7deg)}}"
  # müze bandı: İskele kartı vitrinlerden ayrışır (deniz mavisi çerçeve), aynı kart yapısı; telefonda tam genişlik
  ".mb-iskele{border-color:rgba(122,184,214,.6);background:linear-gradient(180deg,rgba(150,205,235,.12),rgba(150,205,235,0) 40%),var(--mg2)}"
  ".mb-isk:hover .mb-iskele{border-color:#7AB8D6}.mb-iskele .mb-no{color:#8CC4E0}.mb-isk .mb-vid{background:#8CC4E0}"
  "@media (max-width:520px){.mb-isk{grid-column:1/-1}.mb-isk .mb-iskele{display:grid;grid-template-columns:minmax(0,46%) minmax(0,1fr);grid-template-rows:auto auto 1fr;gap:3px 12px;align-items:start;padding-bottom:12px;min-height:178px}"
  ".mb-isk .mb-iskele .mb-cam{grid-row:1/span 3;margin:0}.mb-isk .mb-iskele .mb-s{padding-bottom:52px}.mb-isk .mb-vid{left:calc(46% + 16px)}}"
  "</style>")
# g181 (İdiye 23 Ara 00:47 "onaylıyorum"): Eşyası gitti, sözü kaldı (ses oyuncağı, Duet). Müze bandında İskele'nin önünde kapı; vitrin sayılmaz (numarası yok).
# Koridordaki eşi data/icinde-ne-var/muze-kapi.html esya(). Sayfalar kökte: oyna/esyasi-gitti, en/play/the-word-stayed (build.py KARTLAR).
_ES_BE = resim("esya/the-word-stayed-bant.jpg", "the-word-stayed-bant", 640)  # Müze sayfasının İngilizcesi için, oyunun İngilizce önizlemesinden
_ES_BT = resim("esya/esyasi-gitti-bant-v2.jpg", "esyasi-gitti-bant-v2", 640)  # v2: yalnız ilk söz açık (23 Ara, k24)
ESYA_KAPI = (f'<li class="mb-vk mb-esk"><a class="mb-v mb-esya" href="/oyna/esyasi-gitti/"><span class="mb-cam"><img src="{_ES_BT}" alt="" loading="lazy" width="640" height="460"></span>'
  '<span class="mb-no">Sözler</span><b>Eşyası gitti, sözü kaldı</b><span class="mb-s">Sıradan bir mesajda yedi müze eşyası saklı. Hangisini bulursunuz?</span></a>'
  '<a class="mb-vid" href="/oyna/esyasi-gitti/" aria-label="Eşyası gitti, sözü kaldı oyununu oynayın"><i aria-hidden="true">▶</i> Oyna</a></li>')
# 2050 Vitrini (k25, 23 Ara): müze bandında TEK kart, giriş sayfasına gider; vitrin sayılmaz. Koridordaki eşi muze-kapi.html v2050().
_V50 = resim("2050/kapi-2050.jpg", "kapi-2050", 1000)
_V50K = resim("2050/kapi-2050-kare.jpg", "kapi-2050-kare", 1000)
VITRIN_2050 = (f'<li class="mb-k50"><a href="/2050/"><img src="{_V50K}" alt="" loading="lazy" width="1000" height="964">'
  '<b>2050 Vitrini</b><span>Bugünün eşyaları 2050’de kehribar içinde bulunmuş. Rehber ne işe yaradıklarını tahmin ediyor.</span><i>2050’ye girin</i></a></li>')
MUZE_TABELA = resim("icinde-ne-var/muze-koridor.png", "muze-tabela", 1200)  # İdiye 26 Ara 20:58 "tarzı da": müzenin yüzü yeni 2050 ile aynı dilde
ANA_KART_CSS += ("<style>.mb-tb{display:block}.mb-tb img{width:100%;height:auto;display:block;border-radius:14px}.mb-bas:has(.mb-tb){max-width:none}"
  ".mb-k50{grid-column:span 2;grid-row:span 2}.mb-k50 a{display:grid;grid-template-columns:1fr auto;grid-template-rows:1fr auto auto;gap:2px 20px;height:100%;border-radius:12px;overflow:hidden;background:#FFA41C;color:#3D1101;text-decoration:none;padding-bottom:20px}"
  ".mb-k50 img{grid-column:1/-1;width:100%;height:100%;min-height:0;object-fit:cover;display:block;transition:transform .5s}.mb-k50 a:hover img{transform:scale(1.04)}"
  ".mb-k50 b{grid-column:1;padding-left:22px;font-size:32px;line-height:1.1;font-weight:800;margin-top:14px}.mb-k50 span{grid-column:1;padding-left:22px;font-size:17px;line-height:1.35}"
  ".mb-k50 i{grid-column:2;grid-row:2/4;align-self:center;margin-right:22px;font-style:normal;font-weight:700;font-size:17px;padding:13px 20px;border-radius:999px;background:#3D1101;color:#FFE3A0;white-space:nowrap}.mb-k50 a:hover i{background:#5C1A02}"
  "@media (max-width:760px){.mb-k50{grid-column:1/-1;grid-row:auto}.mb-k50 a{grid-template-columns:1fr;grid-template-rows:auto}.mb-k50 img{height:auto}.mb-k50 span{padding-right:22px}.mb-k50 i{grid-column:1;grid-row:auto;justify-self:start;margin:12px 22px 0}}"
  "</style>")
# Kara Kutu (İdiye 1 Oca "Kara Kutu'yu siteye koy"): tek dosyalık oyun (build.py KARTLAR), ürün sayfası yok; kartı Dersler'de 4. sınıf ve bilişimin altında çıkar, doğrudan oyunu açar
KARA_KUTU = dict(id="kara-kutu", ad="Kara Kutu", tur="oyun", durum="yayinda", lansman="2027-01-01", siniflar=["4"], branslar=["bilisim"], sinif="4. sınıf bilişim. Öğrenci önce tahmin eder, sonra makineyi deneyip içindekini bulur",
  kisa="Öğrenci önce tahmin eder, sonra makineyi deneyip içindekini bulur", kapak_w=resim(os.path.join(KOK,"oyna","kara-kutu","og.png"), "kara-kutu", 960), adres="/oyna/kara-kutu/")
dersler_ = urunler + [KARA_KUTU]
# g158: menüde Atölyeler ayrı durmaz, Araçlar sayfasının içinde
_ARAC_ATL = '<h2 class="ara-b">Atölyeler ve oyunlar</h2><ul class="kartlar">' + "".join(kart(u) for u in urunler if u["tur"] in ("atolye","oyun")) + TEK_ISIK_LI + BUNU_LI + VAPUR_LI + TUTTUM_LI + CEKMECE_LI + '</ul><p class="ats-trs"><a href="/atolyeler/">Sınıfa ya da branşa göre süzün</a></p>'
# seçilenin içeriği TEK yerden gelir: Dersler sayfasındaki düğmeler de, /sinif/x/ ve /brans/b/ sayfaları da aynı listeyi yazar (İdiye 30 Ara: "derslerde kategori değişince içerik güncel değil")
def secim(alan, x):
    l = [u for u in dersler_ if x in u[alan]]
    return l, [v for u in l for v in uv(u)]
def secim_say(l, vl): return f"{len(l)} atölye ve araç" + (f", {len(vl)} video" if vl else "")
def secim_govde(l, vl, ortak):
    g = f'<ul class="kartlar">{"".join(kart(u) for u in l)}</ul>'
    if vl: g += f'<h2 class="ara-b">Kısa videolar</h2><div class="raf">{"".join(vkart(v) for v in vl[:16])}</div>'
    if ortak: g += f'<h2 class="ara-b">Her sınıfta kullanılanlar</h2><ul class="kartlar">{"".join(kart(u) for u in ortak)}</ul>'
    return g
_ORTAK = [u for u in urunler if "hepsi" in u["siniflar"]]
_ders = [u for u in dersler_ if u["tur"] in ("atolye","oyun")]
def _dersler():
    dg = [("", "Hepsi", "Bütün dersler", None)]
    dg += [("sinif-" + x, f"{x}. sınıf", f"{x}. sınıf", ("siniflar", x, f"/sinif/{x}/")) for x in sorted({x for u in urunler for x in u["siniflar"] if x!="hepsi"}, key=int)]
    dg += [("brans-" + x, BRANS_AD.get(x,x), BRANS_AD.get(x,x), ("branslar", x, f"/brans/{x}/")) for x in sorted({x for u in urunler for x in u["branslar"] if x!="hepsi"})]
    dugme = '<div class="suzgec dr-s" role="group" aria-label="Sınıf ya da branş seçin">' + "".join(f'<button type="button" data-p="{k}" aria-pressed="{"false" if k else "true"}" aria-controls="dr-{k or "hepsi"}">{E(a)}</button>' for k, a, _, _2 in dg) + '</div>'
    pan = ""
    for k, a, h, q in dg:
        if q:
            l, vl = secim(q[0], q[1]); say = secim_say(l, vl)
            ic = secim_govde(l, vl, _ORTAK if q[0] == "siniflar" else []) + f'<p class="ats-trs"><a href="{q[2]}">{E(h)}: kendi sayfası</a></p>'
        else: say = f"{len(_ders)} atölye ve oyun"; ic = f'<ul class="kartlar">{"".join(kart(u) for u in _ders)}</ul>'
        pan += f'<section class="dr-p" id="dr-{k or "hepsi"}" data-say="{E(say)}"{" hidden" if k else ""}><h2 class="dr-b" tabindex="-1">{E(h)}</h2><p class="dr-n">{E(say)}</p>{ic}</section>'
    return dugme + '<p class="gizli" role="status" aria-live="polite" id="dr-durum"></p>' + pan
_sema = lambda baslik, yol, l: [{"@context":"https://schema.org","@type":"CollectionPage","name":baslik,"url":SITE+yol,"hasPart":[{"@type":"CreativeWork","name":u["ad"],"url":SITE+(u.get("adres") or urun_sayfa(u))} for u in l]}]
_DR_AC = "Öğrenme çıktılarına bağlı atölyeler ve oyunlar. Sınıfa ya da branşa göre süzün."
yaz("/atolyeler/", sayfa("Dersler: atölyeler ve oyunlar | Herkese Eğitim", _DR_AC, "/atolyeler/", lbas("Dersler", _DR_AC, [("Defter", "Dersler"), ("İçinde", f"{len(_ders)} atölye ve oyun"), ("Son eklenen", E(son_ad(_ders)))]) + _dersler(), _sema("Dersler", "/atolyeler/", _ders), " / Dersler"))
# Araçlar: tahta araçları, sonra üç Chrome eklentisi tek rafta (İdiye 30 Ara: "araçlardaki eklenti sadece çiztahta eklentisine gidiyor")
_arac = [u for u in urunler if u["tur"] == "arac"]; _AR_AC = "Tahtada ve tarayıcıda açılan araçlar."
_EKL_KART = kart(UR["eklenti"]).replace(f'<span>{E(UR["eklenti"]["sinif"])}</span>', f'<span>{E(UR["eklenti"]["kisa"])}</span><span>{E(UR["eklenti"]["sinif"])}, bilgisayarda</span><span class="etk">Ücretsiz</span>', 1)
_EKL_P = "Bilgisayardaki Chrome’a eklenir, telefona kurulmaz. Üçü de ücretsiz; nasıl kurulduğu kendi sayfasında adım adım yazar."
yaz("/araclar/", sayfa("Araçlar | Herkese Eğitim", _AR_AC, "/araclar/", lbas("Araçlar", _AR_AC, [("Defter", "Araçlar"), ("İçinde", f"{len(_arac) + 2} araç"), ("Son eklenen", "Sıcak Sandalye")])
  + f'<h2 class="ara-b" id="tahta-araclari">Tahta araçları</h2><ul class="kartlar">{"".join(kart(u) for u in _arac if u["id"] != "eklenti")}</ul>'
  + f'<h2 class="ara-b" id="eklentiler">Chrome eklentileri</h2><p class="ek-p">{_EKL_P}</p><ul class="kartlar">{SANDALYE_LI}{VITRIN_LI}{_EKL_KART}</ul>'
  + _ARAC_ATL + _nasil() + _OGR_NOT, _sema("Araçlar", "/araclar/", _arac), " / Araçlar"))

# sınıf ve branş sayfaları
sinif_hepsi = sorted({x for u in urunler for x in u["siniflar"] if x!="hepsi"}, key=int)
for x in sinif_hepsi:
    l, vl = secim("siniflar", x)
    g = lbas(f"{x}. sınıf", f"{x}. sınıf için atölyeler, araçlar ve kısa videolar.", [("Defter", f"{x}. sınıf"), ("İçinde", secim_say(l, vl))]) + secim_govde(l, vl, _ORTAK)
    yaz(f"/sinif/{x}/", sayfa(f"{x}. sınıf etkinlik, atölye ve araçları | Herkese Eğitim", f"{x}. sınıf için ücretsiz atölyeler, tahta araçları ve kısa videolar.", f"/sinif/{x}/", g, None, f" / {x}. sınıf"))
for b in sorted({x for u in urunler for x in u["branslar"] if x!="hepsi"}):
    l, vl = secim("branslar", b)
    ad = BRANS_AD.get(b,b)
    g = lbas(E(ad), f"{E(ad)} için atölyeler, araçlar ve kısa videolar.", [("Defter", ad), ("İçinde", secim_say(l, vl))]) + secim_govde(l, vl, [])
    yaz(f"/brans/{b}/", sayfa(f"{ad} | Herkese Eğitim", f"{ad} için ücretsiz atölyeler, tahta araçları ve kısa videolar.", f"/brans/{b}/", g, None, f" / {E(ad)}"))

# videolar
VRENK = {"tahmin":"tur","atasozu":"kir","ozel-gun":"cet","bilgisayarin-icinde":"mur","tanitim":"sol","didi":"mor","bekleyis":"pet","unutulmaya":"hrd","nesnelerin-masallari":"gul","hikaye":"hrd","dogru-bilinen-yanlislar":"mor","iki-yol":"gul","muze":"cet","emin-misin":"mor"}
VSIRA = ["tahmin","atasozu","didi","bekleyis","unutulmaya","hikaye","iki-yol","dogru-bilinen-yanlislar","nesnelerin-masallari","ozel-gun","bilgisayarin-icinde","tanitim","muze","emin-misin"]
assert set(VRENK) == set(VSIRA) == set(DIZI), "yeni dizi anahtarı DIZI, VRENK ve VSIRA'ya birlikte girmeli"
def _vbrans(v):
    u = UR.get(v.get("urun") or "")
    return " ".join(x for x in (u["branslar"] if u else []) if x!="hepsi")
def _vt(v): return v.get("tarih") or ""
vs = sorted(videolar, key=lambda v: _vt(v), reverse=True)
def vgkart(v):
    dz = v.get("dizi") or "tanitim"; u = UR.get(v.get("urun") or "")
    ust = f'<span class="vg-dz">{E(DIZI.get(dz,("Video",))[0])}</span>'
    alt = " · ".join(x for x in [tarih_tr(v["tarih"]) if v.get("tarih") else "", E(u["ad"]) if u else ""] if x)
    img = f'<img src="{v["kapak_w"]}" alt="" loading="lazy" width="{420 if v.get("dik") else 960}" height="{746 if v.get("dik") else 540}">' if v.get("kapak_w") else f'<span class="vg-bos" aria-hidden="true"><em>{E(v.get("kisa_ad") or "")}</em></span>'
    ara_m = " ".join([v.get("kisa_ad") or "", DIZI.get(dz,("",))[0], u["ad"] if u else ""])
    return (f'<li class="vg-k{" yat" if not v.get("dik") else ""}" data-dizi="{dz}" data-brans="{_vbrans(v)}" data-tarih="{E(_vt(v))}" data-ara="{E(ara_m)}" style="--r:var(--{VRENK.get(dz,"sol")})">'
            f'<a href="{video_sayfa(v)}"><span class="vg-g">{img}</span>{ust}<b>{E(v.get("kisa_ad"))}</b><span class="vg-a">{alt}</span></a></li>')
AY_ = {}
for v in vs:
    k = v["tarih"][:7] if v.get("tarih") else "eski"
    AY_.setdefault(k, []).append(v)
def ay_ad(k):
    if k=="eski": return "Daha önce"
    y,m = k.split("-"); return f"{AYLAR[int(m)-1].capitalize()} {y}"
izgara = "".join(f'<li class="vg-ay" data-ay="{k}"><h2>{ay_ad(k)}</h2></li>' + "".join(vgkart(v) for v in l) for k,l in AY_.items())
dsay = {d: sum(1 for v in videolar if v.get("dizi")==d) for d in VSIRA}
bsay = {}
for v in videolar:
    for b in _vbrans(v).split():
        bsay[b] = bsay.get(b,0)+1
SIK = "abcçdefgğhıijklmnoöprsştuüvyz"  # 12 dizi + Hepsi sığsın (g121)
def _sik(k, ops, sec_l):
    li = ""
    for i,(d,ad,l,n,r) in enumerate(ops):
        st = ' style="--r:var(--%s)"' % r if r else ""
        nk = '<s aria-hidden="true"></s>' if r else ""
        bas_ = "true" if not d else "false"
        li += f'<li><button type="button" data-k="{k}" data-d="{d}" data-l="{E(l)}" aria-pressed="{bas_}"{st}><u>{SIK[i]})</u>{nk}<span>{E(ad)}</span><i>{n}</i></button></li>'
    et = "Dizi seçin" if k=="dizi" else "Branş seçin"
    return (f'<span class="vg-bl" data-k="{k}"><button type="button" class="vg-sl" aria-expanded="false" aria-controls="vg-s-{k}"><span>{E(sec_l)}</span></button>'
            f'<span class="vg-sk" id="vg-s-{k}" hidden><ul class="vg-cip" aria-label="{et}">{li}</ul></span></span>')
d_ops = [("","Hepsi","her diziden",len(videolar),"")] + [(d,DIZI[d][0],f"«{DIZI[d][0]}» dizisinden",n,VRENK[d]) for d,n in dsay.items() if n]
b_ops = [("","Hepsi","her branş",len(videolar),"")] + [(b,BRANS_AD.get(b,b),BRANS_AD.get(b,b).lower(),n,"") for b,n in sorted(bsay.items(), key=lambda x:-x[1])]
_bsl = _sik("brans", b_ops, "her branş") if len(bsay)>1 else "her branş"
cumle = (f'<div class="vg-cumle"><p class="vg-yon"><b>Boşluğu doldurun.</b> Şıkkı seçin, liste değişsin.</p>'
         f'<div class="vg-c">{_sik("dizi", d_ops, "her diziden")}, {_bsl} için '
         f'<b class="vg-say" role="status" aria-live="polite">{len(videolar)} video</b>.'
         f'<button type="button" class="vg-sil" hidden>Baştan</button></div></div>')
oyun = [dict(id=v["id"], s=v.get("kisa_ad"), d=DIZI.get(v.get("dizi"),("",))[0], k=v.get("kapak_w") or "", u=video_sayfa(v), dik=bool(v.get("dik"))) for v in videolar if v.get("dizi")!="tanitim" and (v.get("kisa_ad") or "").strip().endswith("?")]
oyun_json = json.dumps(oyun, ensure_ascii=False).replace("</","<\\/")
_sk_film = (FL_ANA_CSS + fl_ana_kart(FILMLER)) if globals().get("FILMLER") else ""  # KARAR #279: film kartı sokağın sinemasında (saat betiği aynen)
gv = SK_CSS + f'''<section class="vg-bas"><div><h1>Videolar</h1><p>Kısa sorular, atasözleri, özel günler ve tanıtımlar. {len(videolar)} video, hepsi <a href="https://www.youtube.com/@egitimtek">YouTube kanalında</a> da var. Ödevde yapay zekâ cevabını kontrol etmek için: <a href="/emin-misin/">Emin misin?</a></p></div>
<div class="vg-oyna"><svg class="vg-torba" viewBox="0 0 170 180" aria-hidden="true"><g class="tk tk2"><rect x="88" y="16" width="42" height="54" rx="6"/><text x="109" y="52">?</text></g><g class="tk tk1"><rect x="52" y="8" width="46" height="60" rx="6"/><text x="75" y="48">?</text></g><path class="tb" d="M52 70C28 92 18 124 26 150C34 174 136 174 144 150C152 124 142 92 118 70Z"/><path class="tb-k" d="M40 120c18 6 32 8 45 8s28-2 45-8"/><rect class="tb-a" x="46" y="62" width="78" height="14" rx="7"/><path class="tb-i" d="M86 76c-6 10-14 14-22 12M86 76c6 10 14 14 22 12"/><circle class="tb-e" cx="85" cy="139" r="21"/><text class="tb-y" x="85" y="139">3</text><text class="tb-s" x="85" y="152">sn</text></svg>
<div class="vg-oy-m"><p class="vg-oy-b">Torbada <b>{len(oyun)}</b> soru var.</p><p>{len(videolar)} videonun soruyla başlayanları. Birini çekin, üç saniye düşünün, sonra cevabı izleyin.</p><p class="vg-oy-a"><button type="button" class="dugme kir vg-ac" hidden>Torbadan çek</button></p></div></div></section>
<div class="sk"><div class="sk-bar"><div class="sk-gor" role="group" aria-label="Görünüm"><button type="button" data-gor="sokak" aria-pressed="true" hidden>Sokak</button><button type="button" data-gor="hepsi" aria-pressed="false" hidden>Hepsi<i>{len(videolar)}</i></button></div><div class="vg-ara"><label for="vg-q" class="gizli">Videolarda ara</label><input id="vg-q" type="search" placeholder="Ara: makara, harman…" autocomplete="off"></div></div>
<div class="sk-sokak">{sokak_html(sk_tr_diziler(), _sk_film)}</div>
<section class="sk-hepsi" id="hepsi" aria-label="Bütün videolar, tarih sırasıyla"><div class="vg-ust">{cumle}</div>
<ul class="vg">{izgara}</ul>
<p class="vg-yok" hidden>Bu aramayla video çıkmadı. Başka bir sözcük deneyin ya da <button type="button" class="vg-sifir">süzgeci temizleyin</button>.</p>
<p class="vg-daha-k"><button type="button" class="dugme acik vg-daha" hidden>Daha fazla göster</button></p></section></div>
<dialog class="vg-sah" aria-label="Üç saniye"><div class="vg-sah-i"><p class="vg-sah-d"></p><p class="vg-sah-s"></p><p class="vg-sah-n" aria-live="polite"></p>
<div class="vg-saat" aria-hidden="true"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52"/><circle class="vg-kalan" cx="60" cy="60" r="52"/></svg><span>3</span></div>
<div class="vg-cev" hidden></div>
<p class="vg-sah-b"><button type="button" class="dugme kir vg-izle" hidden>Cevabı izle</button> <button type="button" class="dugme acik vg-baska">Başka soru</button> <a class="vg-git" href="#">Sayfasına git</a></p><p class="vg-seri" aria-live="polite"></p>
<button type="button" class="vg-kapat" aria-label="Kapat">×</button></div></dialog>
<script type="application/json" id="vg-veri">{oyun_json}</script>'''
yaz("/videolar/", sayfa("Videolar | Herkese Eğitim", "3 saniyede tahmin et, Atasözlerimizi Yaşatalım, Özel Günler ve tanıtım videoları. Sınıfta derse giriş için kısa sorular.", "/videolar/", gv, None, " / Videolar", alt=[("tr", "/videolar/"), ("en", "/en/videos/")]))  # KARAR #300
for v in videolar + video_gizli:
    if any(a.get("video")==v["id"] for a in atasozleri): continue
    u = UR.get(v.get("urun") or "")
    ayni = [] if v.get("gizli") else [x for x in videolar if x.get("dizi")==v.get("dizi") and x["id"]!=v["id"]][:8]
    dz = DIZI.get(v.get("dizi"),("Video",""))
    g = f'''<div class="soz-sayfa"><article class="makale"><p style="font-weight:700;color:#9A1B15">{E(dz[0])}</p><h1>{E(v.get("kisa_ad"))}</h1>
{f'<p>{E(v["metin"])}</p>' if v.get("metin") else ("" if v.get("gizli") else f'<p>{E(dz[1])}</p>')}
{f'<div class="kutu"><h2>İlgili {"atölye" if u["tur"]=="atolye" else "araç"}</h2><p><a href="{urun_sayfa(u)}">{E(u["ad"])}</a>: {E(u["kisa"])}</p></div>' if u else ""}
{f'<div class="kutu"><h2>İlgili sayfa</h2><p><a href="{E(v["sayfa"]["u"])}">{E(v["sayfa"]["ad"])}</a>{": " + E(v["sayfa"]["kisa"]) if v["sayfa"].get("kisa") else ""}</p></div>' if v.get("sayfa") else ""}
<p class="vd-platform"><a href="https://www.youtube.com/watch?v={E(v["id"])}">YouTube'da aç</a>{"".join(f'<a href="{E(u_)}">{ad_}</a>' for k_,ad_ in (("ig","Instagram'da aç"),("tt","TikTok'ta aç"),("x","X'te aç")) for u_ in [(v.get("platformlar") or {}).get(k_)] if u_)}</p>{f'<p style="margin-top:14px;font-size:16px"><a href="{en_bolum(EN_ESI[v["id"]])}" hreflang="en" lang="en">In English: {E(EN_ESI[v["id"]]["kisa_ad"])}</a></p>' if v["id"] in EN_ESI else ""}</article><aside>{vid_btn(v)}</aside></div>
{f'<h2 class="ara-b">Aynı diziden</h2><div class="raf">{"".join(vkart(x) for x in ayni)}</div>' if ayni else ""}'''
    yaz(video_sayfa(v), sayfa(f"{v.get('kisa_ad')} | Herkese Eğitim", (v.get("metin") or v.get("kisa_ad") or "")[:150], video_sayfa(v), g, [sema_video(v, video_sayfa(v))], " / <a href=\"/videolar/\">Videolar</a>", og=v.get("kapak_w"),
      alt=[("tr", video_sayfa(v)), ("en", en_bolum(EN_ESI[v["id"]]))] if v["id"] in EN_ESI else None))  # g128: Türkçe bölüm <-> İngilizce bölüm
    if v.get("gizli"):  # g206: sayfa açık kalır, aramaya girmez
        _gf = os.path.join(OUT, video_sayfa(v).strip("/"), "index.html"); _gs = open(_gf, encoding="utf-8").read()
        open(_gf, "w", encoding="utf-8").write(_gs.replace("</head>", '<meta name="robots" content="noindex"></head>', 1))

# indirme: ürün başına tek dosya, kademe çantaları
os.makedirs(os.path.join(OUT,"indir"), exist_ok=True)
for u in urunler:
    if u.get("canta") and u["durum"]=="yayinda":
        shutil.copy(u["canta"], os.path.join(OUT,"indir",u["id"]+".html")); u["indir"] = "/indir/"+u["id"]+".html"
        if u.get("oyna"):  # g113: sitede doğrudan oynama adresi (build.py OYNA), dosya değişmeden
            os.makedirs(os.path.join(OUT,"oyna",u["id"]), exist_ok=True)
            shutil.copyfile(u["canta"], os.path.join(OUT,"oyna",u["id"],"index.html"))
cantalar = []
indirilen = [u for u in urunler if u.get("indir")]
cv = [{"id":u["id"],"ad":u["ad"],"sinif":u["sinif"],"s":u["siniflar"],"b":u["branslar"],"tur":u["tur"],"dosya":u["dosya_ad"],"mb":round(os.path.getsize(u["canta"])/1048576,1),"ogr":u["tur"]=="atolye" or u["id"]=="yaztahta"} for u in indirilen]
shutil.copy(os.path.join(KOK,"src","fflate.min.js"), os.path.join(OUT,"fflate.min.js"))
def _cboy(u):
    p_ = u["canta"] if os.path.isabs(u["canta"]) else os.path.join(KOK,"data",u["canta"]); return os.path.getsize(p_)
_ctop = sum(_cboy(u) for u in indirilen)/1048576
_ctop_s = f"{_ctop:.1f}".replace(".",",")
_cad = "".join(f"<li>{E(u['ad'])}</li>" for u in indirilen)
cg = '''<div class="canta-duzen"><div><div class="makale" style="margin-bottom:24px"><h1>Çanta</h1><p>Seçtikleriniz tek bir zip dosyasında iner. Her dosya çift tıklayınca tarayıcıda açılır, internet istemez. Tahtaya USB bellekle de taşınır.</p></div>
<div id="canta-kur" class="canta-kur">
<fieldset class="soru"><legend>Kim için?</legend><div class="sec">
<label><input type="radio" name="ck" value="ogretmen"><span>Öğretmen</span></label>
<label><input type="radio" name="ck" value="ogrenci"><span>Öğrenci</span></label>
<label><input type="radio" name="ck" value="herkes" checked><span>Herkes</span></label></div></fieldset>
<p class="ck-not" id="ck-not" hidden>Öğrenci çantasını veli ya da öğretmen indirir ve öğrencinin bilgisayarına koyar.</p>
<fieldset class="soru" id="ck-kademe" hidden><legend>Kademe</legend><div class="sec">
<label><input type="radio" name="kd" value=""><span>Hepsi</span></label><label><input type="radio" name="kd" value="ilkokul"><span>İlkokul</span></label><label><input type="radio" name="kd" value="ortaokul"><span>Ortaokul</span></label><label><input type="radio" name="kd" value="lise"><span>Lise</span></label></div></fieldset>
<fieldset class="soru" id="ck-brans" hidden><legend>Branş</legend><div class="sec"><label><input type="radio" name="br" value="" checked><span>Hepsi</span></label>''' + "".join(f'<label><input type="radio" name="br" value="{b}"><span>{E(BRANS_AD.get(b,b))}</span></label>' for b in sorted({x for u in indirilen for x in u["branslar"] if x!="hepsi"})) + '''</div></fieldset>
<ul class="ck-liste" id="ck-liste"></ul>
<p><button class="dugme kir" type="button" id="ck-indir">Seçilenleri indir</button> <span id="ck-durum" role="status"></span></p>
</div>
</div>
<aside class="cnt-hepsi" aria-labelledby="cnt-h"><div class="cnt-kulp" aria-hidden="true"></div><div class="cnt-govde"><div class="cnt-toka" aria-hidden="true"></div>
<h2 id="cnt-h">Hepsi tek seferde</h2><p>Seçmekle uğraşmayın: bütün atölye ve araçlar tek zip dosyasında.</p>
<ul class="cnt-icinde">''' + _cad + f'''</ul>
<a class="dugme cnt-dugme" href="/canta/Herkese%20Egitim%20cantasi.zip" download>Çantayı indir</a><p class="cnt-boy">{len(indirilen)} dosya, yaklaşık {_ctop_s} MB. İnternetsiz açılır.</p></div></aside></div>
<script type="application/json" id="canta-veri">''' + json.dumps(cv, ensure_ascii=False).replace("</","<\\/") + '''</script><script src="/fflate.min.js"></script>'''
yaz("/canta/", sayfa("Çanta | Herkese Eğitim","Atölye ve araçları öğretmen, öğrenci ya da herkes için tek zip dosyasında indirin.","/canta/",cg,None," / Çanta"))

# RSS
def rfc(t):
    d = datetime.datetime.fromisoformat(t+"T09:00:00+03:00"); return d.strftime("%a, %d %b %Y %H:%M:%S +0300")
og = [(u["lansman"], u["ad"], SITE+urun_sayfa(u), u["kisa"]) for u in urunler if u["durum"]=="yayinda" and u.get("lansman")]
og += [(v["tarih"], v.get("kisa_ad"), SITE+video_sayfa(v), DIZI.get(v.get("dizi"),("Video",))[0]) for v in videolar if v.get("tarih")]
og = sorted(og, reverse=True)[:40]
rss = '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Herkese Eğitim: yenilikler</title><link>'+SITE+'/</link><atom:link href="'+SITE+'/yenilikler.xml" rel="self" type="application/rss+xml"/><description>Yeni atölyeler, araçlar ve videolar.</description><language>tr</language>' + "".join(f"<item><title>{E(b)}</title><link>{E(l)}</link><guid>{E(l)}</guid><pubDate>{rfc(t)}</pubDate><description>{E(a)}</description></item>" for t,b,l,a in og) + "</channel></rss>\n"
open(os.path.join(OUT,"yenilikler.xml"),"w",encoding="utf-8").write(rss)

# gizlilik
yaz("/gizlilik/", sayfa("Gizlilik | Herkese Eğitim","Çerez yok, sizi tanımayız. Hangi sayfanın kaç kez açıldığını sayarız.","/gizlilik/",'''<div class="yan-yana"><article class="makale"><h1>Gizlilik</h1>
<p>Sitede hesap açılmaz, bize form gönderilmez.</p>
<p>Sayfaların kaç kez açıldığını GoatCounter ile sayarız. Sayaç bir de toplamları tutar: hangi ülkeden, hangi tarayıcıyla, hangi ekran genişliğiyle ve hangi bağlantıdan gelindiği. Bu toplamlar kişiye bağlanmaz, sizi tanıyan bir kimlik tutulmaz. Araçlar, atölyeler ve indirilen dosyalarda sayaç yoktur.</p>
<p>Tarayıcınızda üç küçük not kalır: "Üç soru" seçimleriniz, son ziyaret tarihiniz ("Yeni" etiketleri için) ve vapurunuz (verdiğiniz ad ile bulduğunuz çalgılar). Üçü de bize gelmez. Bu sayfadaki düğmeyle hemen silebilirsiniz. Müze, oyunlar ve atölyeler kendi kayıtlarını (en iyi puan, yazdığınız etiket gibi) yine bu tarayıcıda, ayrıca tutar; onları tarayıcınızın geçmiş ayarlarından silebilirsiniz.</p>
<p>Videolar YouTube'dan gelir ve siz oynat düğmesine dokunana kadar yüklenmez. Dokununca YouTube'un çerezsiz oynatıcısı (youtube-nocookie.com) açılır; o andan sonra YouTube'un kendi kuralları geçerlidir.</p>
<p>Site GitHub Pages'ta durur, alan adı Cloudflare'dedir. Bu hizmetler, her web sitesinde olduğu gibi, sayfanın size ulaşması için teknik kayıt tutar. Biz kimin baktığını görmeyiz.</p>
<p>Araçlar ve atölyeler tarayıcınızda çalışır; içlerine yazdığınız bir şey bize gönderilmez.</p>
<p>Soru ve öneri: <a href="mailto:herkeseegitimtek@gmail.com">herkeseegitimtek@gmail.com</a></p></article>
<aside class="yan-pano"><div class="tahta-liste"><p class="tl-b">Bu sitede yok</p><ul class="cizik"><li>Çerez</li><li>Sizi tanıyan takip</li><li>Reklam</li><li>Hesap açma</li><li>Bize giden form</li></ul></div>
<div class="not-kagit"><p class="tl-b">Bu tarayıcıda kalan</p><ul class="kalan"><li data-k="he-kapi"><b>Üç soru seçimi</b><span></span></li><li data-k="he-son"><b>Son ziyaret tarihi</b><span></span></li><li data-k="he-vapur"><b>Vapurunuz ve çalgılarınız</b><span></span></li></ul><button type="button" class="dugme kir sil-not">Bu tarayıcıdan sil</button><p class="sil-durum" role="status"></p></div></aside></div>''', None, " / Gizlilik"))

konu_konu = urllib.parse.quote("Atölye önerisi")
konu_govde = urllib.parse.quote("Sınıf:\nBranş:\nKonu ya da öğrenme çıktısı:\nÖğrencilerin en çok takıldığı yer:\n")
yaz("/konu/", sayfa("Konu önerin | Herkese Eğitim","Sınıfınızın konusunu yazın, atölyesini birlikte düşünelim.","/konu/",f'''<div class="yan-yana"><article class="makale"><h1>Konu önerin</h1>
<p>Sınıfınızın konusunu yazın, atölyesini birlikte düşünelim. Öğrencilerin en çok nerede takıldığını yazarsanız atölye oradan başlar.</p>
<p>Öğrenci adı yazmayın.</p>
<div class="paylas" style="margin-top:22px"><a class="dugme kir" href="https://mail.google.com/mail/?view=cm&amp;to=herkeseegitimtek@gmail.com&amp;su={konu_konu}&amp;body={konu_govde}" rel="noopener">Gmail ile yaz</a><a class="dugme acik" href="https://outlook.live.com/mail/0/deeplink/compose?to=herkeseegitimtek@gmail.com&amp;subject={konu_konu}&amp;body={konu_govde}" rel="noopener">Outlook ile yaz</a><a class="dugme acik" href="mailto:herkeseegitimtek@gmail.com?subject={konu_konu}&amp;body={konu_govde}">E-posta programı</a></div>
<p style="margin-top:18px;font-size:16px">Adres: herkeseegitimtek@gmail.com</p></article>
<aside class="yan-pano"><div class="not-kagit ornek"><p class="tl-b">Örnek bir öneri</p><dl><dt>Sınıf</dt><dd>7</dd><dt>Branş</dt><dd>Matematik</dd><dt>Konu</dt><dd>Yüzdeler</dd><dt>En çok takıldıkları yer</dt><dd>İndirimden sonra yeniden zam yapınca fiyatın eskisine döneceğini sanıyorlar.</dd></dl></div></aside></div>''', None, " / Konu önerin"))

# ---- İngilizce giriş sayfası (/en/): yalnız bu sayfa İngilizce; araç ve atölye adresleri veriden
EN_ARAC = {
 "ciztahta": dict(ne="A whiteboard that opens in your browser. Open a PDF and write on every page.",
   ozellik=["Pen, curtain, spotlight and laser", "Timer, random name picker and groups", "Save the lesson and your notes as a PDF"],
   dil="The link below opens it in English.", video="ydp5nstgcnI", ek="#en"),
 "yaztahta": dict(ne="Keyboard skills for grades 1 to 4. Where each key is and what it does.",
   ozellik=["At the computer, or the whole class at the board", "Letters are introduced in Jolly Phonics order", "English interface and US keyboard layout"],
   dil="The link below opens it in English.", video="BfgQQ4M0OvQ", ek="#en-us"),
}
EN_ATOLYE = {
 "basit-makineler": ("Simple machines", "Grade 8 science. Build pulleys, levers and winches on the board and try them out."),
 "bilgisayarin-ici": ("Inside the computer", "Grade 5 IT. A 3D model shows where your typing goes, and why saving matters."),
 "yuzdeler": ("Percentages", "Grade 7 math. Drag a bar to find a part, the whole, or a percentage change."),
}
_ue = {u["id"]: u for u in urunler}
def _en_arac(k, i):
    u = _ue.get(k); d = EN_ARAC[k]
    if not u or u["durum"] != "yayinda": return ""
    li = "".join(f"<li>{E(x)}</li>" for x in d["ozellik"])
    return (f'<article class="en-arac en-{i}"><h3>{E(u["ad"])}</h3><p class="en-ne">{E(d["ne"])}</p><ul>{li}</ul>'
            f'<p class="en-dil">{E(d["dil"])}</p><p class="en-eyl"><a class="dugme kir" href="{E(u["url"] + d["ek"])}">Open {E(u["ad"])}</a>'
            f'<a class="dugme acik" href="https://www.youtube.com/watch?v={d["video"]}">Watch the English video</a></p></article>')
_en_tr = "".join(f'<li><b>{E(EN_ATOLYE[k][0])}</b><span>{E(EN_ATOLYE[k][1])}</span><a href="{E(_ue[k]["url"])}" lang="tr">{E(_ue[k]["ad"])}</a><i>Turkish interface</i></li>'
                 for k in EN_ATOLYE if k in _ue and _ue[k]["durum"] == "yayinda")
EN_SLOGAN = "Yesterday's wisdom, today's technology"
EN_ALT_SL = "For using technology well, ethically and where it fits."
def _kisalt(t, n):
    return t if len(t) <= n else t[:n-1].rsplit(' ',1)[0].rstrip(',;:') + '…'
# İngilizce menü tek yerden (İdiye 26 Ara 22:20 "ana menü farklı"): ana sayfa ve öbür İngilizce sayfalar aynı.
EN_MENU = ('<nav aria-label="Main"><a href="/en/tools/">Tools</a><a href="/en/museum/">Museum</a><a href="/en/2050/">2050</a><a href="/en/unknown/">The Box of the Unknown</a>'
  '<a href="/en/proverbs/">Proverbs</a><a href="/en/#series">Series</a><a href="/en/about/">About</a><a class="dil" href="/" hreflang="tr" lang="tr">Türkçe</a></nav>')
_EN_UST = f'<header class="ust koyu"><div class="w"><a class="logo" href="/en/"><img src="{LOGO}" alt="Herkese Eğitim, English home" width="200" height="46"></a><nav aria-label="Main"><a href="/en/#teachers">Tools</a><a href="/en/proverbs/">Turkish proverbs</a><a href="/en/unknown/">The Box of the Unknown</a><a href="/en/inside/">What’s Inside?</a><a href="/en/about/">About</a><a class="dil" href="/" hreflang="tr" lang="tr">Türkçe</a></nav></div></header>'
_EN_UST = re.sub(r'<nav aria-label="Main">.*?</nav>', lambda m: EN_MENU, _EN_UST, count=1, flags=re.S)  # tek menü
assert '/en/tools/' in _EN_UST
_soz_en = [a for a in atasozleri if a.get("en")]
_bugun_en = max(_soz_en, key=lambda a: ((a.get("tarih") or ""), a.get("no") or 0)) if _soz_en else None
# İngilizce sayfa sonu: Türkçe sayfa sonunun (ALT) aynısı, metinler İngilizce
_en_odev = (f'<a class="odev" href="{en_soz(_bugun_en["en"])}"><span class="odev-e">Today’s homework</span><b>{E(_bugun_en["en"]["literal"])}</b>'
            f'<span class="odev-n">Guess the meaning first, then check.</span></a>') if _bugun_en else ""
_EN_ALT = re.sub(r'<dialog class="kare".*?</dialog>\n?', "", ALT, flags=re.S)
_EN_ALT = _EN_ALT.replace('<p class="cikis-b">Zil çaldı.</p>', '<p class="cikis-b">Zil çaldı</p>')  # 11 Kas: başlıkta nokta yok; eski build.py ile de çalışır
for _a, _b in [("<p class=\"cikis-b\">Zil çaldı</p>", "<p class=\"cikis-b\">The bell rang.</p>"),
               ("Yarın yine buradayız. Çıkmadan bir ödev:", "See you tomorrow. One piece of homework before you go:"),
               ('aria-label="Sosyal medya"', 'aria-label="Social media"'),
               ("Mıknatısları tahtada gezdirebilirsiniz.", "You can move the magnets around the board."),
               ('<li><a href="/atolyeler/">Atölyeler</a></li><li><a href="/canta/">Çanta</a></li><li><a href="/konu/">Konu önerin</a></li><li><a href="/hakkinda/">Hakkında</a></li><li><a href="/gizlilik/">Gizlilik</a></li>',
                '<li><a href="/en/about/">About</a></li><li><a href="/" hreflang="tr" lang="tr">Türkçe</a></li>'),
               ("Bu site çerez kullanmaz; ziyaretler kişisel veri toplanmadan sayılır. YouTube videoları siz dokunana kadar yüklenmez.", "No cookies. Visits are counted without collecting personal data. YouTube videos load only when you tap them.")]:
    assert _a in _EN_ALT, ("EN sayfa sonu", _a)
    _EN_ALT = _EN_ALT.replace(_a, _b)
_EN_ALT = _EN_ALT.replace(">Claude ile birlikte hazırlandı</a>", ">Made together with Claude</a>").replace(">Claude ile birlikte hazırlandı</span>", ">Made together with Claude</span>")  # 11 Kas: yeni build.py ile gelir; eski build.py'de yoksa dokunmaz
if _oh: _EN_ALT = _EN_ALT.replace(_oh, _en_odev)
assert "Bugünün ödevi" not in _EN_ALT and "Zil çaldı" not in _EN_ALT
_EN_ALT = _EN_ALT.replace('<li><a href="/en/about/">About</a></li>', '<li><a href="/en/about/">About</a></li><li><a href="/en/privacy/">Privacy</a></li>')  # g140: gizlilik bağlantısı (Türkçe altbilgide de var)
assert "/en/privacy/" in _EN_ALT
_EV_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10M10 20v-6h4v6"/></svg>'
def _en_yol(*parca):
    """Türkçe yol satırının aynısı (ev, ayak izi, tabela), İngilizce."""
    ic = [f'<a class="eve" href="/en/" title="Home">{_EV_SVG}Home</a>']
    for i, (ad, h) in enumerate(parca):
        ic.append('<i class="ayak" aria-hidden="true"></i>')
        ic.append(f'<a href="{h}">{E(ad)}</a>' if h else f'<span class="tabela" aria-current="page">{E(ad)}</span>')
    return '<nav class="yol" aria-label="You are here">' + "".join(ic) + '</nav>'
def _en_vid(v, ad):
    if not v: return ""
    img = f'<img src="{v["kapak_w"]}" alt="" loading="lazy">' if v.get("kapak_w") else ""
    return f'<button class="vid{" dik" if v.get("dik") else ""}" type="button" data-id="{E(v["id"])}" data-cc="en" aria-label="Play the video: {E(ad)}">{img}<span class="oynat" aria-hidden="true"></span></button>'
def _en_band(k, ad, ne, hid):
    return f'<div class="yol-band yb-{k}" id="{hid}"><div class="w"><h2>{ad}</h2><p>{ne}</p></div></div>'
_EN_YOL = [
 ("merak", "Curious minds", "A Turkish proverb every day, translated word for word. Short videos: guess first, then watch.",
   [("Turkish proverbs", "/en/proverbs/")] + ([("Today’s proverb", en_soz(_bugun_en["en"]))] if _bugun_en else []), "curious"),
 ("ogretmen", "Teachers", "For the classroom: tools that open in the browser. Nothing to install, no account.",
   [("Two tools in English", "#teachers")], "teachers"),
 ("ogrenci", "Students", "Workshops students work through at their own pace: guess, try, see what happens. Turkish interface for now.",
   [("Workshops", "#students")], "students"),
]
_en_yollar = '<nav class="yollar en-yollar" aria-label="Who it is for"><div class="w">' + "".join(
  f'<div class="yk yk-{k}"><h2><a href="#{hid}">{ad}</a></h2><p>{ne}</p><p class="yk-b">' + "".join(f'<a href="{h}">{E(t)}</a>' for t,h in l) + '</p></div>'
  for k,ad,ne,l,hid in _EN_YOL) + '</div></nav>'
_en_bsoz = (f'<section class="blm bsoz" aria-labelledby="en-bsoz"><div class="w"><p class="bsoz-k">Today’s Turkish proverb</p>'
  f'<h2 id="en-bsoz"><a href="{en_soz(_bugun_en["en"])}">{E(_bugun_en["en"]["literal"])}</a></h2>'
  f'<p class="bsoz-a"><span lang="tr">{E(_bugun_en["soz"])}</span></p>'
  f'<p class="bsoz-b"><a class="dugme acik" href="{en_soz(_bugun_en["en"])}">Meaning and video</a><a class="dugme acik" href="/en/proverbs/">All Turkish proverbs</a></p></div></section>') if _bugun_en else ""
_EN_NAV = '<nav aria-label="Main"><a href="/en/#teachers">Tools</a><a href="/en/proverbs/">Turkish proverbs</a><a href="/en/unknown/">The Box of the Unknown</a><a href="/en/inside/">What’s Inside?</a><a href="/en/about/">About</a><a class="dil" href="/" hreflang="tr" lang="tr">Türkçe</a></nav>'
_bk = None
if _bugun_en:
    _bv = VBY.get(_bugun_en.get("video")) or {}
    _bk = _bugun_en.get("kapak_w") or _bv.get("kapak_w")
_en_cuma = (f'<a class="cuma-not" href="{en_soz(_bugun_en["en"])}">' + (f'<img src="{_bk}" alt="">' if _bk else f'<span class="soru-b">{E(_bugun_en["en"]["literal"])}</span>')
            + f'<small>Today’s Turkish proverb</small><b>{E(_bugun_en["en"]["literal"])}</b><span>Guess what it means.</span>'
            + '<span class="bul">You found it. Now guess what it means.</span></a>') if _bugun_en else ""
_en_veri = json.dumps({"soz":[{"s":a["soz"],"u":en_soz(a["en"]),"n":a.get("no")} for a in _soz_en]}, ensure_ascii=False).replace("</","<\\/")
_EN_SAHNE = f'''<header class="ust"><div class="w"><a class="logo" href="/en/"><img src="{LOGO_ACIK}" alt="Herkese Eğitim, English home" width="200" height="46"></a>{_EN_NAV}</div></header>
<main id="ana" class="en-ana">
<section class="sahne" aria-labelledby="h1" data-soz-et="Turkish proverb No. " data-soz-son=": meaning"><div class="arka" aria-hidden="true"><div class="duvar gece">{"".join(duvar)}</div><div class="gunkat"><div class="duvar gun">{"".join(duvar).replace(' loading="lazy"',"")}</div></div><div class="ortu"></div></div>
<canvas class="tahta" id="tahta" aria-hidden="true"></canvas>
<div class="w"><div class="yazi">
<h1 id="h1" class="gir" style="--d:150ms">{E(EN_SLOGAN)}</h1>
<p class="alt alt-sl gir" style="--d:300ms">{E(EN_ALT_SL)}</p>
<a class="ben gir" style="--d:420ms" href="/en/about/"><img src="{AVATAR}" alt="" width="58" height="58"><span><b style="color:var(--krem);font-weight:650" lang="tr">İdiye Ökten</b><br><i class="soz">For the love of learning and teaching.</i></span></a>
<div class="en-sahne-not gir" style="--d:700ms"><p>Free classroom tools, workshops and a Turkish proverb every day, from Türkiye. Nothing to install, no account.</p><p class="en-sozluk"><span lang="tr">Herkese Eğitim</span>: Turkish for “education for everyone”.</p></div>
</div></div>
{_en_cuma}
<div class="cetvel" role="toolbar" aria-label="Board"><button type="button" id="t-kalem" aria-pressed="false">Pen</button><button type="button" id="t-temizle">Clear</button><button type="button" id="t-ses" aria-pressed="false">Sound</button><span class="ipucu" id="t-ipucu" data-yaz="Write and draw. Circle today’s proverb with the pen.">This page is a board too. Pick up the pen and write.</span></div>
</section>'''

_en_sema = [{"@context":"https://schema.org","@type":"WebPage","name":"Herkese Eğitim in English","description":EN_SLOGAN+": a museum of lost tools, today seen from 2050, short film series, games and Turkish proverbs. All free.","inLanguage":"en","url":SITE+"/en/","isPartOf":{"@id":SITE+"/#site"},"publisher":{"@id":KURUM["@id"]}}]
# ---- /en/ ana sayfa, Yön B "Kelime kelime" (g125). Betik site.js'te (#eb-lit), biçim site.css'te (.eb ...)
_a5 = next(a for a in _soz_en if a.get("no") == 5)
assert _a5["soz"] == "Lafla peynir gemisi yürümez." and _a5["en"]["equivalent"] == "Fine words butter no parsnips."
_EB_KELIME = [("Lafla", "with talk"), ("peynir", "cheese"), ("gemisi", "ship (of cheese)"), ("yürümez", "doesn't move")]
_eb_sw = "".join(f'<button class="ebwd" type="button" aria-pressed="false"><span class="wt" lang="tr">{E(t)}</span><span class="we">{E(e)}</span></button>' for t, e in _EB_KELIME)
def _eb_svg(p): return f'<svg viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
_EB_BILET = [
 ("1", "/en/play/museum-of-later/", "New · Game", "Museum of Later", "Type something you keep putting off. It gets a museum case and a funny label. Do it, and the exhibit runs away.",
  open(os.path.join(KOK, "data", "ertelenenler", "ertelenenler-simge.svg"), encoding="utf-8").read().strip().replace("<svg ", '<svg aria-hidden="true" ', 1)),  # g208
 ("2", "/en/play/2050-dig/", "New · Game", "2050 Dig", "Brush the soil until something from today comes out in amber. No one knows what it is. You write the museum label.",
  '<path d="M4 44c8-4 14 3 22-1s14 2 20-1 8 1 14 0"/><ellipse cx="29" cy="46" rx="11" ry="14" fill="#F6A11C"/><rect x="24.5" y="38" width="9" height="16" rx="2"/><path d="M58 6 44 22"/><path d="M39 20l8 7-6 8-9-8z"/>'),  # g211
 ("3", "/en/play/ferry/", "New · Game", "All aboard the Istanbul ferry", "Drop the token, go on deck, feed the gulls. Plays in your browser, with sound.",
  '<path d="M6 40h52l-7 11H13z"/><path d="M14 40v-9h34v9"/><path d="M24 31V20h8v11"/><path d="M20 35h2M30 35h2M40 35h2"/><path d="M4 59c5-3 9-3 14 0s9 3 14 0 9-3 14 0 9 3 14 0"/>'),  # g175 v3: ilk bilet; İngilizce ana sayfada sarı yığın ve müze bandı yok
 # the-word-stayed-kapi-23-ara (k35): Vapur biletinin yanında. Başlık ve satır müze koridorundaki onaylı kayıttan, simge de koridordaki simge.
 ("4", "/en/play/the-word-stayed/", "New · Game", "The object is gone. The word stayed.", "Seven museum pieces in one text",
  '<g transform="translate(.5 8.4) scale(1.75)"><path d="M3 4.5h30v14H14l-7 5v-5H3z" fill="#fff" stroke="#1b1a20" stroke-width="1.8"/><rect x="7" y="8.5" width="9" height="5.5" rx="1.2" fill="#2f6fae" stroke="none"/><rect x="18.5" y="8.5" width="10.5" height="5.5" rx="1.2" fill="#e3b23c" stroke="none"/></g>'),
 ("5", "/en/unknown/", "Web page", "The Box of the Unknown", "Type a topic. The box tells you what humanity still does not know about it, with sources.",
  '<path d="M10 26h44v28H10z"/><path d="M8 26l6-10h36l6 10"/><path d="M32 14V4M20 12l-5-7M44 12l5-7"/><path d="M24 38h16"/>'),
 ("6", "/en/holidays-around-the-world/", "Classroom game, free", "Holidays Around the World", "Teams take turns. A right answer opens one square. Play all 36 questions in your browser.",
  '<circle cx="32" cy="32" r="24"/><ellipse cx="32" cy="32" rx="10" ry="24"/><path d="M8 32h48M12 20h40M12 44h40"/>'),
 ("7", "/en/tools/ciztahta/", "Browser tool", "ÇizTahta", "A whiteboard that opens in your browser. Open a PDF and write on every page. No account.",
  '<rect x="6" y="10" width="52" height="36" rx="4"/><path d="M14 34c6-12 10 6 16-4s8 2 14-6"/><path d="M22 56h20M32 46v10"/>'),
 ("8", "/en/tools/yaztahta/", "Browser tool", "YazTahta", "Keyboard skills for grades 1 to 4. Where each key is and what it does. English interface, US layout.",
  '<rect x="4" y="18" width="56" height="30" rx="4"/><path d="M12 27h4M22 27h4M32 27h4M42 27h4M52 27h0M12 35h4M22 35h4M32 35h4M42 35h6M18 42h28"/>'),
 ("9", "/en/tools/rhythm-fruits/", "Classroom game", "Rhythm Fruits", "Tap a fruit and hear its name as a beat, one syllable per sound. Line fruits up and play your own rhythm. Has an English tab.",
  '<circle cx="24" cy="38" r="14"/><path d="M24 24c0-6 4-10 10-12"/><path d="M44 14v28M52 14v28"/><path d="M44 14l8-4"/>')]
_eb_bilet = "".join(f'<a class="ebtk" href="{E(h)}"><span class="no">{n}</span><span class="bd">{s if s.startswith("<svg") else _eb_svg(s)}<small>{E(k)}</small><h3>{E(b)}</h3><p>{E(t)}</p></span></a>' for n, h, k, b, t, s in _EB_BILET)
def _eb_kare(href, vid, ad, alt, et, tr=None):
    k = (VBY.get(vid) or {}).get("kapak_w")
    assert k, vid
    if tr:  # g148 (İdiye 12 Ara 22:48 "en de"): İngilizce şeritte Türkçe kapak yerine İngilizce yazılı kart
        g = f'<span class="ebtx" aria-hidden="true"><small lang="tr">{E(tr)}</small><em>{E(ad)}</em><i>{E(alt)}</i></span>'
    else:
        g = f'<img src="{E(k)}" alt="" loading="lazy" width="196" height="348">'
    return f'<a class="ebfr" href="{E(href)}">{g}<b>{E(ad)}</b><small>{E(alt)}</small><span class="ebl ebl-en">{E(et)}</span></a>'
# ---- Two Ways (/en/two-ways/), İki Yol'un İngilizce bölümleri (g128). Veri: icerik.json "videolar_en" (build.py). Türkçe sayfalara girmez.
EN_DIZI = {"two-ways": ("Two Ways", "Short stories without words. The screen splits in two, and the same child grows up along two different paths. Years later, you see what happened.")}
_AY_EN = ["January","February","March","April","May","June","July","August","September","October","November","December"]
def _tarih_en(t):
    y, m, g = t.split("-"); return f"{int(g)} {_AY_EN[int(m)-1]} {y}"
_tw = [v for v in videolar_en if v["dizi"] == "two-ways"]
# Video kimliği olmayan İngilizce bölümler (g140): data/two-ways-en.json. Yalnız metin: gönderi satırları, Türkçe karşılığına bağlantı. Video bağlantısı konmaz (kimlik dosyalarda yok).
# "tarih" boş ya da bugünden sonraysa bölüm sitede görünmez (taslak). Kimlik gelince kaydı videolar_en'e taşıyın.
_TWM_YOL = os.path.join(KOK, "data", "two-ways-en.json")
_twm = []
for _x in (json.load(open(_TWM_YOL, encoding="utf-8")) if os.path.exists(_TWM_YOL) else []):
    assert re.fullmatch(r"[a-z0-9-]{3,80}", _x["slug"]) and isinstance(_x.get("no"), int) and _x["baslik"].strip() and len(_x["satirlar"]) == 2, ("two-ways-en kaydı", _x.get("no"))
    assert not any(v.get("no") == _x["no"] for v in _tw) and not any(v["slug"] == _x["slug"] for v in _tw if v.get("slug")), ("two-ways-en: bölüm zaten sitede", _x["no"])
    if _x.get("tr"): assert re.fullmatch(r"[\w-]{6,20}", _x["tr"]), ("two-ways-en tr", _x["no"])
    if not _x.get("tarih") or _x["tarih"] > BUGUN.isoformat(): continue
    _twm.append(dict(_x, dizi="two-ways", kisa_ad=_x["baslik"].strip(), kapak_w=None, dik=True))
assert len({v["slug"] for v in _twm}) == len(_twm) and len({v["no"] for v in _twm}) == len(_twm), "two-ways-en: tekrar"
_tw_all = sorted(_tw + _twm, key=lambda v: (v.get("no") or 0, v["tarih"]))
_TW_KREDI = "Format inspired by @SamosaSociety"
_IKI = sorted([v for v in videolar if v.get("dizi") == "iki-yol"], key=lambda v: _vt(v))  # /iki-yol/ sayfası bu listeden üretilir (yeni bölüm kendiliğinden girer)
def _eb_ays():  # g146: Are You Sure? dizisinin evi
    k = resim("kapak/ays-en-no1.png", "ays-en-no1", 420) or (VBY.get("yd0bIYHHxEw") or {}).get("kapak_w")  # g148: İngilizce No. 1 kapağı
    return (f'<a class="ebfr" href="/en/are-you-sure/">' + (f'<img src="{E(k)}" alt="" loading="lazy" width="196" height="348">' if k else "") + '<b>Are You Sure?</b>'
            '<small>Checking AI answers against the source</small><span class="ebl ebl-en">English page</span></a>')
def _eb_tw():
    if not _tw: return ""
    k = next((x["kapak_w"] for x in reversed(_tw) if x.get("kapak_w")), None)  # en yeni kapaklı bölüm
    return (f'<a class="ebfr" href="/en/two-ways/">' + (f'<img src="{E(k)}" alt="" loading="lazy" width="196" height="348">' if k else "") + '<b>Two Ways</b>'
            f'<small>Short stories without words</small><span class="ebl ebl-en">In English</span></a>')
if _tw:
    _twa, _twn = EN_DIZI["two-ways"]
    def _tw_li(v):
        img = f'<img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="420" height="746" style="width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:10px;margin-bottom:12px">' if v.get("kapak_w") else ""
        return (f'<li><a href="{en_bolum(v)}">{img}<small>Story No. {E(v.get("no") or "")} · {_tarih_en(v["tarih"])}</small>'
                f'<b>{E(v["kisa_ad"])}</b></a></li>')
    yaz("/en/two-ways/", bas("Two Ways: short stories without words | Herkese Eğitim", _twn, "/en/two-ways/",
        sema=[{"@context":"https://schema.org","@type":"CollectionPage","name":_twa,"description":_twn,"inLanguage":"en","url":SITE+"/en/two-ways/"}],
        og=_tw[-1].get("kapak_w"), dil="en", alt=[("en", "/en/two-ways/"), ("tr", "/iki-yol/")] if _IKI else None) + _EN_UST + f'''
<main id="ana" class="sayfa en"><div class="w">
{_en_yol((_twa, None))}
<section class="en-pbas"><h1>{_twa}</h1>
<p>{_twn}</p></section>
<ol class="soz-liste en-pl en-tw">{"".join(_tw_li(v) for v in reversed(_tw_all))}</ol>
<p class="ats-trs"><a href="{"/iki-yol/" if _IKI else "/videolar/#dizi=iki-yol"}" hreflang="tr">In Turkish: <span lang="tr">İki Yol</span></a></p>
</div></main>{_EN_ALT}''')
    for i, v in enumerate(_tw_all):
        trv = VBY.get(v.get("tr")) if v.get("tr") else None
        if v.get("id"):
            sv = sema_video(v, en_bolum(v))
            if sv: sv = dict(sv, inLanguage="en")
            _yt = f'<p class="vd-platform"><a href="https://www.youtube.com/watch?v={E(v["id"])}">Open on YouTube</a></p>'
            _yan = f'<aside>{_en_vid(v, v["kisa_ad"])}</aside>'; _satir = ""; _ac = _kisalt(f"{v['kisa_ad']} {_twn}", 160)
        else:  # video kimliği yok: yalnız metin (g140)
            sv = {"@context":"https://schema.org","@type":"WebPage","name":v["kisa_ad"],"description":" ".join(v["satirlar"]),"inLanguage":"en","url":SITE+en_bolum(v),
                  "isPartOf":{"@type":"CollectionPage","name":_twa,"url":SITE+"/en/two-ways/"}}
            _yt = ""; _yan = ""; _ac = _kisalt(" ".join([v["kisa_ad"], v["satirlar"][0]]), 160)
            _satir = "".join(f"<p>{E(x)}</p>" for x in v["satirlar"]) + f'<p class="ats-trs">{E(_TW_KREDI)}</p>'
        onc = _tw_all[i-1] if i > 0 else None; snr = _tw_all[i+1] if i+1 < len(_tw_all) else None
        gez = ('<p class="en-gez">' + (f'<a href="{en_bolum(onc)}">Previous: {E(onc["kisa_ad"])}</a>' if onc else "<span></span>")
               + (f'<a href="{en_bolum(snr)}">Next: {E(snr["kisa_ad"])}</a>' if snr else "") + "</p>")
        yaz(en_bolum(v), bas(f"{v['kisa_ad']} | Two Ways", _ac, en_bolum(v), sema=[sv] if sv else None, og=v.get("kapak_w"),
            dil="en", alt=[("en", en_bolum(v)), ("tr", video_sayfa(trv))] if trv else [("en", en_bolum(v))]) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w">{_en_yol((_twa, "/en/two-ways/"), (f"Story No. {v.get('no') or ''}", None))}
<div class="soz-sayfa"><article class="makale"><p style="font-weight:700;color:#9A1B15">{_twa} · Story No. {E(v.get("no") or "")}</p><h1>{E(v["kisa_ad"])}</h1>
{_satir}<p>{E(_twn)}</p>
{_yt}
{f'<p class="ats-trs"><a href="{video_sayfa(trv)}" hreflang="tr">In Turkish: <span lang="tr">{E(trv.get("kisa_ad"))}</span></a></p>' if trv else ""}
{gez}</article>
{_yan}</div>
</div></main>{_EN_ALT}""")
if _IKI:
    _iyn = DIZI["iki-yol"][1]
    def _iy_li(v):
        img = f'<img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="420" height="746" style="width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:10px;margin-bottom:12px">' if v.get("kapak_w") and v.get("dik") else ""
        return (f'<li><a href="{video_sayfa(v)}">{img}<small>{tarih_tr(v["tarih"])}</small><b>{E(v["kisa_ad"])}</b></a>'
                f'<a class="iy-yt" href="https://www.youtube.com/watch?v={E(v["id"])}">YouTube\'da aç</a></li>')
    # YAKINDA (İdiye 6 Ara 20:31 'hemen görünsün', 20:32 ok): yayını gelmemiş İki Yol bölümleri kapak + tarihle, tıklanmaz; yayın günü gece yenilemesiyle açılır.
    _iy_yak = sorted([x for x in veri.get("videolar", []) if x.get("dizi") == "iki-yol" and (x.get("tarih") or "") > BUGUN.isoformat()], key=lambda x: x["tarih"])
    def _iy_yli(x):
        w = resim(kp(x["id"]), "v-"+x["id"], 420)
        img = f'<img src="{E(w)}" alt="" loading="lazy" width="420" height="746" style="width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:10px;margin-bottom:12px;opacity:.55;filter:grayscale(.4)">' if w else ""
        ad = E(re.split(r"\s+\|\s+", x.get("baslik") or "")[0])
        return f'<li class="iy-yakin" aria-disabled="true">{img}<small>Yakında · {tarih_tr(x["tarih"])}</small><b>{ad}</b></li>'
    _iy_yak_html = "".join(_iy_yli(x) for x in _iy_yak)
    _iy_en = ('<p class="ats-trs"><a href="/en/two-ways/" hreflang="en" lang="en">In English: Two Ways</a></p>' if _tw else "")
    yaz("/iki-yol/", sayfa("İki Yol: sözsüz kısa hikâyeler | Herkese Eğitim", _iyn, "/iki-yol/",
        f'''<section class="en-pbas"><h1>İki Yol</h1><p>{E(_iyn)}</p></section>
<ol class="soz-liste en-pl en-tw iy-liste">{_iy_yak_html}{"".join(_iy_li(v) for v in reversed(_IKI))}</ol>
{_iy_en}''',
        [{"@context":"https://schema.org","@type":"CollectionPage","name":"İki Yol","description":_iyn,"inLanguage":"tr","url":SITE+"/iki-yol/"}],
        " / İki Yol", og=next((v["kapak_w"] for v in reversed(_IKI) if v.get("kapak_w")), None),
        alt=[("tr", "/iki-yol/"), ("en", "/en/two-ways/")] if _tw else None))
_EB_FILM_ID = {"xvpLaY3ABHM", "i782m2_LpRU", "wnPAGstIWMA", "0sBRSeLuk8s"}  # g150: _eb_film'deki kimlikler şeritte ikinci kez çıkmaz
_eb_ek = "".join(f'<a class="ebfr{" ebfr-kare" if v["dizi"] == "your-sentence-animated" else ""}" href="https://www.youtube.com/watch?v={E(v["id"])}"><img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="196" height="348"><b>{E(v["kisa_ad"])}</b><small>{E(v.get("etiket") or ("YazTahta" if v["dizi"]=="tools" else "Museum of Lost Tools"))}</small><span class="ebl ebl-en">In English</span></a>' for v in sorted(videolar_en, key=lambda v: v.get("tarih") or "", reverse=True) if v["dizi"] != "two-ways" and v["id"] not in _EB_FILM_ID and v.get("kapak_w"))  # g145: en yeni önde (İdiye 12 Ara 21:41)
_eb_film = "".join([
 _eb_kare("/en/proverbs/a-cheese-ship-does-not-move-with-talk/", "xvpLaY3ABHM", "A cheese ship doesn't move with talk", "Turkish proverb No. 5", "English subtitles", tr="Lafla peynir gemisi yürümez"),
 _eb_kare("/en/proverbs/stretch-your-feet-according-to-your-quilt/", "i782m2_LpRU", "Stretch your feet according to your quilt", "Turkish proverb No. 6", "English subtitles", tr="Ayağını yorganına göre uzat"),
 _eb_kare("/en/proverbs/in-a-village-with-many-roosters/", "wnPAGstIWMA", "In a village with many roosters, morning comes late", "Turkish proverb No. 1", "English subtitles", tr="Horozu çok olan köyde sabah geç olur"),
 _eb_kare("https://www.youtube.com/watch?v=0sBRSeLuk8s", "0sBRSeLuk8s", "Who made this proof? Superintelligence?", "Sounds true, isn't it No. 1", "In English")])
_eb_mzk = resim("icinde-ne-var/muze-koridor-en.png", "muze-koridor-en", 640)  # g161: kartta tek alet değil, müzenin kendisi; tabela İngilizce (vitrinler /en/museum/ sahnelerinden)
def _eb_satir(n, href, vid, ad, tr, ne, ek="", lab='<span class="ebl ebl-tr">in Turkish</span>'):
    k = (VBY.get(vid) or {}).get("kapak_w") if vid else _eb_mzk
    assert k, vid
    return f'<a class="ebrow" href="{E(href)}"><span class="n">{n}</span><img src="{E(k)}" alt="" loading="lazy" width="120" height="90"><div><h3>{E(ad)}</h3><div class="t" lang="tr">{E(tr)}</div><p>{E(ne)}</p>{ek}</div>{lab}</a>'
_eb_dizi = "".join([
 _eb_satir(1, "/videolar/#d-bekleyis", "p5AF9Zlsnkc", "The Wait", "Bekleyiş", "How long did we wait for a home phone line, a song, a photo? One question, one number."),
 _eb_satir(2, "/videolar/#d-unutulmaya", "ClAZvVzsNaY", "Fading Words", "Unutulmaya yüz tutmuş sözcükler", "Old Turkish words few people use today. Guess the meaning, then see the word."),
 _eb_satir(3, "/iki-yol/", "l_whzqR34QI", "Stories", "Hikâye", "Short illustrated stories from the old neighbourhood: the grocer's ledger, and the same child on two different paths."),
 _eb_satir(4, "/en/museum/", None, "The Museum of Lost Tools", "Kayıp Aletler Müzesi", "A small online museum of things we stopped using: the cassette, the telephone, the encyclopedia, the ball mouse.", lab='<span class="ebl ebl-en">English page</span>')])
# g159 (İdiye 16 Ara 19:30): Vitrin kartı ve menü bağlantısı. Biçim yalnız bu sayfada; site.css değişmez (bütün sayfaların ?v= sürümü aynı kalır).
_EB_VT_CSS = ("<style>.ebfr.ebfr-kare img{object-fit:contain;background:#FFF4DE}.ebvt{display:grid;grid-template-columns:220px minmax(0,1fr) auto;gap:8px 24px;align-items:center;margin-top:22px;padding:16px 24px 16px 16px;border-radius:14px;background:#FFF4DE;color:#2A1C10}"
  ".ebvt img{width:100%;height:auto;display:block;border-radius:10px}.ebvt small{display:block;font-size:15px;font-weight:700;color:#6B4A00}.ebvt h2{font-size:30px;font-weight:800;line-height:1.1;margin:2px 0 6px;color:#2A1C10}.ebvt p{font-size:18px;line-height:1.4;max-width:46ch}"
  ".ebvt .ebvd{display:flex;flex-direction:column;align-items:center;gap:4px}.eb .ebvt .ebd{background:#1F5A73;color:#FFF4DE;white-space:nowrap}.ebvt .ebvs{display:inline-flex;align-items:center;min-height:44px;padding:0 8px;font-size:17px;font-weight:700;color:#1F5A73}"
  "@media (max-width:900px){.ebvt{grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:12px 16px;padding:16px}.ebvt .ebvd{grid-column:1/-1;align-items:stretch}.ebvt .ebvs{justify-content:center}}</style>")
_eb_vitrin = (f'<section class="ebvt" aria-labelledby="eb-vt"><img src="{_VT_G["kart"]}" alt="" width="440" height="280"><div><small>New. Free Chrome extension</small><h2 id="eb-vt">Vitrin</h2>'
  f'<p>{E(VITRIN_EN["kisa"])} Vitrin sorts your bookmarks onto shelves by topic.</p></div>'
  f'<div class="ebvd"><a class="ebd" href="{VITRIN_URL}">Get it on Chrome Web Store</a><a class="ebvs" href="/en/vitrin/">See how it works</a></div></section>')
# g208: Vitrin bölümünün altında Sıcak Sandalye; g212: mağaza düğmesi açık
_eb_sandalye = ('<section class="ebvt" aria-labelledby="eb-gc"><img src="/img/sicak-sandalye/sicak-sandalye-kart.webp" alt="" width="640" height="360"><div><small>New. Free Chrome extension</small><h2 id="eb-gc">Grumpy Chair</h2>'
  '<p>Sit too long and your chair speaks up. Not for your health. It just needs to breathe.</p></div>'
  f'<div class="ebvd"><a class="ebd" href="{SANDALYE_URL}">Get it on Chrome Web Store</a><a class="ebvs" href="/en/grumpy-chair/">See how it works</a></div></section>')
# İki kapı (İdiye 26 Ara 20:41 "burdan mouse ile nasıl geçecek insanlar"): müze ve 2050 İngilizce ana sayfada görünür yerde.
_EB_KP_CSS = ("<style>.ebkp{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}.ebkp a{display:flex;flex-direction:column;border-radius:14px;overflow:hidden;text-decoration:none;background:#141B2B;color:#F5E6C8}.ebkp a.k50{background:#FFA41C;color:#3D1101}"
  ".ebkp .kr{overflow:hidden;aspect-ratio:16/9}.ebkp img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}.ebkp a:hover img{transform:scale(1.04)}"
  ".ebkp h2{font-size:30px;font-weight:800;line-height:1.1;margin:16px 22px 6px;color:inherit}.ebkp p{font-size:18px;line-height:1.4;margin:0 22px 16px;color:inherit}"
  ".ebkp b{align-self:flex-start;margin:auto 22px 22px;padding:12px 20px;border-radius:999px;font-size:17px;font-weight:700;background:#F5E6C8;color:#231B1B}.ebkp .k50 b{background:#3D1101;color:#FFE3A0}.ebkp a:focus-visible{outline:4px solid #fff;outline-offset:3px}"
  "@media (max-width:760px){.ebkp{grid-template-columns:1fr;gap:16px}}@media (prefers-reduced-motion:reduce){.ebkp img{transition:none}.ebkp a:hover img{transform:none}}</style>")
_eb_kapi = (f'<div class="ebkp"><a href="/en/museum/"><div class="kr"><img src="{resim("icinde-ne-var/muze-koridor-en.png", "muze-kapi-en", 1000)}" alt="" width="1000" height="563"></div><h2>Museum of Lost Tools</h2><p>The cassette, the dial phone, the kerosene lamp. Take them apart and see how they worked.</p><b>Enter the museum</b></a>'
  f'<a class="k50" href="/en/2050/"><div class="kr"><img src="{_V50}" alt="" width="1000" height="563"></div><h2>The 2050 Case</h2><p>Things we use today, found in amber in 2050. The guide guesses what they were for.</p><b>Enter 2050</b></a></div>')
# Seri rafı (İdiye 26 Ara 21:07 "en de seriler nerde"): İngilizce filmler ve diziler tek rafta. Film saati gelince kart kendiliğinden açılır (filmler.py data-fl betiği).
_EB_SR_CSS = ("<style>.ebsr{margin-top:44px;scroll-margin-top:20px}.ebsr h2{font-size:40px;font-weight:800;line-height:1.05;margin:0 0 18px}.ebsr ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px 18px}"
  ".ebsr a,.ebsr .kp{display:block;color:inherit;text-decoration:none}.ebsr .g{display:block;aspect-ratio:16/9;border-radius:12px;overflow:hidden;background:#0E2C39}.ebsr img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}.ebsr a:hover img{transform:scale(1.05)}"
  ".ebsr b{display:block;font-size:20px;line-height:1.2;font-weight:800;margin:11px 0 4px}.ebsr a:hover b{text-decoration:underline;text-underline-offset:3px}.ebsr small{display:block;font-size:16px;line-height:1.35}.ebsr .kp img{opacity:.5}.ebsr .kp small{color:#FFC21C;font-weight:700}"
  ".ebsr .sz{display:flex;align-items:center;padding:0 9%;background:#FFC21C;color:#2A1C10;font-size:clamp(17px,1.75vw,25px);line-height:1.12;font-weight:800;text-wrap:balance}.ebsr .srk img{object-position:50% 28%}.ebsr .srk2 img{object-position:50% 50%}"
  ".ebsr p{margin:20px 0 0}.ebsr p a{display:inline;font-weight:700;text-decoration:underline;text-underline-offset:3px}"
  ".ebt .logo{flex:none}@media (min-width:901px) and (max-width:1240px){.ebt nav{flex-wrap:nowrap;font-size:15.5px;gap:2px}.ebt nav a{padding:0 8px;white-space:nowrap}}@media (min-width:901px) and (max-width:1000px){.ebt nav{font-size:14.5px}.ebt nav a{padding:0 6px}}"
  "@media (max-width:900px){.ebsr ul{grid-template-columns:1fr 1fr;gap:20px 14px}.ebsr h2{font-size:32px}.ebsr b{font-size:17px}.ebsr small{font-size:15px}}</style>")
def _sr(href, g, ad, ne, sinif=""): return f'<a href="{E(href)}"><span class="g {sinif}">{g}</span><b>{E(ad)}</b><small>{E(ne)}</small></a>'
def _sr_im(k, ek=""): return f'<img src="{E(k)}" alt="" loading="lazy" width="640" height="360">'
# g206: rafta yalnız açılmış filmler ve sıradaki tek film görünür; raf 8 kartı geçmez. Öbür filmler gizli basılır, saati gelince betik raf penceresini kaydırır.
_sr_f = sorted(globals().get("FILM_EN", []), key=lambda f: (fl_en_ac(f), FILMLER.index(f)))
def _sr_film(_f, gizli):
    _h = " hidden" if gizli else ""
    _kp = f'<div class="kp"><span class="g">{_sr_im(_f["en"]["k640"])}</span><b>{E(_f["en"]["dizi"])}</b><small>Opens {fl_tarih_en(fl_en_ac(_f))}, Istanbul time</small></div>'
    if not _f["en"]["youtube"]: return f'<li data-srf data-fl{_h}>{_kp}</li>'  # g207: kimlik bekliyor; <template> yok, betik açmaz
    _ic = _sr(fl_en_yt(_f), _sr_im(_f["en"]["k640"]), _f["en"]["dizi"], _f["en"]["soru"])
    if fl_en_acik(_f): return f"<li data-srf{_h}>{_ic}</li>"
    return f'<li data-srf data-fl data-yayin="{fl_en_ac(_f)}"{_h}>{_kp}<template>{_ic}</template></li>'
_sr_tw = next((x["kapak_w"] for x in reversed(_tw) if x.get("kapak_w")), None) if _tw else None
_sr_l = [f"<li>{x}</li>" for x in [
  _sr("https://www.youtube.com/playlist?list=PLM8KuLKeuEww", _sr_im(resim("diziler/your-sentence.jpg", "dizi-your-sentence", 640)), "Your Sentence, Animated", "Sentences people posted on X, acted out by paper birds."),
  _sr("/en/two-ways/", _sr_im(_sr_tw), "Two Ways", "The same child on two different paths, without words.", "srk2") if _sr_tw else "",
  _sr("/en/museum/", _sr_im(resim("icinde-ne-var/muze-koridor-en.png", "dizi-museum", 640)), "Museum of Lost Tools", "The cassette, the dial phone, the kerosene lamp. Take them apart and see how they worked."),
  _sr("/en/proverbs/", "A cheese ship doesn\'t move with talk", "Turkish Proverbs", "What they say, word by word, and what they mean.", "sz")] if x]
_SR_K = 8 - len(_sr_l)  # filmlere kalan yer
_sr_ac = [f for f in _sr_f if fl_en_acik(f)]; _sr_kp = [f for f in _sr_f if not fl_en_acik(f)]
_sr_gor = _sr_ac[-(_SR_K - bool(_sr_kp)):] + _sr_kp[:1]
_sr_l = [_sr_film(f, f not in _sr_gor) for f in _sr_f] + _sr_l
_SR_JS = ('/*sr*/(function(){var u=document.querySelector("#series ul");if(!u)return;function f(){var l=[].slice.call(u.querySelectorAll("li[data-srf]")),'
  'a=l.filter(function(x){return !x.hasAttribute("data-fl")}),k=l.filter(function(x){return x.hasAttribute("data-fl")}),g=a.slice(-(' + str(_SR_K) + '-(k.length?1:0))).concat(k.slice(0,1));'
  'l.forEach(function(x){x.hidden=g.indexOf(x)<0});}f();new MutationObserver(f).observe(u,{subtree:true,attributes:true,attributeFilter:["data-fl"]});})();')
_eb_seri = f'<section class="ebsr" id="series"><h2>Series</h2><ul>{"".join(_sr_l)}</ul><p><a href="/en/films/">All films</a> <a href="https://www.youtube.com/@MyFinchFilms" rel="noopener" style="margin-left:22px">My Finch Films on YouTube</a> <a href="/en/videos/" style="margin-left:22px">All videos</a> <a href="/en/are-you-sure/" style="margin-left:22px">Are You Sure?</a></p></section><script>{_SR_JS}</script>'
_en = bas("Herkese Eğitim: yesterday's wisdom, today's technology",
  EN_SLOGAN + ": a museum of lost tools, today seen from 2050, short film series, games and Turkish proverbs. All free.",
  "/en/", ek_head=_EB_VT_CSS + _EB_KP_CSS + _EB_SR_CSS + globals().get("FILM_EN_CSS", ""), sema=_en_sema, dil="en", alt=DIL_ALT) + f'''<div class="eb"><header class="ebt"><a class="logo" href="/en/"><img src="{LOGO_ACIK}" alt="Herkese Eğitim, English home" width="200" height="46"></a>{EN_MENU}</header>
<main id="ana" class="ebw"><div class="ebhd"><div><h1>{E(EN_SLOGAN)}</h1><p class="ebsub">A museum of lost tools, today seen from 2050, short film series, games and Turkish proverbs. All free.</p></div></div>
{_eb_kapi}{_eb_seri}{_eb_vitrin}{_eb_sandalye}
<section class="ebst" aria-label="A Turkish proverb, word by word"><p class="ebk"><span>A Turkish proverb, word by word. Tap a word.</span><button id="eb-again" type="button">Start over</button></p>
<p class="ebsw" lang="tr">{_eb_sw}</p><p class="eblit" id="eb-lit">In English: <b>A cheese ship doesn't move with talk</b></p>
<p class="ebeq">Closest English saying: {E(_a5["en"]["equivalent"])} <a href="/en/proverbs/">More Turkish proverbs</a></p></section>
<div class="ebtks" id="teachers">{_eb_bilet}</div>
<section class="ebsec" id="english"><h2>In English <small>Videos and subtitles</small></h2><p class="eblead">Turkish proverbs with English subtitles, and videos made in English.</p><div class="ebfilm" tabindex="0" role="region" aria-label="English videos, scrolls sideways">{_eb_tw()}{_eb_ays()}{_eb_ek}{_eb_film}</div></section>
<section class="ebsec" id="turkish"><h2>In Turkish <small>Series, one line each</small></h2><p class="eblead">These videos are spoken in Turkish. The pictures do most of the work.</p><div class="eblist">{_eb_dizi}</div></section>
<div class="ebchalk"><div class="ebcb"><h3>Who makes this</h3><a class="ebben" href="/en/about/"><img src="{AVATAR}" alt="" width="58" height="58"><span><b lang="tr">İdiye Ökten</b><i>For the love of learning and teaching</i></span></a><p>İdiye Ökten makes the tools and the videos, and shares them for free.</p><a class="ebd" href="/en/about/">About</a></div></div></main>
<footer class="ebf"><div class="ebw"><p><span lang="tr">Herkese Eğitim</span> is Turkish for “education for everyone”.</p><p><a href="/en/about/">About</a> <a href="/en/privacy/">Privacy</a> <a href="/" hreflang="tr" lang="tr">Türkçe</a> <a href="https://www.youtube.com/@egitimtek">YouTube @egitimtek</a></p><p class="fn">No cookies. Visits are counted without collecting personal data. Made together with Claude.</p></div></footer></div>
<script data-goatcounter="https://herkeseegitim.goatcounter.com/count" async src="/assets/count.js"></script><script src="/site.js?v={SURUM}"></script></body></html>'''
_en = _en.replace("script-src 'self' ", "script-src 'self' 'sha256-" + base64.b64encode(hashlib.sha256(_SR_JS.encode()).digest()).decode() + "' ", 1)  # g206: raf betiği
yaz("/en/", _en)

# ---- Turkish proverbs (/en/proverbs/): veri data/atasozleri_en.json + icerik.json atasozleri; sayfalara elle dokunulmaz
def _en_soz_li(a):
    e = a["en"]
    return (f'<li><a href="{en_soz(e)}"><small>No. {E(a.get("no"))}</small><b>{E(e["literal"])}</b>'
            f'<span lang="tr">{E(a["soz"])}</span></a></li>')
_ens_set = {"@type":"DefinedTermSet","@id":SITE+"/en/proverbs/#set","name":"Turkish proverbs","inLanguage":"en","url":SITE+"/en/proverbs/"}
if _soz_en:
    yaz("/en/proverbs/", bas("Turkish proverbs, word for word | Herkese Eğitim",
      "Old Turkish proverbs translated word for word, with their meaning, the closest English saying and a short video with English subtitles.",
      "/en/proverbs/", sema=[dict({"@context":"https://schema.org"}, **_ens_set, hasDefinedTerm=[{"@type":"DefinedTerm","name":a["soz"],"alternateName":a["en"]["literal"],"url":SITE+en_soz(a["en"])} for a in _soz_en])],
      dil="en", alt=[("en","/en/proverbs/"),("tr","/atasozleri/")]) + _EN_UST + f'''
<main id="ana" class="sayfa en"><div class="w">
{_en_yol(("Turkish proverbs", None))}
<section class="en-pbas"><h1>Turkish proverbs, word for word</h1>
<p>Old Turkish sayings, first translated literally, then explained. Each one has a short video with English subtitles.</p></section>
<ol class="soz-liste en-pl">{"".join(_en_soz_li(a) for a in reversed(_soz_en))}</ol>
</div></main>{_EN_ALT}''')
def _ats_kelime(a, e):
    """Türkçe sözcükler + İngilizce karşılıklar ve literal içindeki parlatma aralıkları. Uymazsa (None, None) ve UYARI."""
    w = e.get("words") or []
    if not w: return None, None
    tr = re.sub(r"[.,;:!?]", "", a["soz"]).split()
    if [x[0] for x in w] != tr:
        print("UYARI: atasozleri_en words Türkçe sözle uymuyor, no", a.get("no")); return None, None
    lit = e["literal"]; ar = []
    for i, x in enumerate(w):
        for parca in (x[2] if len(x) > 2 else "").split("|"):
            if not parca: continue
            m = re.fullmatch(r"(.*?)(?:#(\d+))?", parca); ifade, kac = m.group(1), int(m.group(2) or 1)
            bul = [k.start() for k in re.finditer(r"(?<!\w)" + re.escape(ifade) + r"(?!\w)", lit)]
            if len(bul) < kac:
                print("UYARI: atasozleri_en parlatma bulunamadı, no", a.get("no"), parca); return None, None
            ar.append((bul[kac-1], bul[kac-1] + len(ifade), i))
    bir = {}
    for s1, e1, i in ar: bir.setdefault((s1, e1), []).append(str(i))  # aynı parça iki sözcüğe ait olabilir (çok + olur)
    ar = sorted((s1, e1, " ".join(ii)) for (s1, e1), ii in bir.items())
    for (s1, e1, _), (s2, _, _) in zip(ar, ar[1:]):
        if s2 < e1:
            print("UYARI: atasozleri_en parlatma çakışıyor, no", a.get("no")); return None, None
    h, p = "", 0
    for s1, e1, i in ar:
        h += E(lit[p:s1]) + f'<span class="ats-p" data-w="{i}">{E(lit[s1:e1])}</span>'; p = e1
    h += E(lit[p:])
    h = re.sub(r"\(([^()<]*)\)", r'<span class="ats-par">(\1)</span>', h)
    k = " ".join(f'<button class="ats-k" type="button" data-w="{i}"><span class="ats-t">{E(x[0])}</span><span class="ats-gl" lang="en">{E(x[1])}</span></button>' for i, x in enumerate(w))
    return h, k
for i,a in enumerate(_soz_en):
    e = a["en"]; v = VBY.get(a.get("video")) or ({"id":a["video"],"baslik":a["soz"],"kapak_w":a.get("kapak_w"),"dik":True,"tarih":a.get("tarih")} if a.get("video") else None)
    lit = e["literal"].rstrip(".")
    esd = e.get("equivalent") or "No direct English equivalent."
    esb = "English equivalent"
    if esd.startswith("Closest:"): esb, esd = "Nearest English saying", esd[8:].strip()[:1].upper() + esd[8:].strip()[1:]
    kay = ("A folk saying not found in the TDK dictionary. The meaning is our own interpretation." if (e.get("source") or "").lower().startswith("folk")
           else "Meaning from the TDK (Turkish Language Association) dictionary.")
    sema = [{"@context":"https://schema.org","@type":"DefinedTerm","name":a["soz"],"alternateName":e["literal"],"description":e["meaning"],"inLanguage":"tr",
             "inDefinedTermSet":_ens_set,"url":SITE+en_soz(e),"sameAs":SITE+soz_sayfa(a)}]
    if v:
        _vs = sema_video(v, en_soz(e))
        if _vs: sema.append(_vs)
    onc = _soz_en[i-1] if i>0 else None; snr = _soz_en[i+1] if i+1<len(_soz_en) else None
    gez = ('<p class="en-gez">' + (f'<a href="{en_soz(onc["en"])}">Previous: {E(onc["en"]["literal"])}</a>' if onc else "<span></span>")
           + (f'<a href="{en_soz(snr["en"])}">Next: {E(snr["en"]["literal"])}</a>' if snr else "") + "</p>")
    lit_h, kel_h = _ats_kelime(a, e)
    tr_h = f'<p class="ats-tr" lang="tr">{kel_h or E(a["soz"])}</p>'
    no = E(a.get("no"))
    yaz(en_soz(e), bas(f"Turkish proverb: {lit}", _kisalt(f"{e['literal']} Meaning: {e['meaning']}", 160), en_soz(e), sema=sema, og=a.get("kapak_w"),
        dil="en", alt=[("en",en_soz(e)),("tr",soz_sayfa(a))]) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Turkish proverbs", "/en/proverbs/"), (f"No. {a.get('no')}", None))}
<div class="soz-sayfa ats"><article class="makale">
<h1 class="soz ats-lit">{lit_h or E(e["literal"])}</h1>
<p class="ats-q">What do you think it means?</p>
{tr_h}
<p class="ats-ac-p"><button class="dugme ats-ac" type="button" aria-expanded="false" aria-controls="ats-c{no}">Reveal meaning</button></p>
<div class="ats-c" id="ats-c{no}">
<div class="kutu"><h2>Meaning</h2><p>{E(e["meaning"])}</p></div>
<div class="kutu"><h2>{esb}</h2><p>{E(esd)}</p></div>
</div>
<p class="ats-trs"><a href="{soz_sayfa(a)}" hreflang="tr">In Turkish: <span lang="tr">{E(a["soz"])}</span></a></p>
<p class="ats-kay">{E(kay)}</p>
{gez}</article>
<aside>{_en_vid(v, e["literal"]) if v else ""}</aside></div>
</div></main>{_EN_ALT}""")

# ---- About (/en/about/): Türkçe Hakkında'nın ilk tahtası, İngilizce; Claude satırı yalnız burada
_EN_MISYON = "Rooted in education, Herkese Eğitim works to spread the use of technology done well, ethically and where it fits. It aims to make people’s work easier and to help them be more productive and build more meaningful lives."
yaz("/en/about/", bas("About: İdiye Ökten | Herkese Eğitim",
    "İdiye Ökten and Herkese Eğitim. Yesterday's wisdom, today's technology: free classroom tools, workshops and videos for using technology well, ethically and where it fits.",
    "/en/about/", sema=[{"@context":"https://schema.org","@type":"ProfilePage","mainEntity":KISI,"url":SITE+"/en/about/","inLanguage":"en"}],
    dil="en", alt=[("en","/en/about/"),("tr","/hakkinda/")]) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w">{_en_yol(("About", None))}<article class="hk">
<section class="hk-bas">
<div class="hk-kim"><img src="{AVATAR}" alt="Drawing of İdiye Ökten" width="150" height="150"><div><h1 lang="tr">İdiye Ökten</h1><p class="soz">For the love of learning and teaching.</p></div>
<aside class="hk-yaz" aria-label="Write to me"><p class="hk-yaz-b">Write to me</p><p>Tell me your class topic and let’s think about a workshop together.</p><p class="hk-yaz-a"><a class="dugme kir" href="mailto:herkeseegitimtek@gmail.com">Send an email</a></p><p class="hk-yaz-e">herkeseegitimtek@gmail.com</p></aside></div>
<div class="hk-oyku">
<p>I have been in education for thirty years. At <span lang="tr">Herkese Eğitim</span> I share free resources for teachers, students and anyone else: tools that open on the classroom board, workshops built on Turkish curriculum outcomes, three-second quiz questions, a Turkish proverb series and special-day videos.</p>
<p>My first job, in 1997, brought me into education. <span lang="tr">Herkese Eğitim</span> was first the name of our project that came third in education, university category, at the TEKNOFEST Technology for Humanity competition in 2018. The project’s course is now open to everyone on <a href="https://ocw.metu.edu.tr/course/view.php?id=276">METU OpenCourseWare</a>. During the pandemic, in the summer of 2020, we met with teachers every evening for 15 days, under this name. Each day we looked at one web tool; the articles appeared on <span lang="tr">Bilim Şenliği</span> and the how-to videos on the <a href="https://www.youtube.com/@egitimtek">YouTube channel</a>. More than a hundred videos on Padlet, Wakelet, Wordwall, Edpuzzle, Quizizz, Flipgrid, Mentimeter and others were collected on a Wakelet board. Now it is the name of this library. In the age of AI, the sharing goes on.</p>
<p>Claude is my teammate in this work. <span class="kalp" role="img" aria-label="heart">♥</span></p>
</div>
</section>
<section class="hk-misyon" aria-label="Herkese Eğitim"><p class="hk-sl">{E(EN_SLOGAN)}</p><p class="hk-mi">{E(_EN_MISYON)}</p></section>
<p class="ats-trs"><a href="/hakkinda/" hreflang="tr">In Turkish: <span lang="tr">Hakkında</span></a> (with talks, certificates and the full timeline)</p>
<p class="ats-trs">Herkese Eğitim is made by İdiye Ökten.</p>
</article></div></main>{_EN_ALT}""")

# ---- The Outside Check (/en/outside-check/, g138): menüde yok, doğrudan bağlantıyla açılır; sitemapte var, noindex yok.
# Sayaç yok: sayfa sonundaki GoatCounter betiği ve CSP'deki goatcounter adresleri bu sayfadan çıkarılır. Varlıklar data/outside-check/ -> /en/outside-check/.
_OC_YOL = "/en/outside-check/"
_OC_KLASOR = os.path.join(KOK, "data", "outside-check")
_OC_AD = {"the-outside-check-card.webp": "card.webp", "the-outside-check-print.pdf": "the-outside-check-print.pdf", "the-outside-check-print.png": "the-outside-check-print.png", "og.png": "og.png"}
os.makedirs(os.path.join(OUT, "en", "outside-check"), exist_ok=True)
for _ock, _och in _OC_AD.items(): shutil.copy(os.path.join(_OC_KLASOR, _ock), os.path.join(OUT, "en", "outside-check", _och))
_OC_OG_A = "Open, find, match. No source you opened, no repeat."
_OC_ALT = ("The Outside Check card. Take the answer apart before you repeat what an AI told you. "
           "Step 1, Open: get the source outside the chat and open it yourself. "
           "Step 2, Find: find the sentence, Ctrl+F a key word or number. "
           "Step 3, Match: same claim, same name and year, same strength? "
           "Low: skip it. Medium: check the key claim. High: check every claim. "
           "The rule, for medium and high: no source you opened, no repeat. An answer can't check itself.")
_OC_OG_ALT = "What's inside an AI answer? Three real sources, one wrong paragraph: a 2011 card and a 2013 card, two different studies."
_OC_CSS = ("<style>.oc{max-width:620px;margin:0 auto}.oc h1{font-size:clamp(36px,5vw,60px);letter-spacing:-.03em;line-height:1.02;margin:0 0 18px;font-variation-settings:\"wdth\" 85}"
           ".oc-adim{list-style:none;margin:0 0 14px;padding:0;font-size:clamp(28px,4vw,40px);font-weight:800;line-height:1.2;letter-spacing:-.02em}"
           ".oc-kural{font-size:clamp(20px,2.6vw,26px);font-weight:700;margin:0 0 30px}"
           ".oc-kart{margin:0 0 22px}.oc-kart a{display:block}.oc-kart img{display:block;width:100%;max-width:600px;height:auto;margin:0 auto;border-radius:10px;box-shadow:0 6px 0 var(--cizgi)}"
           ".oc-indir{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin:0}</style>")
_oc = bas("The Outside Check | Herkese Eğitim", _OC_OG_A, _OC_YOL, ek_head=_OC_CSS + '<meta property="og:image:width" content="1500"><meta property="og:image:height" content="786">',
    og=_OC_YOL + "og.png", dil="en", alt=[("en", _OC_YOL)], og_baslik="The Outside Check", og_aciklama=_OC_OG_A) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w oc">{_en_yol(("The Outside Check", None))}
<h1>The Outside Check</h1>
<ul class="oc-adim"><li>Open</li><li>Find</li><li>Match</li></ul>
<p class="oc-kural">No source you opened, no repeat</p>
<figure class="oc-kart"><a href="{_OC_YOL}card.webp"><img src="{_OC_YOL}card.webp" alt="{E(_OC_ALT)}" width="1200" height="1600" fetchpriority="high"></a></figure>
<p class="oc-indir"><a class="dugme kir" href="{_OC_YOL}the-outside-check-print.pdf" download="the-outside-check-print.pdf">Download PDF</a><a class="dugme acik" href="{_OC_YOL}the-outside-check-print.png" download="the-outside-check-print.png">Download PNG</a></p>
<p class="oc-makale" style="text-align:center;margin:22px 0 0;font-size:18px;font-weight:700"><a href="https://x.com/cincinosos/status/2131735954746417383">Read the article on X</a></p>
</div></main>"""
_oc_alt = re.sub(r'<script data-goatcounter="[^"]*" async src="/assets/count.js"></script>', "", _EN_ALT)
_oc_alt = _oc_alt.replace(" Visits are counted without collecting personal data. YouTube videos load only when you tap them.", "")
assert "Visits are counted" not in _oc_alt and "YouTube videos load" not in _oc_alt and "No cookies." in _oc_alt
_oc = _oc.replace(" https://herkeseegitim.goatcounter.com", "")
for _a, _b in [('<meta property="og:image:alt" content="The Outside Check">', '<meta property="og:image:alt" content="' + E(_OC_OG_ALT) + '">'),
               ('<meta name="twitter:image" content="https://herkeseegitim.com' + _OC_YOL + 'og.png">', '<meta name="twitter:image" content="https://herkeseegitim.com' + _OC_YOL + 'og.png"><meta name="twitter:image:alt" content="' + E(_OC_OG_ALT) + '">')]:
    assert _oc.count(_a) == 1, _a
    _oc = _oc.replace(_a, _b)
_oc = _oc + _oc_alt
assert "goatcounter" not in _oc.lower() and "count.js" not in _oc, "Outside Check sayfasında sayaç var"
yaz(_OC_YOL, _oc)

# ---- İçinde Ne Var? (bilişim dizisi): data/icinde-ne-var/bolumler.json; her bölüm kendi tek dosyalık 3B sayfası
_INV_YOL = os.path.join(KOK, "data", "icinde-ne-var", "bolumler.json")
INV = json.load(open(_INV_YOL, encoding="utf-8")) if os.path.exists(_INV_YOL) else []
INV_ADRES = "/icinde-ne-var/"
# g154: planlı video saati gelince açılır (İdiye 13 Ara 16:15 "saati gelince açılıyordu"). data/planli.json'u Araclar/planli_site.py Kayit/durum.json'dan yazar
# ("yuklendi" kanıtındaki YouTube kimliği + bölümün yayın saati; elle yazılmaz). Yer "muze/<n>": Kayıp Aletler Müzesi n. vitrin (Muze No<n> -> "video", Muze EN No<n> -> "video_en").
# Saati gelmemiş Türkçe video: bağlantı data-yayin ile gizli, aynı gün "bu akşam 17.30'da" yazısı; saat gelince sayfadaki küçük betik açar (site.js cikti() kuralı, İstanbul saati).
# Derleme saati yayını geçmişse bağlantı düz çıkar. Veride başka kimlik varsa veri korunur (UYARI). Saati gelmemiş İngilizce video eklenmez (EN gizleme yok).
_PL_YOL = os.path.join(KOK, "data", "planli.json")
PLANLI = json.load(open(_PL_YOL, encoding="utf-8")) if os.path.exists(_PL_YOL) else []
_yy_n = datetime.datetime.now()
YY_SIMDI = os.environ.get("SIMDI") or (_yy_n.strftime("%Y-%m-%dT%H:%M") if _yy_n.date() == BUGUN else BUGUN.isoformat() + "T00:00")
def yy_bekliyor(t): return bool(t) and (t if len(t) > 10 else t + "T00:00") > YY_SIMDI
def _yy_ek(t):  # saat ve dakikanın okunuşuna göre 'da/'de/'ta/'te
    h, m = int(t[11:13]), int(t[14:16]); n = m if m else h
    if n == 0: return "'da"
    return "'" + ({1:"de",2:"de",3:"te",4:"te",5:"te",6:"da",7:"de",8:"de",9:"da"}[n % 10] if n % 10 else {1:"da",2:"de",3:"da",4:"ta",5:"de"}[n // 10])
def yy_sar(el, t, ad, sinif=""):  # el: tek öğe (<a ...> ya da <button ...>); planlıysa gizli + aynı gün yazısı
    if not t: return el
    el = re.sub(r"^<(\w+)", lambda m: f'<{m.group(1)} data-yayin="{t}" data-yy hidden', el, count=1)
    if ad is None: return el  # düğme: yazı yok, yalnız gizli
    sc = f' class="{sinif}"' if sinif else ""
    return el + f'<span{sc} data-yayin="{t}" data-yy="once" hidden>{(ad + " " if ad else "")}{("bu akşam" if int(t[11:13]) >= 17 else "bugün") if ad else ("Bu akşam" if int(t[11:13]) >= 17 else "Bugün")} {t[11:13]}.{t[14:16]}{_yy_ek(t)}</span>'
YY_JS = ('/*yy*/(function(){function f(){var s=new Date(Date.now()+3*36e5).toISOString().slice(0,16);'
  '[].forEach.call(document.querySelectorAll("[data-yy]"),function(e){var t=e.getAttribute("data-yayin"),c=t<=s;e.hidden=e.getAttribute("data-yy")==="once"?(c||t.slice(0,10)!==s.slice(0,10)):!c;});}'
  'f();setInterval(f,30000);})();')
YY_EK = '<style>[data-yy][hidden]{display:none!important}</style><script>' + YY_JS + '</script>'
def yy_ekle(h):  # planlı öğe olan sayfaya açılma betiği; sayfada CSP varsa yalnız bu sayfanın script-src'sine betiğin özeti eklenir (öbür sayfalar bayt bayt aynı)
    if " data-yy" not in h or "/*yy*/" in h: return h
    _a, _b, _c = h.rpartition("</body>"); assert _b, "planlı video: </body> yok"; h = _a + YY_EK + _b + _c  # g179: son </body>; müze kapısının açıklama satırında da "</body>" geçiyor, betik oraya düşüp çalışmıyordu
    if "Content-Security-Policy" in h:
        assert "script-src 'self' " in h, "planlı video: CSP script-src bulunamadı"
        h = h.replace("script-src 'self' ", "script-src 'self' 'sha256-" + base64.b64encode(hashlib.sha256(YY_JS.encode()).digest()).decode() + "' ", 1)
    return h
for _p in PLANLI:
    assert re.fullmatch(r"[A-Za-z0-9_-]{11}", _p["video"]) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", _p["yayin"]) and _p["dil"] in ("tr", "en"), "planli.json: kötü satır"
    _m = re.fullmatch(r"muze/(\d+)", _p["yer"]); assert _m, "planli.json: bilinmeyen yer"
    _hv = next((v for _b in INV if _b.get("slug") == "muze" for v in _b.get("vitrinler") or [] if str(v.get("no")) == _m.group(1)), None)
    _al = "video" if _p["dil"] == "tr" else "video_en"
    if not _hv: print(f"UYARI planli: {_p['bolum']}: vitrin {_m.group(1)} yok"); continue
    if _p["dil"] == "en" and _hv.get(_al) == _p["video"]: continue  # İngilizce video veride zaten var
    if _hv.get(_al) and _hv[_al] != _p["video"]: print(f"UYARI planli: {_p['bolum']}: veride {_hv[_al]}, durum.json {_p['video']}; veri korunur"); continue
    if _p["dil"] == "en" and yy_bekliyor(_p["yayin"]): print(f"UYARI planli: {_p['bolum']}: İngilizce video saati gelmedi, eklenmedi"); continue
    _hv[_al] = _p["video"]
    if yy_bekliyor(_p["yayin"]): _hv["video_yayin"] = _p["yayin"]
def _inv_video(b, dil_degis=False):  # dil_degis: İngilizceye geçebilen sayfada düğme yazıları html lang'a uyar (g137); tek dilli müze sayfaları bayt bayt aynı kalır
    if not b.get("video"): return ""
    _en_v = bool(dil_degis and b.get("video_en"))  # g150: İngilizce videosu olan bölümde kimlik tıklayınca html lang'a göre seçilir; düğme "▶ Video"
    _vid_js = ("'+(document.documentElement.lang===\"en\"?\"" + E(b["video_en"]) + "\":\"" + E(b["video"]) + "\")+'") if _en_v else E(b["video"])
    _en_lab = "" if _en_v else " (in Turkish)"
    return ('<style>#hev-ac{position:fixed;left:12px;bottom:80px;z-index:50;font:600 14px/1 system-ui,sans-serif;padding:10px 14px;border-radius:999px;border:2px solid #2A2420;background:#FFC21A;color:#2A2420;cursor:pointer}@media (max-width:700px){#hev-ac{left:auto;right:10px;bottom:auto;top:132px;font-size:13px;padding:8px 12px}}</style>'
      + yy_sar('<button type="button" id="hev-ac">▶ Videosu</button>', b.get("video_yayin"), None) +
      '<dialog id="hev-d" style="position:fixed;inset:0;margin:auto;padding:0;border:0;background:#2A2420;border-radius:14px;max-width:96vw;max-height:96vh;height:fit-content;width:fit-content"><div style="display:flex;justify-content:flex-end;padding:6px"><button type="button" id="hev-k" style="font:600 14px system-ui,sans-serif;background:#F7F0E1;border:0;border-radius:999px;padding:8px 14px;cursor:pointer">Kapat</button></div><div id="hev-v" style="height:min(640px,82vh);aspect-ratio:9/16;max-width:92vw"></div></dialog>'
      '<script>(function(){var d=document.getElementById("hev-d"),v=document.getElementById("hev-v");document.getElementById("hev-ac").onclick=function(){v.innerHTML=\'<iframe src="https://www.youtube-nocookie.com/embed/' + _vid_js + '?autoplay=1&rel=0" title="Video" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen style="width:100%;height:100%;border:0"></iframe>\';d.showModal()};document.getElementById("hev-k").onclick=function(){d.close()};d.addEventListener("close",function(){v.innerHTML=""})' + (';var ab=document.getElementById("hev-ac"),kb=document.getElementById("hev-k"),de=document.documentElement;function dl(){var e=de.lang==="en";ab.textContent=e?"\\u25B6 Video' + _en_lab + '":"\\u25B6 Videosu";kb.textContent=e?"Close":"Kapat"}dl();new MutationObserver(dl).observe(de,{attributes:true,attributeFilter:["lang"]});' if dil_degis else '') + '})();</script>')
def _inv_og(b):  # bağlantı önizlemesi: başlık, açıklama, görsel (bölüm kendi görselini og_gorsel ile verebilir)
    ad = b["ad"][:1].lower() + b["ad"][1:]
    return b.get("og_baslik") or f'{b["soru"]} | İçinde Ne Var?', b.get("og_aciklama") or f"Sayfada kendiniz sökün: {ad}, parça parça.", b.get("og_gorsel") or "/img/paylas-icinde-ne-var.png"
def _inv_meta(b):
    t, a, g = _inv_og(b); u = SITE + INV_ADRES + b["slug"] + "/"
    return (f'<meta property="og:type" content="website"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(a)}">'
      f'<meta property="og:url" content="{E(u)}"><meta property="og:image" content="{SITE}{g}"><meta property="og:locale" content="tr_TR">'
      f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}{g}">\n')
# Müze kapısı: "durum": "mesgul" olan (yayında olmayan) vitrin koridora "Hat meşgul" kutusu olarak girer. Kapıdaki yer tutucu buradan dolar.
# Taslak vitrinin ani/metin alanları sayfaya taşınmaz: yalnız no, mesgul.baslik, mesgul.alt ve video gider.
def _mesgul_vitrinler(b):
    return [v for v in (b or {}).get("vitrinler") or [] if v.get("durum") == "mesgul" and not v.get("yayinda") and v.get("mesgul")]
# g151: müze dosyalarının İngilizce sözlüğüne (var D={…}) vitrinlerin "en" adları derlemede eklenir; müze dosyaları değişmez.
def _muze_d(h):
    ek = {}
    for _b in INV:
        for _v in _b.get("vitrinler") or []:
            if _v.get("en"): ek[_v["ad"]] = _v["en"]["ad"]; ek[_v.get("donem") or _v["ad"]] = _v["en"].get("donem") or _v["en"]["ad"]
    ek["Müze: bütün vitrinler"] = "Museum: all display cases"  # İngilizce müze sayfalarında etiketin altındaki bağlantı
    if not ek or "var D={" not in h: return h
    assert h.count("var D={") == 1, "Müze: D sözlüğü"
    return h.replace("var D={", "var D={" + json.dumps(ek, ensure_ascii=False)[1:-1].replace("</", "<\\/") + ",", 1)
def _muze_ek(b):
    h = open(os.path.join(KOK, "data", b["ek"]), encoding="utf-8").read()
    if "/*hev-mesgul*/" in h:
        m = [dict(no=v["no"], baslik=v["mesgul"]["baslik"], alt=v["mesgul"]["alt"], video=None if v.get("video_yayin") else v.get("video")) for v in _mesgul_vitrinler(b)]
        h = h.replace("null/*hev-mesgul*/", json.dumps(m, ensure_ascii=False).replace("</", "<\\/") + "/*hev-mesgul*/", 1)
    if "/*hev-vitrin*/" in h:  # yayındaki vitrinler: kapı, koridor kutularını bunlara bağlar (Kaset sayfasında telefon, telefon sayfasında Kaset)
        _t = set(filter(None, os.environ.get("VITRIN_TASLAK", "").split(",")))
        vt = [dict(no=v["no"], slug=v["slug"], ad=v["ad"], donem=v.get("donem") or "", url=INV_ADRES + "muze/" + v["slug"] + "/") for v in b.get("vitrinler") or [] if v.get("yayinda") or v["slug"] in _t]
        h = h.replace("null/*hev-vitrin*/", json.dumps(vt, ensure_ascii=False).replace("</", "<\\/") + "/*hev-vitrin*/", 1)
    if 'var DISKET="' in h:  # g156: koridordaki Disket kutusu bölüm sayfasına (İngilizce kopyada ENY ile /en/inside/disket-usb/)
        h = re.sub(r'var DISKET="[^"]*";', lambda m: "var DISKET=" + json.dumps(INV_ADRES + "disket-usb/") + ";", h, count=1)
    return h
# Kısa adres sayacı (İdiye 14 Kas: müze GoatCounter'da görünmüyordu). Bölüm ve vitrin dosyalarında sayaç yok (build.py denetimi);
# yalnız videolarda yazılan kısa adres sayfası, yönlendirmeden önce tek bir GoatCounter pikseli yollar (çerez yok, kimlik yok).
def _kisa_sayac(yol):
    return ('(function(){try{var i=new Image();i.src="https://herkeseegitim.goatcounter.com/count?p="+encodeURIComponent("'
            + yol + '")+"&t="+encodeURIComponent(document.title)+"&r="+encodeURIComponent(document.referrer)+"&rnd="+Math.random().toString(36).slice(2)}catch(e){}})();')
_inv_k = []; _inv_son = None; _inv_one = ""
_EN_INV_B = {}
for b in INV:
    assert re.fullmatch(r"[a-z0-9-]{3,60}", b["slug"]), "İçinde Ne Var: kötü slug"
    assert not b.get("video") or re.fullmatch(r"[A-Za-z0-9_-]{11}", b["video"]), "İçinde Ne Var: kötü video kimliği"
    assert not b.get("video_en") or re.fullmatch(r"[A-Za-z0-9_-]{11}", b["video_en"]), "İçinde Ne Var: kötü İngilizce video kimliği"  # g150
    if (b.get("tarih") or "9") > BUGUN.isoformat(): continue
    _EN_INV_B[b["slug"]] = b  # İngilizce liste (/en/inside/) Türkçe listeyle aynı kural ve aynı veriden: bu satırdan sonrası listelenen bölümdür
    h = open(os.path.join(KOK, "data", b["sayfa"]), encoding="utf-8").read()
    if b.get("vitrinler"): h = _muze_d(h)  # g151: yalnız müze dosyası
    if b.get("video"): h = h.replace("</body>", _inv_video(b, not b.get("tek_dil")) + "\n</body>", 1)
    if b.get("ek"): h = h.replace("</body>", _muze_ek(b) + "\n</body>", 1)
    if b.get("og_kapak"):
        _ok = Image.open(os.path.join(KOK, "data", b["kapak"])).convert("RGB"); assert _ok.size == (1200, 630), "İçinde Ne Var: og kapak 1200x630 olmalı"
        _ok.save(os.path.join(OUT, "img", f"paylas-{b['slug']}.jpg"), quality=86, optimize=True, progressive=True); b["og_gorsel"] = f"/img/paylas-{b['slug']}.jpg"
    assert "</head>" in h and 'property="og:' not in h, "İçinde Ne Var: head"
    _ek = ""
    if 'rel="canonical"' not in h: _ek += f'<link rel="canonical" href="{SITE}{INV_ADRES}{b["slug"]}/">'
    if 'name="description"' not in h: _ek += f'<meta name="description" content="{E(_kisalt(b.get("og_aciklama") or b.get("kisa") or b["ad"], 170))}">'
    if b.get("gizli"): _ek += '<meta name="robots" content="noindex">'  # g206: sayfa açık kalır, hiçbir yerden bağlanmaz
    h = h.replace("</head>", _inv_meta(b) + _ek + "</head>", 1); _inv_son = b
    if "<h1" not in h:  # sahne ekranda çizildiği için görünür başlığı yok: ekran okuyucu ve arama için gizli h1
        h = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + f'<h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">{E(b["ad"])}</h1>', h, count=1)
    yaz(f"{INV_ADRES}{b['slug']}/", h)
    if b.get("kisa_adres"):  # kısa adres (videoda yazılan): /<kisa>/ -> bölüm sayfası; site haritasına girmez. Sorgu korunur (lang= -> dil=); tarayıcı dili Türkçe değilse ?dil=en eklenir
        assert re.fullmatch(r"[a-z0-9-]{3,30}", b["kisa_adres"]), "İçinde Ne Var: kötü kısa adres"
        _ky = os.path.join(OUT, b["kisa_adres"], "index.html"); assert not os.path.exists(_ky), "İçinde Ne Var: kısa adres dolu"
        _hd = INV_ADRES + b["slug"] + "/"
        _en = "" if b.get("tek_dil") else f' · <a href="{_hd}?dil=en" lang="en">Open in English</a>'  # tek_dil: yalnız Türkçe sayfa
        os.makedirs(os.path.dirname(_ky), exist_ok=True)
        open(_ky, "w", encoding="utf-8").write(f'<!DOCTYPE html>\n<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(b["ad"])} | İçinde Ne Var?</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{_hd}"><script>{_kisa_sayac("/" + b["kisa_adres"] + "/")}(function(){{var q=location.search.replace(/([?&])lang=/,"$1dil=");if(!/[?&]dil=/.test(q)&&!/^tr/i.test(navigator.language||""))q=(q?q+"&":"?")+"dil=en";setTimeout(function(){{location.replace("{_hd}"+q)}},150)}})()</script><meta http-equiv="refresh" content="1; url={_hd}"></head><body style="font:18px/1.5 system-ui,sans-serif;padding:24px;background:#F7F0E1;color:#2A2420"><p><a href="{_hd}">{E(b["ad"])}: sayfayı açın</a>{_en}</p></body></html>\n')
    b["kapak_w"] = resim(b.get("kapak"), "inv-" + b["slug"], 420)
    if b.get("gizli"): GIZLI_YOL.update({INV_ADRES + b["slug"] + "/", "/en/inside/" + b["slug"] + "/"}); continue
    if b.get("one_cikan"):  # öne çıkan giriş: liste sayfasında en üstte büyük kart
        _bw = resim("icinde-ne-var/muze-koridor-genis.png" if b["slug"] == "muze" else b.get("kapak"), "inv-" + b["slug"] + ("-koridor" if b["slug"] == "muze" else "-b"), 960)  # g158: kartta tek alet değil, müzenin kendisi
        _inv_one = (f'<a class="inv-one" href="{INV_ADRES}{b["slug"]}/">' + (f'<img src="{_bw}" alt="" width="960" height="504">' if _bw else "")
          + f'<span class="inv-one-m"><b>{E(b["ad"])}</b><span class="inv-one-a">{E(b["kisa"])}</span><span class="dugme">{E(b.get("etiket") or "Sayfayı açın")}</span></span></a>')
        continue
    _inv_k.append(f'<li class="kart inv"><a href="{INV_ADRES}{b["slug"]}/">' + (f'<img src="{b["kapak_w"]}" alt="" loading="lazy">' if b.get("kapak_w") else "")
      + f'<b>{E(b["ad"])}</b><span>{E(b["kisa"])}</span><span class="etk">{E(b.get("etiket") or "Sayfayı açın, kendiniz sökün")}</span></a>'
      + (f'<a class="inv-vid" href="https://www.youtube.com/shorts/{b["video"]}" rel="noopener">Videoyu YouTube\'da izleyin</a>' if b.get("video") else "") + '</li>')
# listenin kendisi (/icinde-ne-var/, menüde "Müze") aşağıda, vitrinler okunduktan sonra yazılır: MÜZE GİRİŞİ

# ---- Kayıp Aletler Müzesi: her vitrinin kendi sayfası (kurul v1, 13 Kas). bolumler.json, müze kaydı, "vitrinler" listesi.
# g155: müzenin İngilizce adresleri (İdiye 13 Ara 13:06 ve 19:58: ?lang=en bağlantısı X'te Türkçe kart çıkarıyordu). /en/museum/ ve /en/museum/<slug>/:
# içerik ?lang=en modunun aynısı (Türkçe sayfanın kopyası, dil baştan İngilizce), og/başlık/açıklama İngilizce, kendi paylaşım görseli (data/icinde-ne-var/en-og-muze*.png, 1200x630).
# Türkçe sayfa ile hreflang tr/en çifti; Türkçe sayfada ?lang=en (ya da ?dil=en) İngilizce adrese yönlenir (öbür sorgu korunur).
EN_MUZE = "/en/museum/"
EN_MUZE_SLUG = {"kaset": "cassette", "telefon": "phone", "ansiklopedi": "encyclopedia", "fare": "ball-mouse", "fotograf-filmi": "photo-film", "video-kaset": "video-tape", "modem": "modem", "gaz-lambasi": "kerosene-lamp", "daktilo": "typewriter", "televizyon": "television", "radyo": "radio", "ankesorlu-telefon": "payphone", "plakcalar": "record-player"}
EN_INV_SAYFA = {"disket-usb": "icinde-ne-var/en-og-inside.png", "puff": "icinde-ne-var/en-og-inside.png", "semaver-su-isiticisi": "icinde-ne-var/en-og-inside.png"}  # g155 2/2: /en/inside/<slug>/ gerçek İngilizce sayfa
def en_muze_adres(vs=None): return EN_MUZE + (EN_MUZE_SLUG[vs] + "/" if vs else "")
# ---- /en/inside/ (g137): İngilizce "What's Inside?" listesi. Kartlar bolumler.json'dan listelenen bölümlerle aynı (tarih kapısı aynı); metinler burada.
# Her kart Türkçe sayfaya ?lang=en ile gider (g142: müze de ?lang=en; g141 sonrası). Paylaşım adresi /en/inside/<slug>/: İngilizce og'lu, noindex, sayfaya yönlendiren küçük sayfa (kısa adres yöntemi).
EN_INV = [
 ("disket-usb", dict(ad="Floppy & USB", soru="How many parts are inside a floppy disk?", kisa="Take a 3.5-inch floppy disk and a USB stick apart in 3D and tap the parts.", etk="Open it and take it apart", dil=True,
   og_baslik="How many parts are inside a floppy disk? | What’s Inside?", og_aciklama="Take a 3.5-inch floppy disk and a USB stick apart on screen, part by part. Free, in your browser.")),
 ("puff", dict(ad="Disposable vape", soru="What’s inside a disposable vape?", kisa="Take a representative model of a disposable e-cigarette apart on screen and tap the parts.", etk="Open it and take it apart", dil=True,
   og_baslik="What’s inside a disposable vape? | What’s Inside?", og_aciklama="Take it apart on screen: a disposable e-cigarette, part by part. Not water vapor.")),
 ("semaver-su-isiticisi", dict(ad="Samovar & kettle", soru="How does a kettle switch itself off when the water boils?", kisa="Take a samovar and an electric kettle apart in 3D. Press Boil and watch the disc snap.", etk="Open it and take it apart", dil=True,
   og_baslik="How does a kettle switch itself off when the water boils? | What’s Inside?", og_aciklama="Take a coal samovar and a cordless kettle apart on screen. Press Boil and watch the bimetal disc click.")),
 ("muze", dict(ad="Museum of Lost Tools", soru="A cassette, a rotary phone, a ball mouse: open each one up.", kisa="Display cases: cassette, rotary phone, encyclopedia, ball mouse, photo film, video tape, dial-up modem, kerosene lamp, typewriter, television, radio, payphone, record player. Open each one up and compare it with today.", etk="Enter the museum", dil=True,
   og_baslik="Why is there a pencil next to this cassette? | Museum of Lost Tools", og_aciklama="Open up the cassette, wind the tape with a pencil, and compare old with new.")),
]
# g150: /en/inside/ kartlarında Türkçe yazılı kapak görünmez (kural g148); İngilizce ya da yazısız 1200x675 görseller. Müze vitrin kartları sonra buraya eklenir.
EN_INV_GORSEL = {"disket-usb": "icinde-ne-var/en-disket-usb.png", "puff": "icinde-ne-var/en-puff.png", "semaver-su-isiticisi": "icinde-ne-var/en-semaver-su-isiticisi.png", "muze": "icinde-ne-var/muze-koridor-en.png"}
# g150: müze vitrin kartları (/en/inside/ "Museum display cases"). Yalnız yayındaki vitrin çıkar; görsel yazısız kırpım; İngilizce videosu (vitrin "video_en") varsa bağlantı.
EN_INV_MUZE_VITRIN = [
 ("kaset", "Cassette", "Why is there a pencil next to this cassette?", "icinde-ne-var/en-vitrin-kaset.png"),
 ("telefon", "Rotary phone", "How long did it take to call someone you love?", "icinde-ne-var/en-vitrin-telefon.png"),
 ("ansiklopedi", "Encyclopedia", "How long did it take to find the answer to a question before Google?", "icinde-ne-var/en-vitrin-ansiklopedi.png"),
 ("fare", "Ball mouse", "How many times did you take a ball mouse apart before it worked?", "icinde-ne-var/en-vitrin-fare.png"),
 ("fotograf-filmi", "Photo film", "How long did holiday photos take?", "icinde-ne-var/en-vitrin-fotograf-filmi.png"),  # g151
 ("video-kaset", "Video tape", "How many days would you wait for a new movie?", "icinde-ne-var/en-vitrin-video-kaset.png"),  # g167
 ("modem", "Dial-up modem", "Why did no one at home pick up the phone while you were going online?", "icinde-ne-var/en-vitrin-modem.png"),  # g171
 ("gaz-lambasi", "Kerosene lamp", "Why did oil lamp glass turn black?", "icinde-ne-var/en-vitrin-gaz-lambasi.png"),  # g180
 ("daktilo", "Typewriter", "How long would one wrong letter cost you?", "icinde-ne-var/en-vitrin-daktilo.png"),  # vitrin 09
 ("televizyon", "Television", "Who climbed on your roof to fix the picture?", "icinde-ne-var/en-vitrin-televizyon.png"),  # vitrin 10
 ("radyo", "Radio", "Which show had to end before you left home?", "icinde-ne-var/en-vitrin-radyo.png"),  # vitrin 11
 ("ankesorlu-telefon", "Payphone", "Where were you cut off when the token ran out?", "icinde-ne-var/en-vitrin-ankesorlu-telefon.png"),  # vitrin 12
 ("plakcalar", "Record player", "Which record always got stuck at your place?", "icinde-ne-var/en-vitrin-plakcalar.png"),  # vitrin 13
]
_EN_INV_OG = "/img/paylas-vapur-fener-en.png"  # mevcut İngilizce paylaşım görseli; yeni görsel yok
_en_in_li = ""; _en_in_ld = []; _en_in_kapi = ""
for _slug, _d in EN_INV:
    _b = _EN_INV_B.get(_slug)
    if not _b: continue
    _hd = INV_ADRES + _slug + "/" + ("?lang=en" if _d["dil"] else "")
    if _slug == "muze": _hd = en_muze_adres()  # g155
    if _slug in EN_INV_SAYFA: _hd = "/en/inside/" + _slug + "/"  # g155: İngilizce sayfa (yönlendirme değil)
    _gw = resim(EN_INV_GORSEL.get(_slug), "en-inv-" + _slug, 420)
    if not _gw: _gw = _b.get("kapak_w") if _slug not in EN_INV_GORSEL else None  # görsel yoksa Türkçe kapağa düşme
    _vl = ""  # videosu olan karta düz bağlantı (g150)
    if _b.get("video_en"): _vl = f'<a class="inv-vid" href="https://www.youtube.com/shorts/{E(_b["video_en"])}" rel="noopener">Watch the video</a>'
    elif _b.get("video"): _vl = f'<a class="inv-vid" href="https://www.youtube.com/shorts/{E(_b["video"])}" rel="noopener">Watch the video (in Turkish)</a>'  # g151: İngilizce YouTube yoksa Türkçe video, etiketli (Semaver)
    elif _b.get("x_en"): _vl = f'<a class="inv-vid" href="{E(_b["x_en"])}" rel="noopener">Watch on X</a>'
    if _b.get("gizli"): pass  # g206: kart ve şema kaydı yok, sayfanın kendi adresi aşağıda yine yazılır
    else:
        if _slug == "muze":  # g206: müze kartı değil, üstteki kapı
            _en_in_kapi = (f'<a class="inv-one" href="{E(_hd)}"><img src="{resim(EN_INV_GORSEL[_slug], "en-inv-muze-kapi", 960)}" alt="" width="960" height="540">'
              f'<span class="inv-one-m"><b>{E(_d["ad"])}</b><span class="inv-one-a">{E(_d["kisa"])}</span><span class="dugme">{E(_d["etk"])}</span></span></a>')
        else:
            _en_in_li += (f'<li class="kart inv"><a href="{E(_hd)}">' + (f'<img src="{_gw}" alt="" loading="lazy">' if _gw else "")
              + f'<b>{E(_d["ad"])}</b><span>{E(_d["soru"])}</span><span class="etk">{E(_d["etk"])}</span></a>' + _vl + '</li>')
        _en_in_ld.append({"@type":"CreativeWork","name":_d["ad"],"description":_d["kisa"],"url":SITE+"/en/inside/"+_slug+"/","inLanguage":"en" if _d["dil"] else "tr"})
    _sy = "/en/inside/" + _slug + "/"
    _yedef = INV_ADRES + _slug + "/" + ("?lang=en" if _d["dil"] else "")
    if _slug == "muze": _yedef = en_muze_adres()  # g155
    os.makedirs(os.path.join(OUT, "en", "inside", _slug), exist_ok=True)
    open(os.path.join(OUT, "en", "inside", _slug, "index.html"), "w", encoding="utf-8").write(
      f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(_d["og_baslik"])}</title><meta name="description" content="{E(_d["og_aciklama"])}"><meta name="robots" content="noindex">'
      f'<link rel="canonical" href="{SITE}{INV_ADRES}{_slug}/"><meta property="og:type" content="website"><meta property="og:title" content="{E(_d["og_baslik"])}"><meta property="og:description" content="{E(_d["og_aciklama"])}">'
      f'<meta property="og:url" content="{SITE}{_sy}"><meta property="og:image" content="{SITE}{_EN_INV_OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="Herkese Eğitim"><meta property="og:locale" content="en_US">'
      f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(_d["og_baslik"])}"><meta name="twitter:description" content="{E(_d["og_aciklama"])}"><meta name="twitter:image" content="{SITE}{_EN_INV_OG}">'
      f'<meta http-equiv="refresh" content="1; url={E(_yedef)}"><script>setTimeout(function(){{location.replace("{_yedef}")}},150)</script></head>'
      f'<body style="font:18px/1.5 system-ui,sans-serif;padding:24px;background:#F7F0E1;color:#2A2420"><p><a href="{E(_yedef)}">{E(_d["ad"])}: open the page</a></p></body></html>\n')
# /en/inside/ sayfası da aşağıda, MÜZE GİRİŞİ bölümünde yazılır
# ---- g206 (KARAR #329/#331): müze girişinde numarasız iki kart (Disket, Semaver). Sahne tam ekran olduğundan kartlar altında; geniş ekranda sahne kart şeridi kadar kısalır.
_IKI_CSS = ("<style>.hev-iki{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;box-sizing:border-box;padding:10px 14px;background:#10151d}"
  ".hev-iki a{display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-rows:auto auto;column-gap:12px;align-content:center;align-items:center;padding:8px;border-radius:10px;background:#1b222e;border:1px solid rgba(245,230,200,.2);color:#f5e6c8;text-decoration:none;font-family:Inter,system-ui,sans-serif}"
  ".hev-iki a:hover{border-color:#e8a35a}.hev-iki a:focus-visible{outline:3px solid #e8a35a;outline-offset:2px}.hev-iki img{grid-row:1/span 2;width:112px;height:63px;object-fit:cover;border-radius:6px;display:block}"
  ".hev-iki b{font-size:15px;line-height:1.25;align-self:end}.hev-iki span{font-size:13px;line-height:1.3;color:#d9cbb0;align-self:start}"
  "@media (max-width:620px){.hev-iki{gap:8px;padding:8px}.hev-iki a{grid-template-columns:minmax(0,1fr);grid-template-rows:auto;row-gap:4px;align-content:start}.hev-iki img{grid-row:auto;width:100%;height:auto;aspect-ratio:16/9}.hev-iki b{font-size:14px}.hev-iki span{font-size:12.5px}}"
  "@media (min-width:821px) and (min-height:700px){#root{height:calc(100% - 101px)}#root .world{height:100%}}</style>")
def _iki_kart(l, etiket):
    return (f'<!--hev-iki--><nav class="hev-iki" aria-label="{etiket}">' + "".join(
      f'<a href="{h}"><img src="{g}" alt="" width="320" height="180" loading="lazy"><b>{E(ad)}</b><span>{E(ne)}</span></a>' for h, g, ad, ne in l) + '</nav><!--/hev-iki-->')
_IKI_SLUG = ("disket-usb", "semaver-su-isiticisi")
_EN_IKI = ""
if "muze" in _EN_INV_B:
    _by = {b["slug"]: b for b in INV}
    _IKI_TR = _iki_kart([(INV_ADRES + k + "/", resim(_by[k]["kapak"], "iki-" + k, 320), _by[k]["ad"], _by[k]["soru"]) for k in _IKI_SLUG], "Disket ve semaver")
    _end = dict(EN_INV)
    _EN_IKI = _iki_kart([("/en/inside/" + k + "/", resim(EN_INV_GORSEL[k], "iki-en-" + k, 320), _end[k]["ad"], _end[k]["soru"]) for k in _IKI_SLUG], "Floppy disk and samovar")
    _mf = os.path.join(OUT, INV_ADRES.strip("/"), "muze", "index.html"); _ms = open(_mf, encoding="utf-8").read()
    _a, _b_, _c = _ms.rpartition("</body>"); assert _b_ and _ms.count("</head>") >= 1
    _ms = _a + _IKI_TR + _b_ + _c
    open(_mf, "w", encoding="utf-8").write(_ms.replace("</head>", _IKI_CSS + "</head>", 1))

# /icinde-ne-var/muze/<vitrin>/ kendi kanonik adresi, og'si ve anıyla açılan başlığıyla; metin HTML'de durur (JavaScript'e bağlı değil).
# "yayinda": false olan vitrin üretilmez. Yerel önizleme: VITRIN_TASLAK=telefon python build.py (Merkez yayına alırken bayrağı true yapar).
# "sayfa" verilmişse vitrin müzenin kendi dosyasıyla açılır (etkileşim oradan), verilmemişse yalnız metinli etiket sayfası çıkar.
# "muzede": true olunca etiket sayfasında "Müzeye girin" düğmesi çıkar (vitrin müze dosyasına girmeden kaset vitrinine götürmesin).
MUZE_ADRES = INV_ADRES + "muze/"
_VT_TASLAK = set(filter(None, os.environ.get("VITRIN_TASLAK", "").split(",")))
_muze = next((b for b in INV if b.get("slug") == "muze" and (b.get("tarih") or "9") <= BUGUN.isoformat()), None)
VITRINLER = []
for _v in (_muze or {}).get("vitrinler") or []:
    assert re.fullmatch(r"[a-z0-9-]{3,30}", _v["slug"]), "Müze: kötü vitrin slug"
    assert not _v.get("video") or re.fullmatch(r"[A-Za-z0-9_-]{11}", _v["video"]), "Müze: kötü video kimliği"
    if _v.get("yayinda") or _v["slug"] in _VT_TASLAK: VITRINLER.append(_v)
def vitrin_sayfa(v): return MUZE_ADRES + v["slug"] + "/"
MESGUL = [v for v in _mesgul_vitrinler(_muze) if v["slug"] not in _VT_TASLAK]  # vitrin sayfası üretilmez, ana sayfa bandında "Hat meşgul" kartı
for _v in MESGUL: _v["kapak_w"] = resim(_v.get("kapak"), "vitrin-" + _v["slug"], 640)
# ---- MÜZE GİRİŞİ (/icinde-ne-var/ ve /en/inside/, adresler aynı): menüdeki Müze buraya açılır. İlk rafta bütün vitrinler, ikinci rafta İçinde Ne Var? sayfaları, sonra müzenin yan odaları (İdiye 30 Ara: "içinde ne var tamamen müzeye", "vitrinleri göremedim")
def _mz_resim(ad):  # hamur çizimler: yolculuk/img/mz-*.webp
    from PIL import Image as _I
    f = os.path.join(KOK, "yolculuk", "img", "mz-" + ad + ".webp")
    if not os.path.exists(f): return ""
    w, h = _I.open(f).size
    return f'<img src="/yolculuk/img/mz-{ad}.webp" alt="" width="{w}" height="{h}">'
def _mz_li(adres, ad, soru, resim_, vid, vid_soz, vid_ad):
    v = f'<a class="mz-vd" href="https://www.youtube.com/shorts/{vid}" rel="noopener" aria-label="{E(vid_ad)}">{vid_soz}</a>' if vid else ""
    return f'<li><a href="{adres}"><span class="mz-r">{resim_}</span><b>{E(ad)}</b></a><p>{E(soru)}</p>{v}</li>'
def _mz_oda(adres, img, ad, soz, et, alt=""): return f'<li class="kart"><a href="{adres}"><img src="{img}" alt="{alt}" loading="lazy" width="640" height="460"><b>{E(ad)}</b><span>{E(soz)}</span><span class="etk">{E(et)}</span></a></li>'
_mz_k = {"disket-usb": "disket-usb", "semaver-su-isiticisi": "semaver"}
_MZ_TR = "Bir zamanlar her evde olan aletler. Vitrine girin, içini açın, bugünküyle karşılaştırın."
_MZ_EN = "Tools every home once had. Step up to a case, open it up and compare it with today."
if _muze and VITRINLER:
    _ic = [b for b in INV if b["slug"] in _mz_k and (b.get("tarih") or "9") <= BUGUN.isoformat() and not b.get("gizli")]
    _r1 = "".join(_mz_li(vitrin_sayfa(v), v["ad"], v["baslik"], _mz_resim(v["slug"]), v.get("video"), "Videosu", f'{v["ad"]}: videosunu izleyin') for v in VITRINLER)
    _r2 = "".join(_mz_li(INV_ADRES + b["slug"] + "/", b["ad"], b["soru"], _mz_resim(_mz_k[b["slug"]]), b.get("video"), "Videosu", f'{b["ad"]}: videosunu izleyin') for b in _ic)
    _r3 = (_mz_oda("/2050/", _V50, "2050 Vitrini", "Bugünün eşyaları 2050’de kehribar içinde bulunmuş. Rehber ne işe yaradıklarını tahmin ediyor.", "2050’ye girin")
      + _mz_oda("/oyna/ertelenenler/", "/img/ertelenenler-bant-tr.webp", "Ertelenenler Müzesi", "Ertelediğiniz işi yazın, komik etiketiyle vitrine girsin. Yapınca eser kaçar.", "Vitrine koyun")
      + _mz_oda("/oyna/esyasi-gitti/", _ES_BT, "Eşyası gitti, sözü kaldı", "Sıradan bir mesajda yedi müze eşyası saklı. Hangisini bulursunuz?", "Oynayın")
      + _mz_oda("/oyna/cekmece/", _CE_KP, "Çekmece seni tanıyor", "Yedi eşya çıkar, eline bakar, yaşını tahmin eder", "Oynayın", _CE_ALT))
    _ld = [{"@type": "CreativeWork", "name": v["ad"], "url": SITE + vitrin_sayfa(v)} for v in VITRINLER] + [{"@type": "CreativeWork", "name": b["ad"], "description": b["kisa"], "url": SITE + INV_ADRES + b["slug"] + "/"} for b in _ic]
    yaz(INV_ADRES, sayfa("Müze: bütün vitrinler | Herkese Eğitim", _MZ_TR, INV_ADRES,
      f'''<div class="liste-bas"><div class="makale"><h1>Müze</h1><p>{_MZ_TR}</p></div></div>
<section class="mz" aria-labelledby="vitrinler"><h2 id="vitrinler" class="gizli">Vitrinler</h2><ul class="mz-l">{_r1}</ul>
<p class="mz-git"><a class="dugme" href="{MUZE_ADRES}">Müzenin koridorunda gezin</a><a href="{MUZE_ADRES}?defter=1">Örtünün altında ne var?</a><span>Sizce hangi alet girmeli? Müzenin defterine yazın.</span></p>
<p class="mz-kus"><img src="/yolculuk/img/my-finch.webp" alt="" width="44" height="44" loading="lazy"><span><b>Gece Kuşu:</b> Gece açığız. Feneri ben tutarım.</span></p></section>
<section class="mz mz-ic" aria-labelledby="icinde"><h2 id="icinde">İçinde Ne Var?</h2><p>Gündelik aletleri 3B olarak açıyoruz. Parçaları ekranda kendiniz ayırın; kurulum yok.</p><ul class="mz-l">{_r2}</ul></section>
<section class="mz" aria-labelledby="odalar"><h2 id="odalar">Müzenin öbür odaları</h2><ul class="kartlar">{_r3}</ul></section>''',
      [{"@context":"https://schema.org","@type":"CollectionPage","name":"Müze","url":SITE+INV_ADRES,"description":_MZ_TR,"hasPart":_ld}], " / Müze", og="/img/paylas-icinde-ne-var.png", alt=[("tr", INV_ADRES), ("en", "/en/inside/")]))
    _ev = {x[0]: x for x in EN_INV_MUZE_VITRIN}; _ed = dict(EN_INV)
    def _evid(b): return (b.get("video_en"), "Video") if b.get("video_en") else (b.get("video"), "Video (in Turkish)")
    _e1 = "".join(_mz_li(en_muze_adres(v["slug"]), _ev[v["slug"]][1], _ev[v["slug"]][2], _mz_resim(v["slug"]), *_evid(v), f'{_ev[v["slug"]][1]}: watch the video') for v in VITRINLER if v["slug"] in _ev)
    _e2 = "".join(_mz_li("/en/inside/" + b["slug"] + "/", _ed[b["slug"]]["ad"], _ed[b["slug"]]["soru"], _mz_resim(_mz_k[b["slug"]]), *_evid(b), f'{_ed[b["slug"]]["ad"]}: watch the video') for b in _ic)
    _e3 = (_mz_oda("/en/2050/", _V50, "The 2050 Case", "Today’s things, found in amber in 2050. The guide guesses what they were for.", "Enter 2050")
      + _mz_oda("/en/play/museum-of-later/", "/img/ertelenenler-bant-en.webp", "The Museum of Later", "Write down what you keep putting off. It goes on display with a funny label, and runs away once you do it.", "Put it on display")
      + _mz_oda("/en/play/the-word-stayed/", _ES_BE, "The object is gone. The word stayed.", "Seven museum pieces are hiding in one ordinary text message. Which ones can you find?", "Play")
      + _mz_oda("/en/play/the-drawer/", _CE_KP_EN, "The drawer knows you", "Seven things come out, it watches your hands, it guesses your age", "Play", _CE_ALT_EN))
    yaz("/en/inside/", bas("Museum: all display cases | Herkese Eğitim", _MZ_EN, "/en/inside/",
      sema=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Museum","description":_MZ_EN,"inLanguage":"en","url":SITE+"/en/inside/","hasPart":_en_in_ld}],
      og=_EN_INV_OG, dil="en", alt=[("en","/en/inside/"),("tr",INV_ADRES)], og_baslik="The museum: everyday tools, opened up", og_aciklama=_MZ_EN) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w">
{_en_yol(("Museum", None))}
<section class="en-pbas"><h1>Museum</h1>
<p>{E(_MZ_EN)}</p></section>
<section class="mz" aria-labelledby="cases"><h2 id="cases" class="gizli">Display cases</h2><ul class="mz-l">{_e1}</ul>
<p class="mz-git"><a class="dugme" href="{EN_MUZE}">Walk the museum corridor</a></p></section>
<section class="mz mz-ic" aria-labelledby="inside"><h2 id="inside">What’s Inside?</h2><p>Everyday objects, taken apart in 3D in your browser. Tap a part to see what it does. No install, no account.</p><ul class="mz-l">{_e2}</ul></section>
<section class="mz" aria-labelledby="rooms"><h2 id="rooms">More rooms in the museum</h2><ul class="kartlar">{_e3}</ul></section>
</div></main>{_EN_ALT}""")
_VT_CSS = ('<style>.vt-etiket{box-sizing:border-box;max-width:760px;margin:0 auto;padding:40px 16px 56px;color:#f5e6c8;font:18px/1.6 "Inter",system-ui,sans-serif}'
  '.vt-wrap{background:#10151d;border-top:1px solid rgba(232,163,90,.35)}'
  '.vt-etiket .vt-k{margin:0 0 10px;font:600 13px/1.4 "Inter",system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#e8a35a}'
  '.vt-etiket h1{margin:0 0 18px;font:600 clamp(28px,5vw,42px)/1.15 "Fraunces",Georgia,serif;color:#fff3d6}'
  '.vt-etiket p{margin:0 0 14px}.vt-etiket .vt-ani{font-family:"Fraunces",Georgia,serif;font-size:20px;color:#fff3d6}'
  '.vt-etiket .vt-l{display:flex;flex-wrap:wrap;gap:10px 18px;margin-top:22px;font-size:16px}'
  '.vt-etiket a{color:#ffcb80;text-underline-offset:3px}.vt-etiket a:focus-visible{outline:3px solid #ffcb80;outline-offset:3px;border-radius:6px}'
  '.vt-etiket .vt-l a{display:inline-flex;align-items:center;min-height:44px}'
  'html:not([lang="en"]) .vt-etiket .vt-en,html[lang="en"] .vt-etiket .vt-tr{display:none}'  # g150
  '.vt-etiket .vt-gir{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:#e8a35a;color:#231b1b;font-weight:650;text-decoration:none}'
  '</style>')
def _vt_etiket(v, muzede):
    k = f'Kayıp Aletler Müzesi · Vitrin {v["no"]:02d} · {v["ad"]}' + (f' · {v["donem"]}' if v.get("donem") else "")
    l = ([f'<a class="vt-gir" href="{MUZE_ADRES}">Müzeye girin</a>'] if (not muzede and v.get("muzede")) else [])  # vitrin müzeye girmeden düğme çıkmaz
    if v.get("video") and v.get("video_en"):  # g150: İngilizce modda (html lang=en) İngilizce video bağlantısı görünür, Türkçesi gizlenir; Türkçe modda tersi
        l.append(yy_sar(f'<a class="vt-tr" href="https://www.youtube.com/shorts/{v["video"]}" rel="noopener">Kısa videoyu YouTube\'da izleyin</a>', v.get("video_yayin"), "Kısa video", "vt-tr") + f'<a class="vt-en" lang="en" href="https://www.youtube.com/shorts/{v["video_en"]}" rel="noopener">Watch the short video on YouTube</a>')
    elif v.get("video"): l.append(yy_sar(f'<a href="https://www.youtube.com/shorts/{v["video"]}" rel="noopener">Kısa videoyu YouTube\'da izleyin</a>', v.get("video_yayin"), "Kısa video"))
    l += [f'<a href="{MUZE_ADRES}">Müzenin girişi</a>' if muzede else "", f'<a href="{INV_ADRES}">Müze: bütün vitrinler</a>']
    return (f'<div class="vt-wrap"><section class="vt-etiket" aria-labelledby="vt-b"><p class="vt-k">{E(k)}</p><h1 id="vt-b">{E(v["baslik"])}</h1>'
      + "".join(f'<p class="vt-ani">{E(p)}</p>' for p in v.get("ani") or []) + "".join(f'<p>{E(p)}</p>' for p in v.get("metin") or [])
      + f'<p class="vt-l">{"".join(x for x in l if x)}</p></section></div>')
def _vt_etiket_en(v):  # g151: metinli etiket sayfasının İngilizce bloğu (vitrin "en" alanı)
    e = v["en"]; k = f'Museum of Lost Tools · Case {v["no"]:02d} · {e["ad"]}' + (f' · {e["donem"]}' if e.get("donem") else "")
    l = ([f'<a class="vt-gir" href="{MUZE_ADRES}?lang=en">Enter the museum</a>'] if v.get("muzede") else [])
    if v.get("video_en"): l.append(f'<a href="https://www.youtube.com/shorts/{v["video_en"]}" rel="noopener">Watch the short video on YouTube</a>')
    elif v.get("video") and not v.get("video_yayin"): l.append(f'<a href="https://www.youtube.com/shorts/{v["video"]}" rel="noopener">Watch the short video on YouTube (in Turkish)</a>')  # g154: saati gelmemiş Türkçe video İngilizce blokta yok
    l.append('<a href="/en/inside/">Museum: all display cases</a>')
    return (f'<div class="vt-wrap vt-enb" lang="en" style="border:0"><section class="vt-etiket" aria-labelledby="vt-b-en"><p class="vt-k">{E(k)}</p><h1 id="vt-b-en">{E(e["baslik"])}</h1>'
      + "".join(f'<p class="vt-ani">{E(p)}</p>' for p in e.get("ani") or []) + "".join(f'<p>{E(p)}</p>' for p in e.get("metin") or [])
      + f'<p class="vt-l">{"".join(l)}</p></section></div>')
for v in VITRINLER:
    _y = vitrin_sayfa(v); _t = f'{v["baslik"]} | Kayıp Aletler Müzesi · {v["ad"]}'
    _ok = Image.open(os.path.join(KOK, "data", v["og_kapak"])).convert("RGB"); assert _ok.size == (1200, 630), "Müze: vitrin og kapağı 1200x630 olmalı"
    _ok.save(os.path.join(OUT, "img", f"paylas-muze-{v['slug']}.jpg"), quality=86, optimize=True, progressive=True)
    v["og_gorsel"] = f"/img/paylas-muze-{v['slug']}.jpg"
    v["kapak_w"] = resim(v.get("kapak"), "vitrin-" + v["slug"], 640)
    _meta = (f'<link rel="canonical" href="{SITE}{_y}">' + _inv_meta(dict(slug="muze/" + v["slug"], ad=v["ad"], soru=v["baslik"], og_baslik=v["og_baslik"], og_aciklama=v["og_aciklama"], og_gorsel=v["og_gorsel"]))
      + '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"WebPage","name":v["baslik"],"description":v["aciklama"],"url":SITE+_y,"inLanguage":"tr",
          "isPartOf":{"@type":"CollectionPage","name":"Kayıp Aletler Müzesi","url":SITE+MUZE_ADRES},"publisher":{"@id":SITE+"/#kurum"}}, ensure_ascii=False).replace("</","<\\/") + '</script>' + _VT_CSS)
    if v.get("sayfa"):  # müzenin kendi dosyası: vitrin sahnesi, kuş, defter aynı; üstüne bu vitrinin başlığı, açıklaması ve düz metni
        h = _muze_d(open(os.path.join(KOK, "data", v["sayfa"]), encoding="utf-8").read())
        assert h.count("<title>") == 1 and h.count('<main id="root"></main>') == 1 and h.count('<html lang="tr">') == 1, "Müze: vitrin sayfası beklenen biçimde değil"
        h = re.sub(r"<title>.*?</title>", f"<title>{E(_t)}</title>", h, count=1)
        h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(_aciklama_kisa(v["aciklama"]))}">', h, count=1)
        h = h.replace('<html lang="tr">', f'<html lang="tr" data-ilk="{v["slug"]}">', 1)
        if v.get("video_en") and "/*hev-ev*/var EV={" in h and not re.search(r'/\*hev-ev\*/var EV=\{[^}]*"' + v["slug"] + '":', h):  # g179: dosyadaki İngilizce video eşlemesinde bu vitrin yoksa veriden eklenir
            h = h.replace("/*hev-ev*/var EV={", "/*hev-ev*/var EV={" + json.dumps(v["slug"]) + ":" + json.dumps(v["video_en"]) + ",", 1)
        h = h.replace('<main id="root"></main>', '<main id="root"></main>' + _vt_etiket(v, True), 1)
        if v.get("video"): h = h.replace("</body>", _inv_video(v) + "\n</body>", 1)
        if _muze.get("ek"): h = h.replace("</body>", _muze_ek(_muze) + "\n</body>", 1)
        assert 'property="og:' not in h.split("</head>")[0], "Müze: head"
        h = h.replace("</head>", _meta + "</head>", 1)
    else:  # vitrin dosyası henüz yok: yalnız metinli etiket sayfası
        h = (f'<!doctype html>\n<html lang="tr" data-ilk="{v["slug"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(_t)}</title>'
          f'<meta name="description" content="{E(_aciklama_kisa(v["aciklama"]))}"><meta name="theme-color" content="#10151d">{_meta}<style>'
          '@font-face{font-family:BG;src:url(/fonts/bg-ext.woff2) format("woff2");font-weight:200 800;font-display:swap;unicode-range:U+0100-02AF,U+1E00-1EFF}'
          '@font-face{font-family:BG;src:url(/fonts/bg.woff2) format("woff2");font-weight:200 800;font-display:swap;unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2190-21FF}'
          'html,body{margin:0;background:#10151d}.vt-etiket,.vt-etiket .vt-k,.vt-etiket h1,.vt-etiket .vt-ani{font-family:BG,system-ui,sans-serif}.vt-etiket h1{font-weight:800;letter-spacing:-.02em}'
          '.vt-ust{max-width:760px;margin:0 auto;padding:12px 16px 0}.vt-ust a{display:inline-flex;align-items:center;min-height:44px;color:#f5e6c8;font:600 15px/1 BG,system-ui,sans-serif;text-decoration:none}.vt-ust a:hover{text-decoration:underline}'
          '.vt-ust a:focus-visible{outline:3px solid #ffcb80;outline-offset:3px;border-radius:6px}</style></head><body>'
          f'<p class="vt-ust"><a href="{INV_ADRES}">← Müze: bütün vitrinler</a></p>'  # görsel yok: vitrin 02'nin kendi karesi gelince eklenir
          + (_vt_etiket(v, False).replace('class="vt-wrap"', 'class="vt-wrap" style="border:0"') if not v.get("en") else _vt_etiket(v, False).replace('class="vt-wrap"', 'class="vt-wrap vt-trb" style="border:0"') + _vt_etiket_en(v)) + '</body></html>\n')
        if v.get("en"):  # g151: ?lang=en ya da ?dil=en ile İngilizce mod (html lang=en; Türkçe blok gizli, İngilizce blok görünür)
            h = h.replace('<p class="vt-ust"><a href="' + INV_ADRES + '">← Müze: bütün vitrinler</a></p>', '<p class="vt-ust vt-trb"><a href="' + INV_ADRES + '">← Müze: bütün vitrinler</a></p><p class="vt-ust vt-enb" lang="en"><a href="/en/inside/">← Museum: all display cases</a></p>'
              + (f'<p class="vt-ust"><img src="{v["kapak_w"]}" alt="" width="640" height="464" style="display:block;width:100%;height:auto;border-radius:12px;margin-top:8px"></p>' if v.get("kapak_w") else ""), 1)
            h = h.replace("</style></head>", 'html[lang="en"] .vt-trb,html:not([lang="en"]) .vt-enb{display:none}</style>'
              + '<script>/* g151: ?lang=en ya da ?dil=en */(function(){var q={};location.search.replace(/[?&](?:lang|dil)=([^&#]*)/g,function(_,x){q.lang=x});if(q.lang==="en"){document.documentElement.lang="en";document.title='
              + json.dumps(v["en"]["baslik"] + " | Museum of Lost Tools · " + v["en"]["ad"], ensure_ascii=False).replace("</", "<\\/") + '}})()</script></head>', 1)
    yaz(_y, h)
    if v.get("kisa_adres"):  # kısa adres: /muze/<kisa>/ -> vitrin sayfası; noindex, site haritasına girmez, sorgu korunur
        assert re.fullmatch(r"[a-z0-9-]{3,30}", v["kisa_adres"]), "Müze: kötü kısa adres"
        _ky = os.path.join(OUT, (_muze.get("kisa_adres") or "muze"), v["kisa_adres"], "index.html"); assert not os.path.exists(_ky), "Müze: kısa adres dolu"
        os.makedirs(os.path.dirname(_ky), exist_ok=True)
        open(_ky, "w", encoding="utf-8").write(f'<!DOCTYPE html>\n<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(_t)}</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{_y}"><script>{_kisa_sayac("/" + (_muze.get("kisa_adres") or "muze") + "/" + v["kisa_adres"] + "/")}setTimeout(function(){{location.replace("{_y}"+location.search+location.hash)}},150)</script><meta http-equiv="refresh" content="1; url={_y}"></head><body style="font:18px/1.5 system-ui,sans-serif;padding:24px;background:#10151d;color:#f5e6c8"><p><a style="color:#ffcb80" href="{_y}">{E(v["baslik"])} Vitrini açın</a></p></body></html>\n')

# g140: İngilizce ek sayfalar (araçlar, gizlilik, Are You Sure?, Dış Kontrol)
exec(open(os.path.join(KOK, "src", "en_ekler.py"), encoding="utf-8").read())
# ---- g155: müzenin İngilizce adresleri. Türkçe çıktı sayfası okunur; kopyası İngilizce baş bilgiyle /en/museum/... adresine yazılır.
# Müze dosyalarında (hev-en) dil denetimi kalkar (sayfa hep İngilizce), iç bağlantılar İngilizce adreslere gider; etiket sayfasında html lang="en".
_EN_MUZE_Y = {INV_ADRES + "muze/": en_muze_adres()}
_EN_MUZE_Y.update({INV_ADRES + "muze/" + _v["slug"] + "/": en_muze_adres(_v["slug"]) for _v in VITRINLER if _v["slug"] in EN_MUZE_SLUG})
_EN_MUZE_BILGI = {  # adres: (İngilizce başlık, og başlığı, açıklama, paylaşım görseli, vitrin adı)
  "": ("Museum of Lost Tools", "Museum of Lost Tools", "The cassette, the dial phone, the kerosene lamp. Take them apart, see how they worked and compare them with today.", "icinde-ne-var/en-og-muze.png", None),
  "kaset": ("Why is there a pencil next to this cassette? | Museum of Lost Tools · Cassette", "Why is there a pencil next to this cassette? · Museum of Lost Tools", None, "icinde-ne-var/en-og-muze-cassette.png", "Cassette"),
  "telefon": ("How long did it take to call someone you love? | Museum of Lost Tools · Rotary phone", "How long did it take to call someone you love? · Museum of Lost Tools", None, "icinde-ne-var/en-og-muze-phone.png", "Rotary phone"),
  "ansiklopedi": ("How long did it take to find the answer to a question before Google? | Museum of Lost Tools · Encyclopedia", "How long did it take to find the answer to a question before Google? · Museum of Lost Tools", None, "icinde-ne-var/en-og-muze-encyclopedia.png", "Encyclopedia"),
  "fare": ("How many times did you take a ball mouse apart before it worked? | Museum of Lost Tools · Ball mouse", "How many times did you take a ball mouse apart before it worked? · Museum of Lost Tools", None, "icinde-ne-var/en-og-muze-ball-mouse.png", "Ball mouse"),
  "fotograf-filmi": ("How long did holiday photos take? | Museum of Lost Tools · Photo film", "How long did holiday photos take? · Museum of Lost Tools",
    "Photo film display case: the last shot, the film wound back, the “Come Thursday” ticket and the envelope opened in the shop.", "icinde-ne-var/en-og-muze-photo-film.png", "Photo film"),
  "video-kaset": ("How many days would you wait for a new movie? | Museum of Lost Tools · Video tape", "How many days would you wait for a new movie? · Museum of Lost Tools",
    "Video tape display case: the empty box on the shelf, the waiting list, “Still not back?” and the rewinder.", "icinde-ne-var/en-og-muze-video-tape.png", "Video tape"),  # g167
  "modem": ("Why did no one at home pick up the phone while you were going online? | Museum of Lost Tools · Dial-up modem", "Why did no one at home pick up the phone while you were going online? · Museum of Lost Tools",
    "Dial-up modem display case: plug in the cable, connect, hear the phone picked up in the next room, then a router on the same desk.", "icinde-ne-var/en-og-muze-modem.png", "Dial-up modem"),  # g171
  "gaz-lambasi": ("Why did oil lamp glass turn black? | Museum of Lost Tools · Kerosene lamp", "Why did oil lamp glass turn black? · Museum of Lost Tools",
    "Kerosene lamp display case: the wick knob turns, the flame grows and the glass goes black, then a smart lamp on the same table.", "icinde-ne-var/en-og-muze-kerosene-lamp.png", "Kerosene lamp"),  # g180
  "daktilo": ("How long would one wrong letter cost you? | Museum of Lost Tools · Typewriter", "How long would one wrong letter cost you? · Museum of Lost Tools",
    "Typewriter display case: fix one wrong letter with your own hands, see how long it took, then do it on a keyboard at the same table.", "icinde-ne-var/en-og-muze-typewriter.png", "Typewriter"),  # vitrin 09
  "televizyon": ("Who climbed on your roof to fix the picture? | Museum of Lost Tools · Television", "Who climbed on your roof to fix the picture? · Museum of Lost Tools",
    "Television display case: turn the antenna on the roof until the snow clears and catch the penalty, then switch on a thin screen in the same room.", "icinde-ne-var/en-og-muze-television.png", "Television"),  # vitrin 10
  "radyo": ("Which show had to end before you left home? | Museum of Lost Tools · Radio", "Which show had to end before you left home? · Museum of Lost Tools",
    "Radio display case: turn the knob past the cities, watch the green eye close and find the show two siblings are waiting for. Then pick a song for today's small speaker.", "icinde-ne-var/en-og-muze-radio.png", "Radio"),  # vitrin 11
  "ankesorlu-telefon": ("Where were you cut off when the token ran out? | Museum of Lost Tools · Payphone", "Where were you cut off when the token ran out? · Museum of Lost Tools",
    "Payphone display case: the line went dead mid-sentence. Take the token a woman in the queue holds out, drop it in the slot and hear the call go on. Then see the same street today.", "icinde-ne-var/en-og-muze-payphone.png", "Payphone"),  # vitrin 12
  "plakcalar": ("Which record always got stuck at your place? | Museum of Lost Tools · Record player", "Which record always got stuck at your place? · Museum of Lost Tools",
    "Record player display case: the record is scratched and the needle keeps falling back to the same spot. Slide the arm so the song goes on and the couple on the sleeve can finish their dance. Then see the same table today.", "icinde-ne-var/en-og-muze-record-player.png", "Record player"),  # vitrin 13
}
_EN_MUZE_YON = ('try{var s=location.search;if(/[?&](lang|dil)=en(&|$)/.test(s)){var r=s.replace(/[?&](lang|dil)=en(?=&|$)/g,"").replace(/^&/,"?");'
  'location.replace("{Y}"+(r&&r!=="?"?r:"")+location.hash)}}catch(e){}'
  # sayfanın kendi TR/EN düğmesi dili değiştirince adres çubuğu o dilin adresine geçer (yeniden yükleme yok; kopyalanan bağlantı doğru kartı verir; öbür sorgu korunur)
  'try{var Y={en:"{Y}",tr:"{T}"},de=document.documentElement;new MutationObserver(function(){var y=Y[de.lang];if(y&&location.pathname!==y){var r=location.search.replace(/[?&](lang|dil)=[^&]*/g,"").replace(/^&/,"?");history.replaceState(history.state,"",y+(r&&r!=="?"?r:"")+location.hash)}}).observe(de,{attributes:true,attributeFilter:["lang"]})}catch(e){}')
_YENI_LM = globals().get("_YENI_LM", {})
_EN_VIDEOLU = {INV_ADRES + "muze/" + _v["slug"] + "/" for _v in VITRINLER if _v.get("video_en")}  # g179
def _en_muze_yaz(trs, vs):
    f = os.path.join(OUT, trs.strip("/"), "index.html"); h = open(f, encoding="utf-8").read()
    eny = _EN_MUZE_Y[trs]; tb, ob, ac, og_png, vad = _EN_MUZE_BILGI[vs or ""]
    if not ac:
        _m = re.search(r',DESC=("[^"\n]*")', h); assert _m, ("g155: DESC yok", trs); ac = json.loads(_m.group(1))
    _en_kopya_yaz(trs, eny, tb, ob, ac, og_png, "/img/paylas-en-muze" + ("-" + EN_MUZE_SLUG[vs] if vs else "") + ".jpg", "Museum of Lost Tools", EN_MUZE)
def _en_kopya_yaz(trs, eny, tb, ob, ac, og_png, _ogy, ust_ad, ust_y):
    f = os.path.join(OUT, trs.strip("/"), "index.html"); h = open(f, encoding="utf-8").read()
    _og = Image.open(os.path.join(KOK, "data", og_png)).convert("RGB"); assert _og.size == (1200, 630), ("g155: EN paylaşım görseli 1200x630 olmalı", og_png)
    if not os.path.exists(os.path.join(OUT, _ogy.lstrip("/"))): _og.save(os.path.join(OUT, _ogy.lstrip("/")), quality=86, optimize=True, progressive=True)
    _hl = f'<link rel="alternate" hreflang="tr" href="{SITE}{trs}"><link rel="alternate" hreflang="en" href="{SITE}{eny}">'
    hb, hg = h.split("</head>", 1)
    assert hb.count('<link rel="canonical"') == 1 and hb.count('property="og:title"') == 1 and 'hreflang=' not in hb, ("g155: Türkçe baş bilgi beklenen biçimde değil", trs)
    # İngilizce kopya
    e = re.sub(r'<link rel="canonical"[^>]*>|<meta (?:property="og:[^"]*"|name="twitter:[^"]*")[^>]*>\n?', "", hb)
    assert e.count('<html lang="tr"') == 1; e = e.replace('<html lang="tr"', '<html lang="en"', 1)
    e = re.sub(r"<title>.*?</title>", lambda m: f"<title>{E(tb)}</title>", e, count=1, flags=re.S)
    e = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{E(_aciklama_kisa(ac))}">', e, count=1)
    e = re.sub(r'<script type="application/ld\+json">.*?</script>', "", e, flags=re.S)
    e += (f'<link rel="canonical" href="{SITE}{eny}">{_hl}<meta property="og:type" content="website"><meta property="og:title" content="{E(ob)}"><meta property="og:description" content="{E(ac)}">'
      f'<meta property="og:url" content="{SITE}{eny}"><meta property="og:image" content="{SITE}{_ogy}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(ob)}">'
      f'<meta property="og:site_name" content="Herkese Eğitim"><meta property="og:locale" content="en_US"><meta property="og:locale:alternate" content="tr_TR">'
      f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(ob)}"><meta name="twitter:description" content="{E(ac)}"><meta name="twitter:image" content="{SITE}{_ogy}"><meta name="twitter:image:alt" content="{E(ob)}">'
      '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"WebPage","name":ob.split(" · ")[0].split(" | ")[0],"description":ac,"url":SITE+eny,"inLanguage":"en",
        "isPartOf":{"@type":"CollectionPage","name":ust_ad,"url":SITE+ust_y},"publisher":{"@id":SITE+"/#kurum"}}, ensure_ascii=False).replace("</","<\\/") + '</script>\n')
    e = e + "</head>" + hg
    if trs == INV_ADRES + "muze/":  # g206: müze girişindeki iki kart İngilizce
        e, _n = re.subn(r"<!--hev-iki-->.*?<!--/hev-iki-->", lambda m: _EN_IKI, e, count=1, flags=re.S); assert _n == 1, "g206: müze kartları"
    assert e.count("<head>") == 1; e = e.replace("<head>", "<head><script>" + _EN_MUZE_YON.split("catch(e){}", 1)[1].replace("{Y}", eny).replace("{T}", trs) + "</script>", 1)
    for _vs, _va, *_ in EN_INV_MUZE_VITRIN:  # g157: koridor verisine İngilizce ad; kapı çevrilmiş kutuyu bununla tanır (vitrin iki kez görünmez)
        e = e.replace(f'"slug": "{_vs}", "ad": ', f'"slug": "{_vs}", "en": {json.dumps(_va, ensure_ascii=False)}, "ad": ')
    for _ty, _ey in _EN_MUZE_Y.items():  # koridor verisi (hev-vitrin) ve düz bağlantılar İngilizce adreslere
        e = e.replace(f'"url": "{_ty}"', f'"url": "{_ey}"').replace(f'href="{_ty}"', f'href="{_ey}"').replace(f'href="{_ty}?lang=en"', f'href="{_ey}"')
    if "/*hev-en*/" in e:  # müze dosyası: dil denetimi kalkar, iç bağlantılar İngilizce adreslere
        _q = 'if((Q.lang||Q.dil)!=="en")return;'; assert e.count(_q) == 1, ("g155: hev-en dil denetimi", trs); e = e.replace(_q, "", 1)
        _fx = 'function fixHref(v){if(typeof v!=="string")return v;'; assert e.count(_fx) == 1, ("g155: fixHref", trs)
        _dn = 'var DON="/icinde-ne-var/";'; assert e.count(_dn) == 1, ("g163: müze geri bağlantısı", trs); e = e.replace(_dn, 'var DON="/en/inside/";', 1)  # g163, g165: bütün İngilizce müze sayfalarında sol üst geri bağlantısı İngilizce sayfaya (betik a.href ile yazdığı için fixHref görmüyordu)
        e = re.sub(r'<(a|span)(?: data-yayin="[^"]*" data-yy(?:="once")? hidden)?(?: hidden)? class="vt-tr"[^>]*>.*?</\1>', "", e, flags=re.S)  # g179: planlı (data-yayin) Türkçe bağlantı ve saat yazısı da çıkar
        if trs in _EN_VIDEOLU: e = re.sub(r'<button data-yayin="[^"]*" data-yy hidden (type="button" id="hev-ac")', r'<button \1', e)  # g179: İngilizce video yayındaysa düğme Türkçe videonun saatini beklemez
        # g165: gizli Türkçe video bağlantısı İngilizce kopyada yok
        for _vv in (_muze or {}).get("vitrinler") or []:  # g165: kalan Türkçe video bağlantıları (Kaset öneri defteri) İngilizcesine
            if _vv.get("video") and _vv.get("video_en"): e = e.replace("youtube.com/shorts/" + _vv["video"], "youtube.com/shorts/" + _vv["video_en"])
        e = e.replace(_fx, "var ENY=" + json.dumps(dict(_EN_MUZE_Y, **{_k: _y for _k, _y in EN_INV_Y.items() if _k == INV_ADRES + "disket-usb/"})) + ";" + _fx + 'var _k=v.split("#")[0];if(ENY[_k])return ENY[_k]+v.slice(_k.length);', 1)
    elif trs in EN_INV_Y:  # İçinde Ne Var bölüm dosyası: sorguda dil yoksa İngilizce açılır (sayfanın kendi dil düğmesi çalışmaya devam eder)
        _m = re.search(r"location\.search\.replace\(/\^\\\?/,''\)\.split\('&'\)\.forEach\(function\(kv\)\{.*?\}\);", e)
        assert _m and e.count(_m.group(0)) == 1, ("g155: sorgu ayrıştırma", trs)
        e = e.replace(_m.group(0), _m.group(0) + "if(!Q.dil&&!Q.lang)Q.lang='en';", 1)
    else:  # metinli etiket sayfası (g151): Türkçe blok gizli, İngilizce blok görünür
        assert 'html[lang="en"] .vt-trb' in e, ("g155: etiket sayfası", trs)
        e = e.replace('<a class="vt-gir" href="' + INV_ADRES + 'muze/?lang=en">', '<a class="vt-gir" href="' + EN_MUZE + '">')
    yaz(eny, e); _YENI_LM[eny] = BUGUN.isoformat()
    # Türkçe sayfa: hreflang çifti + ?lang=en yönlendirmesi (yalnız head'e eklenir)
    _bt = "<script>" + _EN_MUZE_YON.replace("{Y}", eny).replace("{T}", trs) + "</script>"
    assert hb.count("<head>") == 1, ("g155: <head>", trs)
    open(f, "w", encoding="utf-8").write(hb.replace("<head>", "<head>" + _bt, 1) + _hl + "</head>" + hg)
EN_INV_Y = {}
for _slug, _d in EN_INV:
    if _slug in EN_INV_SAYFA and _slug in _EN_INV_B:
        EN_INV_Y[INV_ADRES + _slug + "/"] = "/en/inside/" + _slug + "/"
        _en_kopya_yaz(INV_ADRES + _slug + "/", "/en/inside/" + _slug + "/", _d["og_baslik"], _d["og_baslik"], _d["og_aciklama"], EN_INV_SAYFA[_slug], "/img/paylas-en-inside.jpg", "Museum", "/en/inside/")
if _muze:
    _en_muze_yaz(INV_ADRES + "muze/", None)
    for _v in VITRINLER:
        if _v["slug"] in EN_MUZE_SLUG and _v["slug"] not in _VT_TASLAK: _en_muze_yaz(vitrin_sayfa(_v), _v["slug"])
