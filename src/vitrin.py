# build.py'den exec ile çalışır (g158): Vitrin (X kaydedilenleri) Chrome eklentisi, /vitrin/ ve /en/vitrin/; ana sayfa kartları; Araçlar ve Tools kartları.
# Metin kaynağı: mağaza açıklaması (listing-en.txt). Gizlilik satırı eklentinin koduna göre yazılır: kütüphane tarayıcıda durur; eksik metin ya da görsel için api.fxtwitter.com'a yalnız gönderinin adı ve numarası gider.
VITRIN_URL = "https://chromewebstore.google.com/detail/vitrin-x-kaydedilenleri/mmflfbnjcfabhhgamoamncedpjmdighe"
os.makedirs(os.path.join(OUT, "vitrin"), exist_ok=True)
shutil.copy(os.path.join(KOK, "data", "vitrin", "vitrin-en.mp4"), os.path.join(OUT, "vitrin", "vitrin-en.mp4"))
shutil.copy(os.path.join(KOK, "data", "vitrin", "icon-128.png"), os.path.join(OUT, "img", "vitrin-simge.png"))
# g159 (İdiye 16 Ara 19:32): Vitrin görselleri yalnız mağaza görselleri (X Kaydet Ext). Paylaşım görseli: marquee kırpılmadan 1200x630'a, boşluk kendi zemin rengiyle.
_vt_m = Image.open(os.path.join(KOK, "data", "vitrin", "marquee.png")).convert("RGB"); assert _vt_m.size == (1400, 560), "Vitrin: marquee 1400x560 olmalı"
_vt_og = Image.new("RGB", (1200, 630), _vt_m.getpixel((2, 2))); _vt_og.paste(_vt_m.resize((1200, 480), Image.LANCZOS), (0, 75))
for _b in ("paylas-vitrin.jpg", "paylas-en-vitrin.jpg"): _vt_og.save(os.path.join(OUT, "img", _b), quality=92, optimize=True, progressive=True)
_VT_G = {k: resim(f"vitrin/{f}.png", "vitrin-eklenti-" + k, 1280) for k, f in (("raflar", "1-shelves"), ("muze", "2-museum-room"), ("arama", "3-search"), ("gonderi", "4-post"), ("poster", "poster"), ("kart", "small-promo"), ("ust", "marquee"))}
VITRIN_TR = dict(kisa="X’te kaydettiklerinizi saniyede bulun.",
  ne="Beğendiğiniz gönderiyi kaydedersiniz, sonra uzun bir listede kaybolur. Vitrin, X’te kaydettiklerinizi konularına göre raflara dizer ve aranabilir yapar.")
VITRIN_EN = dict(kisa="Find anything you saved on X in a second.",
  ne="You save posts on X because they matter. Then they disappear into a long list. Vitrin turns your X bookmarks into a small library you can search.")
# Merkez 20 Ara 11:58: "Yeni"/"New" etiketi 23 Ara dahil durur, 24 Ara 00:10 gece derlemesinde kendiliğinden kalkar (sitenin 7 gün kuralı).
_VT_YENI = BUGUN <= datetime.date(2026, 12, 23)
_VT_ETK_TR, _VT_ETK_EN, _VT_YENI_ON = (('<span class="etk">Yeni</span>', '<span class="etk">New</span>', 'Yeni · ') if _VT_YENI else ('', '', ''))
VITRIN_NOT = (f'<a class="cuma-not iy-not" href="/vitrin/"><img src="{_VT_G["kart"]}" alt=""><small>{_VT_YENI_ON}Chrome eklentisi</small><b>Vitrin</b>'
  f'<span>{E(VITRIN_TR["kisa"])}</span><span class="bul">Buldunuz. Vitrin’i açabilirsiniz.</span></a>')
