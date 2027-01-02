# src/sayfalar.py sonundan exec ile çalışır (g140): /en/tools/, /en/privacy/, /en/are-you-sure/ ve Türkçe /kontrol/.
# Yeni adreslerin site haritası tarihi build.py'de _YENI_LM'den okunur.
_YENI_LM = {}
def _yeni(yol, icerik):
    yaz(yol, icerik); _YENI_LM[yol] = "2026-12-12"

# ---------- /en/tools/: Türkçe /urun/<ad>/ sayfalarının İngilizce karşılığı. Metin Türkçe sayfadaki bilgiden uyarlanır; Türkçe sayfada olmayan iddia yok.
# Kapak görselleri Türkçe yazı taşıdığı için İngilizce sayfalarda kullanılmaz. Araç İngilizce arayüz desteklemiyorsa tek satır: "The tool's interface is in Turkish."
_EN_TR_ARAYUZ = "The tool's interface is in Turkish."
EN_TOOLS_SIRA = ["ciztahta", "yaztahta", "eklenti", "basit-makineler", "bilgisayarin-ici", "yuzdeler", "atasozu-oyunu", "ritim-meyveleri"]
EN_TOOLS = {
 "ciztahta": dict(slug="ciztahta", ad="ÇizTahta", sinif="Every subject, every grade", etk="English interface",
   kisa="A free whiteboard that opens in your browser. Write over a PDF, use the curtain, the spotlight and the random draw.",
   ne="It opens in the browser on a smart board or a projector. You write over a PDF or a worksheet, cover an answer with the curtain and uncover it one by one, draw attention to one spot with the spotlight, and give everyone a turn to speak with the random draw. It works without an account. Free smart board software and screen pen; nothing to install.",
   dil="The button below opens it in English.", ek="#en", ac="Open ÇizTahta", video=("embed", "ydp5nstgcnI")),
 "yaztahta": dict(slug="yaztahta", ad="YazTahta", sinif="Grades 1 to 4", etk="English interface",
   kisa="Keyboard skills in primary school: where every key is and what it does, on screen.",
   ne="Letter Train, A Key’s Journey, Keyboard Puzzle, The Class Train. Each student works with their own keyboard, and the whole class works together on the smart board. At a key’s first touch the class guesses first, then sees. A free activity for getting to know the keyboard and for a first keyboard lesson.",
   dil="The button below opens it in English, with a US keyboard layout.", ek="#en-us", ac="Open YazTahta", video=("embed", "rl2sh79E0o0")),
 "eklenti": dict(slug="chrome-extension", ad="ÇizTahta Chrome extension", sinif="Chrome and Edge", etk="English interface",
   kisa="Every page you open becomes your board. In class and in meetings.",
   ne="You add it to Chrome once. Whatever page is open in class, whether a web page, a PDF, a presentation or a video, you write over it. It is also used when presenting in an online meeting. A free Chrome extension for drawing on the screen and taking notes on a web page.",
   dil="", ek="", ac="Open in the Chrome Web Store", video=("link", None)),
 "basit-makineler": dict(slug="simple-machines", ad="Simple Machines Workshop", sinif="Science, ages 10 to 13", etk="English interface",
   kisa="Guess, try, explain: pulley, lever, inclined plane, winch, gear.",
   ne="Students guess first, then build the pulley, the lever and the winch themselves and pull the rope with a finger. When they gain in force, they see for themselves that they lose in distance. The teacher tab has a lesson flow. A free interactive simulation for pulleys, levers, inclined planes and gears.",
   dil="", ek="", adres="/en/play/simple-machines/", ac="Try the simulation", video=("link", None)),
 "bilgisayarin-ici": dict(slug="inside-the-computer", ad="Inside the Computer Workshop", sinif="Grade 5 information technologies and software", etk="Turkish interface",
   kisa="The case opens: is the sentence you typed in RAM, and where does it go when the plug is pulled?",
   ne="Students type a sentence, open the 3D case and see that the letters sit in RAM as bits. When the plug is pulled the bits go out; when they press Save, the operating system writes the bits to the storage unit. A guided lesson, an experiment bench and five tasks. A free 3D simulation for showing the difference between RAM and storage.",
   dil=_EN_TR_ARAYUZ, ek="", ac="Try the simulation", video=("link", None)),
 "yuzdeler": dict(slug="percentages", ad="Percentages Workshop", sinif="Grade 7 math", etk="Turkish interface",
   kisa="A 20% discount, then another 20% off: is it 40%?",
   ne="Works through percentages with everyday questions: discounts, increases, a changing whole. It first asks “which one is the 100%?”, then you guess. The “I work on my own” section has a step-by-step path, a hint when you get stuck, and exam preparation.",
   dil=_EN_TR_ARAYUZ, ek="", ac="Try the simulation", video=("link", None)),
 "atasozu-oyunu": dict(slug="proverb-game", ad="Turkish Proverbs Game", sinif="Players of every age, in class with groups", etk="Turkish interface",
   kisa="Find the missing word, complete the proverb, and a hidden picture opens.",
   ne="Each proverb is missing one word. A right answer completes the proverb and opens one square of a hidden picture. It can be played alone or in groups; a teacher can run it in class with groups. Free, no account. It opens in the browser on this site; you can also download it as a single file, which works offline.",
   dil=_EN_TR_ARAYUZ, ek="", ac="Download", surum="Version 0.5.2b.", video=("none", None)),
 "ritim-meyveleri": dict(slug="rhythm-fruits", ad="Rhythm Fruits", sinif="Music and rhythm work", etk="Turkish and English",
   kisa="The number of syllables in a fruit’s name makes the rhythm: tap, listen, line them up in boxes and build a rhythm sentence.",
   ne="You tap one of twelve fruits and its name plays syllable by syllable; each name takes one beat. You line fruits up in eight boxes to build a rhythm sentence, and an empty box counts as a rest. The tempo can be changed, and the sentence plays in a loop. Turkish names are played from recordings and English names are read by a synthetic voice; sound is off when the game opens, and there is no song. The teacher tab has a lesson flow and its link to the music curriculum. Free, no account. It opens in the browser on this site; you can also download it as a single file, which works offline.",
   dil="", ek="", ac="Download", surum="Version 1.3.2. If your browser is set to English, the page opens in English.", video=("none", None)),
}
_EN_TOOLS_KARTLI = [k for k in EN_TOOLS_SIRA if UR[k]["durum"] == "yayinda"]
_en_vsrc = {v["id"]: v for v in videolar_en}; _en_vsrc.update({k: v for k, v in VBY.items() if k not in _en_vsrc})
def _en_tool_yol(k): return f"/en/tools/{EN_TOOLS[k]['slug']}/"
_EN_TOOLS_AC = "Free classroom tools, workshops and games from Türkiye. They open in your browser. Most need no install, none asks for an account."
_en_li = lambda sec: "".join(
  f'<li class="kart"><a href="{_en_tool_yol(k)}"><span class="kart-soru">{E(EN_TOOLS[k]["kisa"])}</span><b>{E(EN_TOOLS[k]["ad"])}</b><span>{E(EN_TOOLS[k]["sinif"])}</span><span class="etk">{E(EN_TOOLS[k]["etk"])}</span></a></li>'
  for k in _EN_TOOLS_KARTLI if (k == "eklenti") == sec)
