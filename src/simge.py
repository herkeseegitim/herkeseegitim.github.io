# Son geçiş: ekranda hizmetin adı yerine simgesi durur (İdiye 22 Ara). Gizlilik sayfaları, korunan Dış Kontrol sayfası ve bir videonun kendi adı dışarıda.
# Küçük eksikler de burada kapanır: iki sayfanın paylaşım resmi, 2050 Kazısı'nın "açılamadı" uyarısı.
OUT, KOK, SITE = B["OUT"], B["KOK"], B["SITE"]
import os, re, base64, hashlib
YT = ('<svg class="yt-s" viewBox="0 0 24 24" width="22" height="22" role="img" aria-label="YouTube" style="display:inline-block;width:1.35em;height:1.35em;min-width:0;margin:0 .3em 0 0;vertical-align:-.32em;flex:none">'
      '<rect x=".5" y="3.5" width="23" height="17" rx="4.8" fill="#e8001d"/><path d="M9.7 8.2v7.6L16.3 12z" fill="#fff"/></svg>')
YT_IC = YT.replace("margin:0 .3em 0 0", "margin:0 .2em 0 .25em")
YT_AK = YT.replace('fill="#e8001d"', 'fill="#fff"').replace('16.3 12z" fill="#fff"', '16.3 12z" fill="#e8001d"')  # koyu kırmızı düğmede tersi
DISARI = {"en/outside-check/index.html", "gizlilik/index.html", "en/privacy/index.html"}
DEGIS = [
  (">YouTube'da aç<", f">{YT}Aç<"), (">Open on YouTube<", f">{YT}Open<"),
  (">YouTube'da izleyin<", f">{YT}İzleyin<"), (">Watch on YouTube<", f">{YT}Watch<"),
  (">Videoyu YouTube'da izleyin<", f">{YT}Videoyu izleyin<"),
  (">Kısa videoyu YouTube'da izleyin<", f">{YT}Kısa videoyu izleyin<"),
  (">Watch the short video on YouTube<", f">{YT}Watch the short video<"),
  (">Watch the short video on YouTube (in Turkish)<", f">{YT}Watch the short video (in Turkish)<"),
  (" · YouTube'da açılır<", f" · {YT_IC}açılır<"), (" · opens on YouTube<", f" · opens on{YT_IC}<"),
  (">YouTube kanalında<", f">{YT}kanalımızda<"), (">YouTube channel<", f">{YT}channel<"),
  ("<b>YouTube</b>", f"<b>{YT}Videolar</b>"),
  (' · YouTube <a href="https://www.youtube.com/@egitimtek"', f' · {YT}<a href="https://www.youtube.com/@egitimtek"'),
  # müzenin çeviri sözlüğü: ekrandaki yeni yazıyla aynı anahtar
  ('"Kısa videoyu YouTube\'da izleyin": "Watch the short video on YouTube (in Turkish)"', '"Kısa videoyu izleyin": "Watch the short video (in Turkish)"'),
  # Bilinmeyen kutusunun betikle yazılan satırı
  ("İncelememizi istersen YouTube’da @egitimtek kanalına yorum olarak yaz.", "İncelememizi istersen @egitimtek video kanalımıza yorum olarak yaz."),
  ("leave a comment on the @egitimtek YouTube channel.", "leave a comment on our video channel, @egitimtek."),
]
def _ozet(b): return base64.b64encode(hashlib.sha256(b.encode("utf-8")).digest()).decode()
def _betikler(s):
    i, l = 0, []
    while True:
        a = s.find("<script", i)
        if a < 0: return l
        a = s.index(">", a) + 1; b = s.find("</script>", a)
        if b < 0: return l
        l.append(s[a:b]); i = b