_mz_k = resim("icinde-ne-var/muze-koridor.png", "muze-koridor", 640)
MUZE_NOT = f'<a class="cuma-not" href="/icinde-ne-var/muze/"><img src="{_mz_k}" alt=""><small>Çevrimiçi müze</small><b>Kayıp Aletler Müzesi</b><span>Vitrine girin, aletin içini açın, bugünküyle karşılaştırın.</span></a>'
# telefonda: Vitrin üstte tam genişlik, altında ikişerli dört kart (site.css değişmez; bütün sayfaların ?v= sürümü aynı kalır)
ANA_KART_CSS = "<style>@media (max-width:900px){.cuma-grup{grid-template-columns:repeat(2,minmax(0,1fr))}.cuma-grup .iy-not .bul{display:none}.cuma-grup .iy-not.buldu .bul{display:block}}</style>"
VITRIN_LI = f'<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/vitrin/"><img src="{_VT_G["raflar"]}" alt="" loading="lazy"><b>Vitrin</b><span>{E(VITRIN_TR["kisa"])}</span><span>Chrome, bilgisayarda</span><span class="etk">Ücretsiz</span>{_VT_ETK_TR}</a></li>'
VITRIN_EN_LI = f'<li class="kart"><a href="/en/vitrin/"><span class="kart-soru">{E(VITRIN_EN["kisa"])}</span><b>Vitrin: X bookmarks</b><span>Chrome extension</span><span class="etk">Free</span>{_VT_ETK_EN}</a></li>'
_ek_u = UR["eklenti"]
eklenti_html = (f'<section class="blm" id="eklentiler" aria-labelledby="ek-b" style="padding-bottom:28px"><div class="w"><div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap;border:2px solid currentColor;border-radius:16px;padding:16px 18px">'
  + (f'<a href="{urun_sayfa(_ek_u)}" style="flex:0 1 250px" tabindex="-1" aria-hidden="true"><img src="{_ek_u["kapak_w"]}" alt="" loading="lazy" style="display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 22%;border-radius:10px"></a>' if _ek_u.get("kapak_w") else "")
  + f'<div style="flex:1 1 260px;min-width:0"><small>Chrome eklentisi</small><h3 id="ek-b" style="font-size:1.5em;margin:4px 0 6px"><a href="{urun_sayfa(_ek_u)}">{E(_ek_u["ad"])}</a></h3><p style="margin:0 0 14px">{E(_ek_u["kisa"])}</p>'
  + f'<p style="display:flex;gap:12px;flex-wrap:wrap;margin:0"><a class="dugme kir" href="{E(_ek_u["url"])}">Chrome’a ekleyin</a><a class="dugme acik" href="{urun_sayfa(_ek_u)}">Nasıl kullanılır</a></p></div></div></div></section>')

_VT_CSS_S = ("<style>.vx-ust{margin:0 0 24px;background:#0F1419;border-radius:14px;overflow:hidden}.vx-ust img{display:block;width:100%;max-width:740px;height:auto;margin:0 auto}@media (min-width:901px){.vx-bas{align-items:start!important}}"
  ".vx-bas{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(24px,4vw,56px);align-items:center;margin:0 0 56px}"
  ".vx-ad{display:flex;align-items:center;gap:16px;margin:0 0 14px}.vx-ad img{width:64px;height:64px}.vx-ad h1{margin:0}"
  ".vx-k{font-size:clamp(22px,2.4vw,28px);line-height:1.25;font-weight:650;margin:0 0 12px;max-width:22em}.vx-bas p{max-width:34em}"
  ".vx-d{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0 10px}.vx-n{font-size:16px;color:var(--yum);margin:0}"
  ".vx-v{margin:0}.vx-v video{display:block;width:100%;height:auto;aspect-ratio:1/1;border-radius:14px;border:2px solid var(--mur);background:#0E141B}.vx-v figcaption{font-size:15px;color:var(--yum);margin-top:8px}"
  ".vx-l{list-style:none;margin:0 0 56px;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:36px 32px}.vx-l img{display:block;width:100%;height:auto;border-radius:12px;border:2px solid var(--mur)}"
  ".vx-l h2{font-size:24px;margin:14px 0 4px}.vx-l p{margin:0;font-size:17px;max-width:34em}"
  ".vx-a{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 32px;align-items:start}.vx-a .kutu{margin:0}.vx-a .kutu p+p{margin-top:12px}.vx-a ul{margin:0;padding-left:20px}.vx-a li{margin:0 0 8px}.vx-a code{font-size:.92em;overflow-wrap:anywhere}"
  "@media (max-width:900px){.vx-bas,.vx-l,.vx-a{grid-template-columns:minmax(0,1fr)}.vx-bas{margin-bottom:40px}.vx-l{margin-bottom:40px}}</style>")