_en_t_li, _en_ek_li = _en_li(False), _en_li(True)
# the-word-stayed-kapi-23-ara (k35): İngilizce kapılar src/sayfalar.py içinde (_EB_BILET 2. bilet: /en/ ana sayfa; _ES_INV_EN: /en/inside/; TR eşi _ES_INV: /icinde-ne-var/). Bu listeye kart eklenmedi.
LOOPS_LI = f'<li class="kart"><a href="/en/play/loops-simulator/"><img src="{resim(os.path.join(KOK,"en","play","loops-simulator","og.png"),"loops-simulator",960)}" alt="" loading="lazy" width="960" height="504"><b>Loops Simulator</b><span>Coding, ages 10 to 14. Best on a computer or a board</span><span class="etk">English interface</span></a></li>'
_yeni("/en/tools/", bas("Tools | Herkese Eğitim", _EN_TOOLS_AC, "/en/tools/",
  sema=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Tools","description":_EN_TOOLS_AC,"inLanguage":"en","url":SITE+"/en/tools/",
         "hasPart":[{"@type":"CreativeWork","name":EN_TOOLS[k]["ad"],"url":SITE+_en_tool_yol(k),"inLanguage":"en"} for k in _EN_TOOLS_KARTLI] + [{"@type":"CreativeWork","name":"Vitrin","url":SITE+"/en/vitrin/","inLanguage":"en"}, {"@type":"CreativeWork","name":"Grumpy Chair","url":SITE+"/en/grumpy-chair/","inLanguage":"en"}]}],
  dil="en", alt=[("en", "/en/tools/")]) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w">
{_en_yol(("Tools", None))}
<section class="en-pbas"><h1>Tools</h1>
<p>{E(_EN_TOOLS_AC)}</p></section>
<h2 class="ara-b" id="class">For class</h2><ul class="kartlar">{_en_t_li}{LOOPS_LI}{LANTERN_LI}{SAYS_LI}{VAPUR_EN_LI}</ul>
<h2 class="ara-b" id="extensions">Chrome extensions</h2><p class="ek-p">They go into Chrome on a computer, not on a phone. All three are free, and each page shows how to add it, step by step.</p><ul class="kartlar">{SANDALYE_EN_LI}{VITRIN_EN_LI}{_en_ek_li}</ul>
</div></main>{_EN_ALT}""")
for k in _EN_TOOLS_KARTLI:
    u = UR[k]; d = EN_TOOLS[k]; yol = _en_tool_yol(k)
    ac_url = SITE + d["adres"] if d.get("adres") else (u["url"] + d["ek"]) if u.get("url") else None
    dugmeler = ""
    if u.get("oyna"): dugmeler += f'<a class="dugme kir" href="{u["oyna"]}">Play in your browser</a>'
    if ac_url: dugmeler += f'<a class="dugme {"acik" if u.get("oyna") else "kir"}" href="{E(ac_url)}">{E(d["ac"])}</a>'
    elif u.get("indir"): dugmeler += f'<a class="dugme acik" href="{u["indir"]}" download="{E(u["dosya_ad"])}">{E(d["ac"])}</a>'
    kod = ", ".join(u["kazanim"])
    ebeveyn = ('<div class="kutu"><h2>For parents</h2><p>Free. No account is opened and no personal information is asked.' + (' The student guesses, tries and sees the result on their own in the browser.' if u["tur"] == "atolye" else '') + '</p></div>') if u["tur"] != "oyun" else ""
    vk, vid = d["video"]; yan = ""; vlink = ""
    if vk == "embed":  # İngilizce seslendirilmiş video: sayfada gömülür (dokununca yüklenir)
        _v = _en_vsrc[vid]; assert _v.get("kapak_w"), vid
        yan += _en_vid(_v, d["ad"])
    elif vk == "link" and u.get("video"):  # Türkçe seslendirilmiş video: yalnız bağlantı
        vlink = f'<p style="margin-top:14px;font-size:16px"><a href="https://www.youtube.com/watch?v={E(u["video"])}">Watch the video (in Turkish)</a></p>'
    if ac_url: yan += f'<div class="kutu urun-qr" style="text-align:center"><div style="background:#fff;padding:10px;border-radius:10px">{qr_svg(ac_url).replace("aria-label=\"Karekod\"", "aria-label=\"QR code\"")}</div><p style="font-size:16px;margin-top:10px">Students can scan it with their own device.</p></div>'
    sayfa_en = bas(f"{d['ad']}: {d['sinif']} | Herkese Eğitim", _aciklama_kisa(d["kisa"] + " " + d["ne"]), yol,
        sema=[{"@context":"https://schema.org","@type":"WebPage","name":d["ad"],"description":d["kisa"],"inLanguage":"en","url":SITE+yol,"isAccessibleForFree":True,
               "isPartOf":{"@type":"CollectionPage","name":"Tools","url":SITE+"/en/tools/"},"provider":{"@id":KURUM["@id"]},"author":{"@id":KISI["@id"]}}],
        dil="en") + _EN_UST + f'''
<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Tools", "/en/tools/"), (d["ad"], None))}
{kurulum(d["ad"],"ciztahta","en","en",ac_url,"/img/kurulum/ciztahta-simge.png",KUR_SONRA["ciztahta","en"],ust=f'<h1>{E(d["ad"])}</h1><p class="kur-k1">{E(d["kisa"])}</p>') if k=="eklenti" else ""}<div class="soz-sayfa"><article class="makale">{f'<h1>{E(d["ad"])}</h1><p style="font-size:22px;color:var(--mur)">{E(d["kisa"])}</p>' if k!="eklenti" else ""}<p>{E(d["ne"])}</p>
{("<p>" + E(d["dil"]) + "</p>") if d["dil"] else ""}
<div class="kutu"><h2>Who it is for</h2><p>{E(d["sinif"])}{"<br>Learning outcomes (Turkish curriculum): " + E(kod) if kod else ""}</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px">{dugmeler}</div>
{ebeveyn}
{f'<div class="kutu"><h2>In this version</h2><p>{E(d["surum"])}</p></div>' if d.get("surum") else ""}
{f'<p style="margin-top:14px"><a class="dugme acik" href="{d.get("adres") or u["indir"]}" download="{E(d["ad"] + ".html" if d.get("adres") else u["dosya_ad"])}">Download as a single file</a></p>' if (u.get("indir") and u.get("url")) else ""}
{'<p style="margin-top:14px;font-size:16px"><a href="https://github.com/herkeseegitim/herkeseegitim.github.io/issues/new" rel="noopener">Report a problem</a></p>' if u["id"] in INDIR else ""}
{f'<p style="margin-top:18px;font-size:16px">Address: <a href="{E(ac_url)}">{E(kisa_adres(ac_url))}</a></p>' if ac_url else ""}
{vlink}
<p class="ats-trs"><a href="{urun_sayfa(u)}" hreflang="tr">In Turkish: <span lang="tr">{E(u["ad"])}</span></a></p>
</article><aside>{yan}</aside></div></div></main>{_EN_ALT}'''
    _yeni(yol, kur_ekle(sayfa_en) if k=="eklenti" else sayfa_en)

# ---------- /en/privacy/: Türkçe /gizlilik/ sayfasının birebir İngilizcesi (ekleme yok). Tarayıcı notlarını gösteren betik ayrı dosyada (CSP: yalnız 'self').
_PV_CSS = ("<style>.kalan-en{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:10px}.kalan-en li{display:flex;justify-content:space-between;gap:12px;font-size:17px;border-bottom:2px dashed rgba(42,28,16,.25);padding-bottom:8px}"
           ".kalan-en span{font-weight:600;color:var(--kirk);text-align:right}</style>")
_PV_AC = "No cookies, and we don’t know who you are. We count how many times each page is opened."
_pv_alt = _EN_ALT.replace("</body>", '<script src="/en/privacy/privacy.js"></script></body>')
assert '/en/privacy/privacy.js' in _pv_alt
os.makedirs(os.path.join(OUT, "en", "privacy"), exist_ok=True)
shutil.copy(os.path.join(KOK, "src", "privacy-en.js"), os.path.join(OUT, "en", "privacy", "privacy.js"))
_yeni("/en/privacy/", bas("Privacy | Herkese Eğitim", _PV_AC, "/en/privacy/", ek_head=_PV_CSS, dil="en", alt=[("en", "/en/privacy/"), ("tr", "/gizlilik/")]) + _EN_UST + f'''
<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Privacy", None))}
<div class="yan-yana"><article class="makale"><h1>Privacy</h1>
<p>No account is opened and no form is sent to us.</p>
<p>We count how many times each page is opened with GoatCounter. The counter also keeps totals: which country, which browser, what screen width and which link visits come from. These totals are not tied to a person, and no identifier that recognizes you is kept. There is no counter in the tools, workshops and downloaded files.</p>
<p>Three small notes stay in your browser: your choices in “Three questions”, the date of your last visit (for the “New” labels), and your ferry (the name you gave it and the instruments you found). None of the three is sent to us. You can delete them at once with the button on this page. The museum, games and workshops keep their own records (a best score, a label you wrote) separately, also in this browser; you can clear those in your browser’s history settings.</p>
<p>Videos come from YouTube and do not load until you tap the play button. When you tap, YouTube’s cookie-free player (youtube-nocookie.com) opens; from that moment YouTube’s own rules apply.</p>
<p>The site is hosted on GitHub Pages and its domain is on Cloudflare. As with every website, these services keep technical records so that the page can reach you. We do not see who is looking.</p>
<p>The tools and workshops run in your browser; nothing you type into them is sent to us.</p>
<p>Questions and suggestions: <a href="mailto:herkeseegitimtek@gmail.com">herkeseegitimtek@gmail.com</a></p></article>
<aside class="yan-pano"><div class="tahta-liste"><p class="tl-b">Not on this site</p><ul class="cizik"><li>Cookies</li><li>Tracking that recognizes you</li><li>Ads</li><li>Account sign-up</li><li>Forms sent to us</li></ul></div>
<div class="not-kagit"><p class="tl-b">Kept in this browser</p><ul class="kalan-en"><li data-k="he-kapi"><b>“Three questions” choices</b><span></span></li><li data-k="he-son"><b>Date of last visit</b><span></span></li><li data-k="he-vapur"><b>Your ferry and instruments</b><span></span></li></ul><button type="button" class="dugme kir sil-not-en">Delete from this browser</button><p class="sil-durum" role="status"></p></div></aside></div>
</div></main>{_pv_alt}''')

# ---------- /en/are-you-sure/: dizi tanıtımı + No. 1 (Gençler dizisi). Kaynak: X paketi EN (gönderi metni). İngilizce video kimliği dosyada yok: video bağlantısı konmaz.
_AYS_TR = VBY.get("yd0bIYHHxEw")
_AYS_AC = "Can you spot the mistake in ChatGPT’s homework? All three sources are real. The paragraph cites Rosen and colleagues, 2011. The reference list gives 2013. Two different studies."
_yeni("/en/are-you-sure/", bas("Are You Sure? | Herkese Eğitim", _AYS_AC, "/en/are-you-sure/",
  sema=[{"@context":"https://schema.org","@type":"WebPage","name":"Are You Sure?","description":_AYS_AC,"inLanguage":"en","url":SITE+"/en/are-you-sure/"}],
  dil="en", alt=[("en", "/en/are-you-sure/"), ("tr", "/emin-misin/")]) + _EN_UST + f"""
