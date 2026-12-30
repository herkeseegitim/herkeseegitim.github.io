# build.py'den exec ile çalışır (vitrin.py'den önce). İdiye 30 Ara: "hiç bilmeyen de hemen girince görmeli ve yükleyebilmeli".
# Üç Chrome eklentisinin (Sıcak Sandalye, Vitrin, ÇizTahta) kurulum bölümü: mağaza düğmesi, kurulum videosu, büyük numaralı adımlar. Adımlar videodakilerle birebir aynı sırada.
# Yeni video: data/kurulum/<ad>-<tr|en>.mp4 ve .webp (kapak). Dosya yoksa sayfada boş kutu görünmez.
_KU_D = os.path.join(KOK, "data", "kurulum")
shutil.copytree(_KU_D, os.path.join(OUT, "img", "kurulum"), dirs_exist_ok=True)
for _kf in ("kurulum.css", "kurulum.js"): shutil.copy(os.path.join(KOK, "src", _kf), os.path.join(OUT, "assets", _kf))
_ku_s = hashlib.md5(b"".join(open(os.path.join(KOK, "src", f), "rb").read() for f in ("kurulum.css", "kurulum.js"))).hexdigest()[:8]
KUR_CSS = f'<link rel="stylesheet" href="/assets/kurulum.css?v={_ku_s}">'
KUR_JS = f'<script src="/assets/kurulum.js?v={_ku_s}" defer></script>'
_KU_PUZ = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3.500a2 2 0 0 1 4 0V5h4a1.500 1.500 0 0 1 1.500 1.500V10H18a2.200 2.200 0 0 0 0 4.400h1.500V18a1.500 1.500 0 0 1-1.500 1.500h-3.600V18a2.200 2.200 0 0 0-4.400 0v1.500H6A1.500 1.500 0 0 1 4.500 18v-3.600H3.500a2.200 2.200 0 0 1 0-4.400h1V6.500A1.500 1.500 0 0 1 6 5h4z" fill="currentColor"/></svg>'
_KU_RAP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3h8v2l-1.500 1v5l3 3v2h-4.700L12 22l-.800-6H6.500v-2l3-3V6L8 5z" fill="currentColor"/></svg>'
_KU = {
 "sen": dict(uyari="Bilgisayarda, Chrome’da aç. Telefona kurulmaz. Ücretsiz.", dugme="Chrome’a ekle", kop="Bu sayfanın adresini kopyala", kopt="Kopyalandı. Bilgisayarında, Chrome’da aç.", tel="Telefondaysan adresi kopyala, bilgisayarında aç.",
   baslik="Üç tıkla kurulur", a1="Bu sayfadaki düğmeye bas. Chrome mağazası açılır.", mag="Mağaza sayfasını gör", a2="Mağazada <b>Chrome’a ekle</b> düğmesine bas.", a3="<b>Uzantıyı ekle</b> düğmesine bas. Kuruldu.", nerede="Kuruldu. Peki nerede?", n1="Yapboza bas, raptiyeye tıkla. Simgesi hep yukarıda dursun.", izle="Kurulum videosunu oynat", vid="Kurulum videosu", ch="Chrome’a ekle", uz="Uzantıyı ekle", ip="İptal", elle="Kopyalanmadı. Adres: "),
 "siz": dict(uyari="Bilgisayarda, Chrome’da açın. Telefona kurulmaz. Ücretsiz.", dugme="Chrome’a ekleyin", kop="Bu sayfanın adresini kopyalayın", kopt="Kopyalandı. Bilgisayarınızda, Chrome’da açın.", tel="Telefondaysanız adresi kopyalayın, bilgisayarınızda açın.",
   baslik="Üç tıkla kurulur", a1="Bu sayfadaki düğmeye basın. Chrome mağazası açılır.", mag="Mağaza sayfasını görün", a2="Mağazada <b>Chrome’a ekle</b> düğmesine basın.", a3="<b>Uzantıyı ekle</b> düğmesine basın. Kuruldu.", nerede="Kuruldu. Peki nerede?", n1="Yapboza basın, raptiyeye tıklayın. Simgesi hep yukarıda dursun.", izle="Kurulum videosunu oynatın", vid="Kurulum videosu", ch="Chrome’a ekle", uz="Uzantıyı ekle", ip="İptal", elle="Kopyalanmadı. Adres: "),
 "en": dict(uyari="Open this in Chrome on a computer. It can’t be installed on a phone. Free.", dugme="Add to Chrome", kop="Copy this page’s address", kopt="Copied. Open it in Chrome on your computer.", tel="On a phone? Copy the address and open it on your computer.",
   baslik="Three clicks to install", a1="Press the button on this page. The Chrome store opens.", mag="See the store page", a2="In the store, click <b>Add to Chrome</b>.", a3="Click <b>Add extension</b>. Done.", nerede="Installed. So where is it?", n1="Click the puzzle piece, then the pin. Now it stays at the top.", izle="Play the install video", vid="Install video", ch="Add to Chrome", uz="Add extension", ip="Cancel", elle="Couldn’t copy. Address: "),
}
def kurulum(ad, dosya, l, dil_kip, url, simge, sonra, h="h2", ust=""):
    """ad: eklentinin adı; dosya: data/kurulum kökü; dil_kip: sen/siz/en; sonra: kurulunca yapılacak ilk iş (HTML); ust: başlığın üstüne girecek HTML"""
    d = _KU[dil_kip]; vf = f"{dosya}-{l}"; var = os.path.exists(os.path.join(_KU_D, vf + ".mp4"))
    video = (f'<figure class="kur-v"><video controls playsinline preload="none" poster="/img/kurulum/{vf}.webp" width="1280" height="720" aria-label="{E(ad)}: {E(d["vid"])}" data-oynat="{E(d["izle"])}"><source src="/img/kurulum/{vf}.mp4" type="video/mp4"></video></figure>') if var else ""
    s = f'<img src="{simge}" alt="" width="40" height="40">'
    return f'''<section class="kur{"" if var else " kur-tek"}" lang="{l}">
<div class="kur-ust"><div class="kur-soz">{ust}<p class="kur-u">{d["uyari"]}</p>
<p class="kur-d"><a class="kur-m" href="{url}" target="_blank" rel="noopener"><span class="kur-g">{d["dugme"]}</span><span class="kur-c">{d["mag"]}</span></a><button type="button" class="kur-k" data-tamam="{E(d["kopt"])}" data-elle="{E(d["elle"])}" hidden>{d["kop"]}</button></p><p class="kur-t">{d["tel"]}</p><p class="kur-s" role="status"></p></div>{video}</div>
<{h} class="kur-b">{d["baslik"]}</{h}>
<ol class="kur-a"><li><i class="kur-r" aria-hidden="true"><span class="kr-c">{s}<u></u></span></i><p>{d["a1"]}</p></li>
<li><i class="kur-r" aria-hidden="true"><span class="kr-m">{s}<em>{d["ch"]}</em></span></i><p>{d["a2"]}</p></li>
<li><i class="kur-r" aria-hidden="true"><span class="kr-m kr-p"><em>{d["uz"]}</em><s>{d["ip"]}</s></span></i><p>{d["a3"]}</p></li></ol>
<div class="kur-n"><p><b>{d["nerede"]}</b> {d["n1"]}</p><i class="kur-r" aria-hidden="true"><span class="kr-y">{_KU_PUZ}</span><span class="kr-y kr-ac">{s}{_KU_RAP}</span></i><p>{sonra}</p></div>
</section>'''
def kur_ekle(h):
    """sayfaya stil ve betiği bir kez koyar"""
    assert h.count("</head>") == 1 and h.count("</body>") == 1 and "kurulum.css" not in h
    return h.replace("</head>", KUR_CSS + "</head>").replace("</body>", KUR_JS + "</body>")