def _vx_govde(d):
    li = "".join(f'<li><img src="{_VT_G[k]}" alt="{E(alt)}" width="1280" height="800" loading="lazy"><h2>{E(b)}</h2><p>{E(p)}</p></li>' for k, b, p, alt in d["gorsel"])
    ad = "".join(f"<li>{x}</li>" for x in d["baslama"]); gz = "".join(f"<p>{E(x)}</p>" for x in d["gizli"])
    l = "en" if d is _VX_EN else "tr"
    return f'''{kurulum("Vitrin","vitrin",l,"en" if l=="en" else "siz",VITRIN_URL,"/img/vitrin-simge.png",KUR_SONRA["vitrin",l],ust=f'<div class="vx-ad"><img src="/img/vitrin-simge.png" alt="" width="64" height="64"><h1>Vitrin</h1></div><p class="kur-k1">{E(d["kisa"].rstrip("."))}</p>')}
<p class="vx-ust"><img src="{_VT_G["ust"]}" alt="{E(d["ust_alt"])}" width="1400" height="560" loading="lazy"></p>
<section class="vx-bas"><div><p class="vx-k">{E(d["ne"])}</p>
<p class="vx-d"><a class="dugme kir" href="{VITRIN_URL}">{E(d["dugme"])}</a></p><p class="vx-n">{E(d["altnot"])}</p></div>
<figure class="vx-v"><video controls playsinline preload="none" poster="{_VT_G["poster"]}" width="1080" height="1080" aria-label="{E(d["video_ad"])}"><source src="/vitrin/vitrin-en.mp4" type="video/mp4"></video><figcaption>{E(d["video_alt"])}</figcaption></figure></section>
<ul class="vx-l">{li}</ul>
<div class="vx-a"><div class="kutu"><h2>{E(d["b_bas"])}</h2><ul>{ad}</ul></div><div class="kutu"><h2>{E(d["b_giz"])}</h2>{gz}</div></div>
<p style="margin-top:28px;font-size:16px">{E(d["xcorp"])}</p>'''
_VX_TR = dict(VITRIN_TR, ust_alt="Vitrin mağaza görseli: solda Vitrin adı, sağda raf görünümü", dugme="Chrome’a ekleyin", altnot="Ücretsiz. Bilgisayardaki Chrome için.", video_ad="Vitrin tanıtım videosu", video_alt="Tanıtım, 33 saniye. Sesi ve yazıları İngilizce.",
  gorsel=[("raflar", "Raflar kendiliğinden dizilir", "Her zamanki gibi X’te kaydedersiniz. Vitrin yeni kaydı konusuna göre bir rafa koyar; uygun raf yoksa yenisini açar.", "Vitrin’in raf görünümü: Müzeler, Öğretim fikirleri ve öbür raflar"),
    ("arama", "Kaydettiğiniz her sözcükte arar", "Kişiye, tarihe, videolu ya da bağlantılı gönderiye göre daraltabilirsiniz.", "Arama kutusunda mosaic yazılı, altında 14 sonuç yazıyor"),
    ("muze", "Her raf bir oda", "Müze görünümünde rafların içinde gezersiniz. İsterseniz listeye geçersiniz.", "Müze görünümünde Museums rafı, duvarda üç gönderi"),
    ("gonderi", "Gönderiye not eklenir", "Kullandığınız gönderiyi işaretler, tek dokunuşla X’te açarsınız.", "Açılmış gönderi: raf seçimi, not alanı, X’te aç düğmesi")],
  b_bas="Nasıl başlanır", baslama=["Eklentiyi Chrome’a ekleyin.", "X’te Yer İşaretleri sayfasını açın, “Tümünü Vitrin’e al” düğmesine basın.", "Yeni kaydettiklerinizi Vitrin kendisi alır. Kütüphaneyi açmak için araç çubuğundaki simgesine tıklayın.", "Menüden yedek dosyası alıp başka bir cihaza taşıyabilirsiniz.", "Türkçe dahil dokuz dilde kullanılır."],
  b_giz="Gizlilik", gizli=["Vitrin X sayfasını okur ve kaydettiklerinizi bu bilgisayardaki tarayıcınızda tutar. Hesap, sunucu, reklam ve takip yok. X’te sizin adınıza bir şey paylaşmaz, beğenmez, değiştirmez.",
    "Kaydettiğiniz bir gönderinin metni ya da görseli eksikse Vitrin onu api.fxtwitter.com adresinden ister. Yalnız gönderiyi paylaşan hesabın adı ve gönderinin numarası gider."],
  xcorp="Vitrin bağımsız bir projedir; X Corp ile bağlantılı değildir.")