<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Are You Sure?", None))}
<section class="en-pbas"><h1>Are You Sure?</h1>
<p>A series about checking the information you find while doing homework against its source.</p></section>
<div class="soz-sayfa"><article class="makale"><p style="font-weight:700;color:#9A1B15">Are You Sure? · No. 1</p><h2 style="margin-top:0">Can you spot the mistake in ChatGPT’s homework?</h2>
<p>All three sources are real. The paragraph cites Rosen and colleagues, 2011. The reference list gives 2013. Two different studies.</p>
{f'<p class="ats-trs"><a href="{video_sayfa(_AYS_TR)}" hreflang="tr">In Turkish: <span lang="tr">{E(_AYS_TR.get("kisa_ad"))}</span></a></p>' if _AYS_TR else ""}
<p class="ats-trs">A one-page card for checking AI answers: <a href="/en/outside-check/">The Outside Check</a></p></article></div>
<section class="soz-sayfa" style="margin-top:28px"><article class="makale"><h2 style="margin-top:0">The card</h2>
<p>Open, Find, Match. No source you opened, no repeat.</p>
<p><a href="/en/outside-check/"><img src="/en/outside-check/card.webp" alt="The Outside Check card: Open, Find, Match" width="1200" height="1600" loading="lazy" style="display:block;width:100%;max-width:320px;height:auto;border-radius:10px"></a></p>
<p class="ats-trs"><a href="/en/outside-check/">The Outside Check</a> · <a href="/kontrol/" hreflang="tr" lang="tr">Dış Kontrol</a></p>
<h2>The article</h2>
<p class="ats-trs"><a href="https://x.com/cincinosos/status/2131735954746417383">Read the article on X</a></p></article></section>
</div></main>{_EN_ALT}""")

# ---------- /kontrol/: Dış Kontrol. Yalnız metin; kartın görseli İngilizce olduğu için konmaz. Sayaç ve dış istek yok (CSP'den goatcounter çıkarılır).
_KON_AC = "Aç, Bul, Eşleştir. Açmadığın kaynaktan aktarma yok."
_kon = bas("Dış Kontrol | Herkese Eğitim", _KON_AC, "/kontrol/", ek_head=_OC_CSS) + ust_koyu() + f'''<main id="ana" class="sayfa"><div class="w"><p class="yol"><a class="eve" href="/" title="Ana sayfa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10M10 20v-6h4v6"/></svg>Ana sayfa</a> / Dış Kontrol</p>
<div class="oc"><h1>Dış Kontrol</h1>
<ul class="oc-adim"><li>Aç</li><li>Bul</li><li>Eşleştir</li></ul>
<p class="oc-kural">Açmadığın kaynaktan aktarma yok</p>
<p class="ats-trs">Kartın İngilizcesi: <a href="/en/outside-check/" hreflang="en" lang="en">The Outside Check</a></p>
<p class="ats-trs">Dizinin evi: <a href="/emin-misin/">Emin misin?</a></p></div></div></main>{ALT}'''
_kon = re.sub(r'<script data-goatcounter="[^"]*" async src="/assets/count.js"></script>', "", _kon)
_kon = _kon.replace(" Bu site çerez kullanmaz; ziyaretler kişisel veri toplanmadan sayılır. YouTube videoları siz dokunana kadar yüklenmez.", " Bu site çerez kullanmaz.").replace("Bu site çerez kullanmaz; ziyaretler kişisel veri toplanmadan sayılır. YouTube videoları siz dokunana kadar yüklenmez.", "Bu site çerez kullanmaz.")
_kon = _kon.replace(" https://herkeseegitim.goatcounter.com", "")
assert "goatcounter" not in _kon.lower() and "count.js" not in _kon and "ziyaretler" not in _kon, "Dış Kontrol sayfasında sayaç var"
_yeni("/kontrol/", _kon)

# ---------- /emin-misin/: Emin misin? dizisinin evi (g146; İdiye 12 Ara 22:05, X sohbeti 22:10). Bölümler, Dış Kontrol kartı, makale.
_EM_AC = "Ödev hazırlarken bulduğunuz bilgiyi kaynağından kontrol etmek. Bölümler, Dış Kontrol kartı ve makale."
_em_v = sorted([v for v in videolar if v.get("dizi") == "emin-misin"], key=lambda v: v.get("tarih") or "", reverse=True)
def _em_li(v):
    img = f'<img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="420" height="746" style="width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:10px;margin-bottom:12px">' if v.get("kapak_w") and v.get("dik") else ""
    return (f'<li><a href="{video_sayfa(v)}">{img}<small>{tarih_tr(v["tarih"])}</small><b>{E(v["kisa_ad"])}</b></a>'
            f'<a class="iy-yt" href="https://www.youtube.com/watch?v={E(v["id"])}">YouTube\'da aç</a></li>')
_yeni("/emin-misin/", sayfa("Emin misin? Ödevde bilgiyi kaynağından kontrol etmek | Herkese Eğitim", _EM_AC, "/emin-misin/",
    f'''<section class="en-pbas"><h1>Emin misin?</h1><p>Ödev hazırlarken bulduğunuz bilgiyi kaynağından kontrol etmek. Yapay zekânın cevabını sökün, kaynağı kendiniz açın.</p></section>
<ol class="soz-liste en-pl en-tw iy-liste">{"".join(_em_li(v) for v in _em_v)}</ol>
<section class="soz-sayfa" style="margin-top:28px"><article class="makale"><h2 style="margin-top:0">Dış Kontrol kartı</h2>
<p>Aç, Bul, Eşleştir. Açmadığın kaynaktan aktarma yok.</p>
<p><a href="/en/outside-check/" hreflang="en"><img src="/en/outside-check/card.webp" alt="Dış Kontrol kartının İngilizcesi: Open, Find, Match" width="1200" height="1600" loading="lazy" style="display:block;width:100%;max-width:320px;height:auto;border-radius:10px"></a></p>
<p class="ats-trs"><a href="/kontrol/">Dış Kontrol</a> · <a href="/en/outside-check/" hreflang="en" lang="en">The Outside Check</a></p>
<h2>Makale</h2>
<p class="ats-trs"><a href="https://x.com/cincinosos/status/2131735954746417383" lang="en">The Outside Check (İngilizce, X)</a></p>
<p class="ats-trs"><a href="/en/are-you-sure/" hreflang="en" lang="en">In English: Are You Sure?</a></p></article></section>''',
    [{"@context":"https://schema.org","@type":"CollectionPage","name":"Emin misin?","description":_EM_AC,"inLanguage":"tr","url":SITE+"/emin-misin/"}],
    " / Emin misin?", og=next((v["kapak_w"] for v in _em_v if v.get("kapak_w")), None),
    alt=[("tr", "/emin-misin/"), ("en", "/en/are-you-sure/")]))