KUR_SONRA = {
 ("sandalye","tr"): "<b>Sonra ne olur?</b> Yarım saat oturunca gelir, kalk diye söylenir. Toplantıdaysan simgesine tıkla, sustur.",
 ("sandalye","en"): "<b>What happens next?</b> Half an hour in, it shows up to get you moving. In a meeting? Click its icon and hush it.",
 ("vitrin","tr"): "<b>Şimdi gönderilerinizi getirin.</b> X’te Kaydedilenler (Yer İşaretleri) sayfasını açın, “Tümünü Vitrin’e al” düğmesine basın.",
 ("vitrin","en"): "<b>Now bring your posts in.</b> Open your Bookmarks page on X and click “Add all to Vitrin”.",
 ("ciztahta","tr"): "<b>Şimdi açın.</b> Bir sayfa açın, simgesine tıklayın, çizmeye başlayın.",
 ("ciztahta","en"): "<b>Now open it.</b> Open a page, click the icon and start drawing.",
}
# ---- Sıcak Sandalye ve Grumpy Chair: tek dosyalık sayfaların yalnız sitedeki kopyası. İlk ekran kurulum olur, tanıtım cümlesi ve büyük resim hemen altına iner; metin eksilmez.
def kur_sandalye():
    for _kyol, _kl, _kad, _kkip in (("sicak-sandalye","tr","Sıcak Sandalye","sen"), ("en/grumpy-chair","en","Grumpy Chair","en")):
        _kp = os.path.join(OUT, _kyol, "index.html"); _khtml = open(_kp, encoding="utf-8").read()
        _km = re.search(r'<section class="bas"><div class="ic">\n<div class="soz">\n(<h1.*?</h1>)\n(<p class="slogan">.*?</p>)\n(<p>.*?</p>)\n\n<p class="magaza"><a class="dugme" href="([^"]+)".*?</p>\n\n<p class="kucuk">.*?</p>\n</div>\n(<div class="pen">.*?</div>)\n</div></section>\n\n<!-- VIDEO YERI.*?-->', _khtml, re.S)
        assert _km, _kyol + ": kurulum bölümünün yeri değişmiş"
        _blok = kurulum(_kad, "sicak-sandalye", _kl, _kkip, _km.group(4), "/img/sicak-sandalye/sicak-sandalye-simge.png", KUR_SONRA["sandalye",_kl], ust=_km.group(1)+_km.group(2))
        _yeni_b = f'<section class="bas kur-bas"><div class="ic">\n{_blok}\n</div></section>\n<section class="bolum"><div class="ic top kur-tan"><div><p>{_km.group(3)[3:]}</div>\n{_km.group(5)}</div></section>'
        _khtml = _khtml[:_km.start()] + _yeni_b + _khtml[_km.end():]
        _khtml = _khtml.replace("</head>", "<style>.kur-bas .ic{display:block;padding-top:6px;padding-bottom:30px}.kur-bas .kur{margin:0}.kur-bas .slogan{font-size:clamp(30px,3.5vw,46px);margin:10px 0 0}.kur-bas .kur-v{box-shadow:0 0 0 3px var(--ink)}.kur-bas .kur-b{font-family:Baloo,BalooEk,system-ui,sans-serif;margin-top:16px}.kur-tan{grid-template-columns:minmax(0,1fr) 320px}.kur-tan>div>p{font-size:24px;line-height:1.45;margin:0!important}.kur-tan .pen{max-width:320px}@media(max-width:760px){.kur-tan{max-width:none;grid-template-columns:minmax(0,1fr)}.kur-tan .pen{max-width:min(320px,100%)}.kur-tan>div>p{font-size:20px}}</style></head>", 1)
        assert "kur-tan{" in _khtml
        open(_kp, "w", encoding="utf-8").write(kur_ekle(_khtml))