_VX_EN = dict(VITRIN_EN, ust_alt="Vitrin. Your X bookmarks, on shelves. One search away.", dugme="Add to Chrome", altnot="Free. For Chrome on a computer.", video_ad="Vitrin intro video", video_alt="A 33-second tour, with sound.",
  gorsel=[("raflar", "Shelves are made for you", "Save on X, like always. Vitrin puts each new bookmark on the right shelf by topic. If nothing fits, it opens a new shelf.", "Vitrin shelf view with Museums, Teaching ideas, AI in class and Coding shelves"),
    ("arama", "Search every word you saved", "Narrow it down by person, date, video or link.", "Searching for mosaic: 14 results, the word highlighted in each post"),
    ("muze", "Every shelf is a room", "In Museum view you walk through your shelves. Prefer rows? Switch to List.", "Museum view: the Museums shelf with three posts on the wall"),
    ("gonderi", "Add a note to any post", "Mark it as used, or open it on X with one tap.", "An open post with its shelf, a note field and an Open on X button")],
  b_bas="How to start", baslama=["Add the extension to Chrome.", "Open your Bookmarks page on X and press “Add all to Vitrin”.", "After that, Vitrin picks up each new bookmark. Click its icon in the toolbar to open your library.",
    "Search filters: " + " ".join(f"<code>{E(x)}</code>" for x in ("from:@name", "has:video", "has:link", "has:note", "since:2026-01-01", "-word", '"exact phrase"')), "Export a backup file any time and move it to another device.", "Available in English, Turkish, Spanish, Portuguese, French, German, Arabic, Japanese and Indonesian."],
  b_giz="Private by design", gizli=["Vitrin reads the X page and keeps your library in this browser, on this computer. No account, no server, no ads, no tracking. It never posts, likes or changes anything on X.",
    "When a saved post is missing its text or picture, Vitrin asks api.fxtwitter.com for that one post. Only the account name and the post number are sent."],
  xcorp="Vitrin is an independent project and is not affiliated with or endorsed by X Corp.")
# ---- g208 (İdiye 27 Ara 20:59): Ertelenenler Müzesi ve Sıcak Sandalye kartları; metinler paketlerin FINCH dosyalarından aynen. Sayfalar kökte (build.py KARTLAR).
# g210 (İdiye 27 Ara 23:42 "sarı kartlarda belirgin olmalı"): müze kendi rengiyle, film kartı boyunda, düğmeli
ERTELENEN_NOT = ('<a class="cuma-not iy-not ert-not" href="/oyna/ertelenenler/"><img src="/img/ertelenenler-kart-tr.webp" alt=""><small>Yeni · Oyun</small><b>Ertelenenler Müzesi</b>'
  '<span class="ert-s">Ertelediğiniz işi yazın, vitrine girsin.</span><span class="ert-d">Vitrine koyun</span><span class="bul">Buldunuz. Vitrin sizin.</span></a>')
SANDALYE_URL = "https://chromewebstore.google.com/detail/grumpy-chair/kpfhhhokibecapinlohellmbeimbhpoa"  # g212 (İdiye 28 Ara 18:54): mağazada yayında
SANDALYE_NOT = ('<a class="cuma-not" href="/sicak-sandalye/"><img src="/img/sicak-sandalye/sicak-sandalye-kart.webp" alt=""><small>Chrome eklentisi</small><b>Sıcak Sandalye</b>'
  '<span>Uzun oturunca sandalyen dile geliyor.</span></a>')