sayim = 0
for _k, _d, _fs in os.walk(OUT):
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _p = os.path.join(_k, _f); _g = os.path.relpath(_p, OUT).replace(os.sep, "/")
        if _g in DISARI: continue
        _s = open(_p, encoding="utf-8", newline="").read(); _e = _s
        if "YouTube" not in _s: continue
        for a, b in DEGIS: _s = _s.replace(a, b)
        if _s == _e: continue
        if 'fl-yt' in _s or 'fl-nyt' in _s: _s = re.sub(r'(<a\b[^<>]{0,500}\bfl-n?yt\b[^<>]{0,500}>)' + re.escape(YT), lambda m: m.group(1) + YT_AK, _s)
        if "'sha256-" in _e[:8000]:  # betiği özetle tanınan sayfa: değişen betiğin özeti de yenilenir
            for x, y in zip(_betikler(_e), _betikler(_s)):
                if x != y and _ozet(x) in _s: _s = _s.replace(_ozet(x), _ozet(y))
        open(_p, "w", encoding="utf-8", newline="").write(_s); sayim += 1
print("simge konan sayfa:", sayim)

# paylaşılınca resimsiz çıkan iki sayfa: başlık, açıklama ve sitenin paylaşım resmi
def _og(yol, dil, ac, res):
    p = os.path.join(OUT, yol, "index.html"); s = open(p, encoding="utf-8", newline="").read(); assert "og:image" not in s[:s.index("</title>") + 3000], yol
    e = B["E"]; bas = s[s.index("<title>") + 7:s.index("</title>")]
    m = "" if '<meta name="description"' in s else f'<meta name="description" content="{e(ac)}">'
    m += (f'<meta property="og:type" content="website"><meta property="og:title" content="{bas}"><meta property="og:description" content="{e(ac)}"><meta property="og:url" content="{SITE}/{yol}/">'
          f'<meta property="og:image" content="{SITE}{res}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{"tr_TR" if dil == "tr" else "en_US"}"><meta name="twitter:card" content="summary_large_image">')
    assert os.path.exists(OUT + res), res
    open(p, "w", encoding="utf-8", newline="").write(s.replace("</title>", "</title>" + m, 1))
_og("ogretmenim", "tr", "Öğretmene hediye: adını yaz, kart açılsın, o ada özgü bir müzik kutusu şarkısı çalsın.", "/img/paylas-vapur-gecmis.png")
_og("en/holidays-around-the-world", "en", "A free classroom board quiz about winter holidays around the world. Teams take turns, and a right answer opens one square.", "/img/paylas-vapur-en.png")

# 2050 Kazısı: cihaz üç boyutlu görüntüyü açamazsa boş ekran yerine açık bir söz (Vapur'daki uyarı)
for yol, soz, don, ev in (("oyna/2050-kazisi", "Bu tarayıcı 3B sahneyi açamadı. Başka bir tarayıcıda deneyin.", "Ana sayfaya dönün", "/"),
                          ("en/play/2050-dig", "This browser could not open the 3D scene. Try another browser.", "Back to the home page", "/en/")):
    p = os.path.join(OUT, yol, "index.html"); s = open(p, encoding="utf-8", newline="").read(); assert "Content-Security-Policy" not in s[:s.index("</head>")] and "<body>" in s, yol
    b = ('<div id="nogl" role="alert" hidden style="position:fixed;inset:0;z-index:99;background:#0b1030;color:#fff;font:600 20px/1.5 system-ui,sans-serif;align-items:center;justify-content:center;flex-direction:column;gap:18px;padding:24px;text-align:center"><p style="margin:0;max-width:26em">'
         + soz + f'</p><a href="{ev}" style="color:#ffd02e;font-weight:700">' + don + '</a></div>'
         '<script>(function(){var g=null;try{var c=document.createElement("canvas");g=c.getContext("webgl2")||c.getContext("webgl");var k=g&&g.getExtension("WEBGL_lose_context");if(k)k.loseContext()}catch(e){}'
         'if(!g){var n=document.getElementById("nogl");n.hidden=false;n.style.display="flex"}})()</script>')
    open(p, "w", encoding="utf-8", newline="").write(s.replace("<body>", "<body>" + b, 1))