ERTELENEN_KAPI = ('<li class="mb-vk mb-ert"><a class="mb-v" href="/oyna/ertelenenler/"><span class="mb-cam"><img src="/img/ertelenenler-bant-tr.webp" alt="" loading="lazy" width="640" height="460"></span>'
  '<span class="mb-no">ERTELENENLER</span><b>Ertelenenler Müzesi</b><span class="mb-s">Ertelediğiniz işi yazın, komik etiketiyle vitrine girsin. Yapınca eser kaçar.</span></a>'
  '<a class="mb-vid" href="/oyna/ertelenenler/"><i aria-hidden="true">▶</i> Vitrine koyun</a></li>')
# g211: 2050 Kazısı oyunu, müze bandında 2050 kapısının yanında
KAZI_KAPI = ('<li class="mb-vk mb-ert mb-kazi"><a class="mb-v" href="/oyna/2050-kazisi/"><span class="mb-cam"><img src="/img/kazi-bant-tr.webp" alt="" loading="lazy" width="640" height="460"></span>'
  '<span class="mb-no">2050 · Oyun</span><b>2050 Kazısı</b><span class="mb-s">Toprağı fırçalayın, kehribarı çıkarın. Müze etiketini siz yazın.</span></a>'
  '<a class="mb-vid" href="/oyna/2050-kazisi/"><i aria-hidden="true">▶</i> Kazıya başlayın</a></li>')
SANDALYE_LI = ('<li class="kart" data-sinif="hepsi" data-brans="hepsi"><a href="/sicak-sandalye/"><img src="/img/sicak-sandalye/sicak-sandalye-kart.webp" alt="" loading="lazy" width="640" height="360" style="height:auto"><b>Sıcak Sandalye</b>'
  '<span>Uzun oturunca sandalyen dile geliyor. Seni kaldırmak için değil, biraz nefes almak için.</span><span>Chrome, bilgisayarda</span><span class="etk">Ücretsiz</span></a></li>')
SANDALYE_EN_LI = ('<li class="kart"><a href="/en/grumpy-chair/"><img src="/img/sicak-sandalye/sicak-sandalye-kart.webp" alt="" loading="lazy" width="640" height="360" style="height:auto"><b>Grumpy Chair</b>'
  '<span>Sit too long and your chair speaks up. Not for your health. It just needs to breathe.</span><span>Chrome extension</span><span class="etk">Free</span></a></li>')
# sütunda film kartıyla sekiz öğe: masaüstünde hepsi ekrana sığsın (yükseklik azaldıkça açıklama satırı düşer). .sahne öneki: sonradan eklenen altı kartlık kuralların önüne geçer.
_G8 = ".sahne .cuma-grup:has(>.cuma-not:nth-child(8))"
ANA_KART_CSS += ("<style>"
  "@media (min-width:901px){" + _G8 + "{gap:7px;top:calc(50% + 30px)}" + _G8 + " .cuma-not{padding:5px 12px;grid-template-columns:92px 1fr;gap:0 14px}"
  + _G8 + " .cuma-not img{width:92px}" + _G8 + " .cuma-not small{font-size:13px}" + _G8 + " .cuma-not b{font-size:16px}" + _G8 + " .cuma-not span{font-size:13px;line-height:1.2}"
  ".cuma-grup .cuma-not:nth-child(7){transform:rotate(1deg)}.cuma-grup .cuma-not:nth-child(8){transform:rotate(-1deg)}}"
  "@media (min-width:901px) and (max-height:880px){" + _G8 + " .cuma-not span:not(.bul),"  + _G8 + " .fl-not em{display:none}" + _G8 + " .cuma-not{grid-template-columns:76px 1fr}" + _G8 + " .cuma-not img{width:76px}" + _G8 + " .fl-not{padding:7px 12px}}"
  "@media (min-width:901px) and (max-height:750px){" + _G8 + "{gap:5px}" + _G8 + " .cuma-not{padding:3px 10px;grid-template-columns:62px 1fr}" + _G8 + " .cuma-not img{width:62px}" + _G8 + " .cuma-not small{font-size:12px;line-height:1.2}" + _G8 + " .cuma-not b{font-size:15px;line-height:1.15}"
  + _G8 + " .fl-not{padding:5px 10px;grid-template-columns:110px 1fr}" + _G8 + " .fl-not b{font-size:15.5px}" + _G8 + " .fl-not .fl-neyl{margin-top:2px}}"
  "</style>")
_E = ".sahne .cuma-grup .cuma-not.ert-not.ert-not.ert-not"
ANA_KART_CSS += ("<style>"
  + _E + "{background:#0B5563;color:#FFF4DE}" + _E + " small{color:#D6EA4E}" + _E + " .ert-s{color:#FFF4DE}" + _E + " .bul{color:#D6EA4E}"
  + _E + " .ert-d{display:inline-block;justify-self:start;background:#D6EA4E;color:#10272B;border-radius:999px;padding:4px 14px;font-size:14.5px;line-height:1.35;font-weight:700;margin-top:5px}" + _E + ":hover .ert-d{background:#FFF4DE}"
  "@media (min-width:901px){" + _E + "{grid-template-columns:150px 1fr;padding:11px 12px}" + _E + " img{width:150px}" + _E + " b{font-size:20px}" + _E + " .ert-s{display:block;font-size:14.5px;line-height:1.3}}"
  "@media (min-width:901px) and (max-width:1240px){" + _E + "{grid-template-columns:120px 1fr}" + _E + " img{width:120px}" + _E + " .ert-s{display:none}}"
  "@media (min-width:901px) and (max-height:750px){" + _E + "{grid-template-columns:110px 1fr;padding:6px 10px}" + _E + " img{width:110px}" + _E + " b{font-size:17px}" + _E + " .ert-s{display:none}" + _E + " .ert-d{padding:2px 12px;font-size:13.5px;margin-top:3px}}"
  "@media (max-width:900px){" + _E + " img{grid-row:1/span 4}" + _E + " .ert-d{font-size:14px;margin-top:6px}}"
  "</style>")
def vitrin_sayfalari():
    """sayfalar.py'den sonra çağrılır (yaz, sayfa, _EN_UST, _EN_ALT oradan gelir)."""
    alt = [("tr", "/vitrin/"), ("en", "/en/vitrin/")]
    def sema(d, dil, yol): return [{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Vitrin","description":d["kisa"]+" "+d["ne"],"applicationCategory":"BrowserApplication","operatingSystem":"Chrome","inLanguage":dil,"url":SITE+yol,"installUrl":VITRIN_URL,"isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"author":{"@id":KISI["@id"]},"publisher":{"@id":KURUM["@id"]}}]
    h = sayfa("Vitrin: X’te kaydettiklerinizi bulun | Herkese Eğitim", VITRIN_TR["kisa"]+" "+VITRIN_TR["ne"], "/vitrin/", _vx_govde(_VX_TR), sema(VITRIN_TR, "tr", "/vitrin/"),
      ' / <a href="/araclar/">Araçlar</a> / Vitrin', og="/img/paylas-vitrin.jpg", og_baslik="Vitrin: X’te kaydettiklerinizi saniyede bulun", og_aciklama="Kaydettikleriniz konularına göre raflara dizilir. Ücretsiz Chrome eklentisi.", alt=alt)
    yaz("/vitrin/", kur_ekle(h.replace("</head>", _VT_CSS_S + "</head>", 1)))
    yaz("/en/vitrin/", kur_ekle(bas("Vitrin: search your X bookmarks | Herkese Eğitim", VITRIN_EN["kisa"]+" "+VITRIN_EN["ne"], "/en/vitrin/", ek_head=_VT_CSS_S, sema=sema(VITRIN_EN, "en", "/en/vitrin/"), og="/img/paylas-en-vitrin.jpg", dil="en", alt=alt,
      og_baslik="Vitrin: find anything you saved on X in a second", og_aciklama="Your X bookmarks, sorted onto shelves by topic. One search away. Free Chrome extension.") + _EN_UST
      + f'<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Tools", "/en/tools/"), ("Vitrin", None))}{_vx_govde(_VX_EN)}<p class="ats-trs"><a href="/vitrin/" hreflang="tr" lang="tr">Türkçe sayfa: Vitrin</a></p></div></main>{_EN_ALT}'))
    _YENI_LM["/vitrin/"] = _YENI_LM["/en/vitrin/"] = "2026-12-16"
