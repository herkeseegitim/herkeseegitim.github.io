# build.py içinden exec ile çalışır (g192, KARAR #265, İdiye 26 Ara 09:08-09:16): Seri filmler.
# Veri data/filmler.json. Film sitede oynatılmaz: kart ve düğme doğrudan YouTube'a, liste içinde açılır (watch?v=..&list=..); izlenme YouTube'a sayılır.
# Saat kapısı (Europe/Istanbul, "acilis"): derleme anında saati geçmiş film açık basılır; gelmemiş film kapalı basılır (kapak, soru, bağlantı yok; açık hâli <template> içinde)
# ve sayfadaki küçük betik (FL_JS) saati gelince kendiliğinden açar. Betik g154 yy_ekle kalıbında: yalnız film öğesi olan sayfaya girer, CSP'ye özeti eklenir; site.js değişmez.
# İngilizce: en.youtube dolu film (ya da en.slug + en.acilis dolu, kimlik bekleyen film: kapalı kalır) İngilizce sayfaya girer. Hiçbiri dolu değilse /en/films/, İngilizce ana sayfa kartı ve hreflang üretilmez.
FILM_VERI = json.load(open(os.path.join(KOK, "data", "filmler.json"), encoding="utf-8"))
FILM_LISTE = FILM_VERI["liste"]; FILM_EN_LISTE = FILM_VERI.get("en_liste") or ""
assert re.fullmatch(r"[A-Za-z0-9_-]{6,40}", FILM_LISTE) and (not FILM_EN_LISTE or re.fullmatch(r"[A-Za-z0-9_-]{6,40}", FILM_EN_LISTE)), "filmler.json: liste"
FILMLER = sorted(FILM_VERI["filmler"], key=lambda f: f["acilis"])
for _f in FILMLER:
    assert re.fullmatch(r"[a-z0-9-]{3,60}", _f["slug"]), ("filmler.json slug", _f.get("slug"))
    assert re.fullmatch(r"[A-Za-z0-9_-]{11}", _f["youtube"]), ("filmler.json youtube", _f["slug"])
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", _f["acilis"]), ("filmler.json acilis", _f["slug"])
    assert _f["dizi"].strip() and _f["soru"].strip() and _f["youtube_baslik"].strip() and float(_f["sure_sn"]) > 0, ("filmler.json eksik", _f["slug"])
    assert os.path.exists(os.path.join(KOK, "data", _f["kapak"])), ("filmler.json kapak yok", _f["slug"])
    _e = _f.setdefault("en", {})
    for _k in ("youtube", "baslik", "soru", "kapak"): _e[_k] = (_e.get(_k) or "").strip()
    assert not _e["youtube"] or re.fullmatch(r"[A-Za-z0-9_-]{5,20}", _e["youtube"]), ("filmler.json en.youtube", _f["slug"])
    if _e["youtube"]: assert _e["baslik"] and _e["soru"], ("filmler.json: en.youtube dolu, en.baslik ve en.soru boş olamaz", _f["slug"])
    assert not _e["kapak"] or os.path.exists(os.path.join(KOK, "data", _e["kapak"])), ("filmler.json en.kapak yok", _f["slug"])
    assert "sure_sn" not in _e or float(_e["sure_sn"]) > 0, ("filmler.json en.sure_sn", _f["slug"])
    # k56 (#274): EN kendi açılış saati ve İngilizce kısa adı alabilir; yoksa Türkçesi kullanılır
    assert "acilis" not in _e or re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", _e["acilis"]), ("filmler.json en.acilis", _f["slug"])
    assert "slug" not in _e or re.fullmatch(r"[a-z0-9-]{3,60}", _e["slug"]), ("filmler.json en.slug", _f["slug"])
assert len({f["slug"] for f in FILMLER}) == len(FILMLER), "filmler.json: slug tekrar"
# g207: kimliği henüz olmayan film (en.slug + en.acilis dolu, en.youtube boş): sayfası yaşar, kapalı basılır, saati gelse de açılmaz
FILM_EN = [f for f in FILMLER if f["en"]["youtube"] or (f["en"].get("slug") and f["en"].get("acilis"))]
assert all(f["en"]["baslik"] and f["en"]["soru"] for f in FILM_EN), "filmler.json: en.baslik ve en.soru boş olamaz"
assert len({f["en"].get("slug") or f["slug"] for f in FILM_EN}) == len(FILM_EN), "filmler.json: en.slug tekrar"

def fl_acik(f): return f["acilis"] <= _an  # _an: derleme saati (SIMDI ya da şimdi, İstanbul)
def fl_en_ac(f): return f["en"].get("acilis") or f["acilis"]  # k56: EN açılış saati
def fl_en_acik(f): return bool(f["en"]["youtube"]) and fl_en_ac(f) <= _an
# g207: en.kanal "mff" = My Finch Films yüklemesi; @egitimtek'in listesi (en_liste) eklenmez
def fl_en_yt(f): return fl_yt(f["en"]["youtube"], "" if f["en"].get("kanal") == "mff" else FILM_EN_LISTE)
# g207: "tur": "kisa" = tek kısa film (seri değil)
def fl_tur(f, en=False): return ("Animated short film" if en else "Kısa film") if f.get("tur") == "kisa" else ("14 episodes, one film" if en else "14 bölüm, tek film")
def fl_ust(f, en=False): return fl_tur(f, en) if f.get("tur") == "kisa" else ("New series · " if en else "Yeni seri · ") + fl_tur(f, en)
def fl_yt(i, liste): return f"https://www.youtube.com/watch?v={i}" + (f"&list={liste}" if liste else "")
def fl_tarih(t): return f"{int(t[8:10])} {AYLAR[int(t[5:7])-1]}, {t[11:13]}.{t[14:16]}"
_AY_EN_F = ["January","February","March","April","May","June","July","August","September","October","November","December"]
def fl_tarih_en(t):
    h, m = int(t[11:13]), t[14:16]
    return f"{int(t[8:10])} {_AY_EN_F[int(t[5:7])-1]}, {h % 12 or 12}{'' if m == '00' else ':' + m} {'pm' if h >= 12 else 'am'}"
def fl_sure(s, en=False): s = int(float(s)); return f"{s//60} min {s%60} s" if en else f"{s//60} dk {s%60} sn"
def fl_sure_h(s, en=False): return f'<span class="fl-sr">{fl_sure(s, en)}</span>'  # kör bakış 2: süre tek parça, alt satıra bölünmez
def fl_iso_sure(s): s = int(float(s)); return f"PT{s//60}M{s%60}S"

# ---- görseller: kart 640 webp, sayfa 960 webp (resim() kalıbı); paylaşım 1200x630 jpg: kapak kırpılmaz, 1120x630'a ölçeklenir, iki yanı kapağın bulanık hâliyle dolar
from PIL import ImageFilter
OG_UST = {"emekli-esyalar": 8}  # başlık kutusu üst kenara yakın: üstten 8 px kırpılır
def fl_og(kaynak, ad):
    im = Image.open(os.path.join(KOK, "data", kaynak)).convert("RGB")
    # k54 düzeltme 4: yanlar kapağın kendi kenar rengiyle dolar (her satırda kenar pikseli uzar); gri bulanık şerit yok
    on = im.copy(); on.thumbnail((1200, 630), Image.LANCZOS)
    x0, y0 = (1200 - on.width) // 2, (630 - on.height) // 2
    zemin = Image.new("RGB", (1200, 630), on.getpixel((0, on.height // 2)))
    def _desenli(x):
        g = list(on.crop((x, 0, x + 1, on.height)).convert("L").getdata())
        return sum(abs(g[i + 1] - g[i]) for i in range(len(g) - 1)) / len(g) > 5
    if x0 > 0 and (_desenli(1) or _desenli(on.width - 2)):  # desenli kenar (doğrulayıcı g192b): yan dolgu yerine genişliğe ölçeklenir, üstten/alttan az kırpılır; yazı ve yüz kesilmez
        b = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        ust = OG_UST.get(os.path.basename(kaynak).rsplit(".", 1)[0], (b.height - 630) // 2)
        b.crop((0, ust, 1200, ust + 630)).save(os.path.join(OUT, "img", ad + ".jpg"), quality=86, optimize=True, progressive=True)
        return f"/img/{ad}.jpg"
    if x0 > 0:
        def _kenar(x):  # düz kenarda çizgiler aynen uzar; desenli kenarda (dikey değişim > 5) yumuşak dikey renk geçişi olur, çizgi çizgi uzamaz
            k = on.crop((x, 0, x + 1, on.height)); g = list(k.convert("L").getdata())
            return k.filter(ImageFilter.GaussianBlur(90)) if sum(abs(g[i + 1] - g[i]) for i in range(len(g) - 1)) / len(g) > 5 else k
        sol, sag = _kenar(1), _kenar(on.width - 2)
        zemin.paste(sol.resize((x0 + 1, on.height)), (0, y0)); zemin.paste(sag.resize((1200 - x0 - on.width + 1, on.height)), (x0 + on.width - 1, y0))
    zemin.paste(on, (x0, y0))
    zemin.save(os.path.join(OUT, "img", ad + ".jpg"), quality=86, optimize=True, progressive=True)
    return f"/img/{ad}.jpg"
for _f in FILMLER:
    _f["k640"] = resim(_f["kapak"], "film-" + _f["slug"], 640)
    _f["k960"] = resim(_f["kapak"], "film-" + _f["slug"] + "-b", 960)
    _f["og"] = fl_og(_f["kapak"], "film-" + _f["slug"] + "-og"); OG_BOYLU.add(_f["og"])
    if _f in FILM_EN:
        _f["en"]["k640"] = resim(_f["en"]["kapak"], "film-en-" + _f["slug"], 640) if _f["en"]["kapak"] else None
        _f["en"]["k960"] = resim(_f["en"]["kapak"], "film-en-" + _f["slug"] + "-b", 960) if _f["en"]["kapak"] else None
        _f["en"]["og"] = fl_og(_f["en"]["kapak"], "film-en-" + _f["slug"] + "-og") if _f["en"]["kapak"] else None
        if _f["en"]["og"]: OG_BOYLU.add(_f["en"]["og"])
shutil.copy(os.path.join(KOK, "data", "filmler", "filmler-onizleme.jpg"), os.path.join(OUT, "img", "filmler-onizleme.jpg")); OG_BOYLU.add("/img/filmler-onizleme.jpg")
if FILM_EN: shutil.copy(os.path.join(KOK, "data", "filmler", "films-preview-en.jpg"), os.path.join(OUT, "img", "films-preview-en.jpg")); OG_BOYLU.add("/img/films-preview-en.jpg")

# ---- sayfadaki betik: zaman(), cikti() site.js araç şeridindekinin aynısı (İstanbul saati, UTC+3). Saat gelince [data-fl] öğesi kendi <template>'iyle yer değiştirir;
# ana sayfa kartı ([data-fl-ana]) saati gelmiş en son filmin şablonuna geçer. Paylaş: adres panoya; olmazsa adres seçili kutuda görünür (alert yok).
FL_JS = ('/*fl*/(function(){var bugun,saat;function zaman(t){return t?(t.length>10?t:t+"T00:00"):"";}function cikti(t){return !t||zaman(t)<=bugun+"T"+saat;}'
  'function f(){var s=new Date(Date.now()+3*36e5).toISOString();bugun=s.slice(0,10);saat=s.slice(11,16);'
  '[].forEach.call(document.querySelectorAll("[data-fl]"),function(e){var t=e.querySelector("template");if(!t||!cikti(e.getAttribute("data-yayin")))return;'
  'var c=t.content.cloneNode(true);while(e.firstChild)e.removeChild(e.firstChild);e.appendChild(c);e.classList.remove("fl-kapali");e.removeAttribute("data-fl");});'
  '[].forEach.call(document.querySelectorAll("[data-fl-ana]"),function(k){var ts=k.querySelectorAll("template[data-yayin]"),i=-1,j;for(j=0;j<ts.length;j++)if(cikti(ts[j].getAttribute("data-yayin")))i=j;'
  'if(i<0||String(i)===k.getAttribute("data-fl-i"))return;[].slice.call(k.childNodes).forEach(function(n){if(n.nodeName!=="TEMPLATE")k.removeChild(n);});'
  'k.insertBefore(ts[i].content.cloneNode(true),k.firstChild);k.setAttribute("data-fl-i",String(i));k.classList.remove("fl-bekle");});}'
  'f();setInterval(f,30000);'
  'document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-fl-pay]");if(!b)return;var u=b.getAttribute("data-fl-pay"),z=b.getAttribute("data-fl-yazi");'
  'function goster(){var p=b.parentNode,i=p.querySelector(".fl-adr");if(!i){var l=document.createElement("label");l.className="fl-kop";var y=document.createElement("span");y.textContent=b.getAttribute("data-fl-kop");i=document.createElement("textarea");i.className="fl-adr";i.readOnly=true;i.rows=2;i.spellcheck=false;i.value=u;l.appendChild(y);l.appendChild(i);p.appendChild(l);}i.focus();i.select();i.scrollTop=0;}'
  'if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(function(){b.textContent=b.getAttribute("data-fl-ok");setTimeout(function(){b.textContent=z;},2500);},goster);}else goster();});})();')
FL_EK = '<script>' + FL_JS + '</script>'
def fl_ekle(h):  # yy_ekle'nin eşi: film öğesi olan sayfaya betik ve CSP özeti; öbür sayfalar bayt bayt aynı
    if " data-fl" not in h or "/*fl*/" in h: return h
    if FILM_NOT and FILM_NOT in h and 'fl-not fl-mob' not in h and h.count('<div class="ara gir"') == 1:  # k54: telefon kopyası aramanın üstüne
        h = h.replace('<div class="ara gir"', FILM_NOT.replace('<div class="fl-not', '<div class="fl-not fl-mob', 1) + '\n<div class="ara gir"', 1)
    _a, _b, _c = h.rpartition("</body>"); assert _b, "filmler: </body> yok"; h = _a + FL_EK + _b + _c
    if "Content-Security-Policy" in h:
        assert "script-src 'self' " in h, "filmler: CSP script-src bulunamadı"
        h = h.replace("script-src 'self' ", "script-src 'self' 'sha256-" + base64.b64encode(hashlib.sha256(FL_JS.encode()).digest()).decode() + "' ", 1)
    return h

# ---- biçim: yalnız film öğesi olan sayfaların başında (site.css değişmez, bütün sayfaların ?v= damgası aynı kalır)
FL_CSS = ("<style>"
  ".fl-liste{align-items:start}.fl-k{display:flex;flex-direction:column}.fl-k img{flex:none;height:auto}.fl-k .fl-a b{font-size:21px;line-height:1.2}.fl-sr{white-space:nowrap}"
  ".fl-k:not(.fl-kapali){background:var(--kag);border:2px solid var(--mur);border-radius:16px;padding:14px;box-shadow:5px 5px 0 var(--tur)}.fl-k:not(.fl-kapali):has(.fl-a:hover){box-shadow:7px 7px 0 var(--kir)}"
  ".kart.fl-k a.fl-a{height:auto;background:none;border:0;border-radius:0;padding:0;box-shadow:none}.kart.fl-k a.fl-a:hover{box-shadow:none}.kart.fl-k a.fl-a:hover b{text-decoration:underline;text-underline-offset:3px}"
  ".fl-pay{display:flex;flex-wrap:wrap;align-items:center;gap:8px 6px;margin-top:10px}.kart.fl-k a.fl-yt{display:inline-flex;flex-direction:row;align-items:center;justify-content:center;height:auto;min-height:40px;background:#9A1B15;color:#FFF4DE;border:0;border-radius:999px;padding:5px 10px;font-size:14px;font-weight:700;box-shadow:none;text-decoration:none}.kart.fl-k a.fl-yt:hover{background:#2A1C10;box-shadow:none}"
  ".fl-pay button{font:inherit;font-size:14px;font-weight:700;background:none;border:2px solid var(--mur);border-radius:999px;padding:5px 10px;color:var(--mur);cursor:pointer;min-height:40px}"
  ".fl-pay button:hover{background:var(--cet)}.fl-kop{flex:1 0 100%;display:flex;flex-direction:column;gap:4px;margin-top:2px}.kart .fl-kop span{font-size:14px;font-weight:700;color:var(--mur)}"
  ".fl-adr{display:block;box-sizing:border-box;width:100%;font:inherit;font-size:14px;line-height:1.35;resize:none;overflow:hidden;word-break:break-all;padding:6px 8px;border:2px solid var(--mur);border-radius:8px;background:#fff;color:var(--mur)}"
  ".fl-kapali{background:var(--kag);border:2px dashed var(--sol);border-radius:16px;padding:14px;gap:6px}.fl-kapali>b{font-size:20px}.fl-kapali>span:not(.fl-bos){color:var(--sol);font-size:16px}"
  ".fl-bos{display:flex;flex-direction:column;justify-content:center;align-items:center;aspect-ratio:16/9;border-radius:8px;margin-bottom:6px;background:repeating-linear-gradient(90deg,#2A2420 0 22px,#3A322C 22px 26px);color:#FFF4DE}"
  ".fl-k .fl-bos,.fl-sayfa .fl-bos{color:#FFF4DE}.fl-bos i{font-style:normal;font-size:24px;font-weight:800;line-height:1.1}.fl-bos i+i{font-size:18px;font-weight:600;color:var(--cet)}"
  ".fl-giris{font-size:19px;max-width:60ch;color:var(--yum);margin:0 0 26px}"
  ".fl-sayfa{max-width:860px}.fl-sayfa .fl-dz{font-weight:700;color:#9A1B15;margin:0 0 6px}.fl-sayfa h1{margin:0 0 18px}.fl-sayfa .fl-kp{display:block;border:2px solid var(--mur);border-radius:14px;overflow:hidden;box-shadow:6px 6px 0 var(--tur)}"
  ".fl-sayfa .fl-kp img{display:block;width:100%;height:auto;aspect-ratio:16/9}.fl-sayfa .fl-bos{border-radius:14px;max-width:520px}.fl-sayfa .fl-bil{color:var(--sol);margin:14px 0 0}"
  ".fl-eyl{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}"
  # masaüstü: kapak solda, başlık + soru + düğme sağda (kapaksız EN sayfa tek sütun kalır)
  "@media (min-width:901px){.fl-sayfa:has(>.fl-kp,>.fl-bos){max-width:none;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);grid-template-rows:auto auto auto auto 1fr;column-gap:44px;align-items:start}"
  ".fl-sayfa:has(>.fl-kp,>.fl-bos)>.fl-kp,.fl-sayfa:has(>.fl-kp,>.fl-bos)>.fl-bos{grid-column:1;grid-row:1/span 5;max-width:none}.fl-sayfa:has(>.fl-kp,>.fl-bos)>*:not(.fl-kp):not(.fl-bos){grid-column:2}"
  ".fl-sayfa:has(>.fl-kp,>.fl-bos)>.fl-dz{grid-row:1}.fl-sayfa:has(>.fl-kp,>.fl-bos)>h1{grid-row:2}.fl-sayfa:has(>.fl-kp,>.fl-bos)>.fl-bil{grid-row:3;margin-top:0}.fl-sayfa:has(>.fl-kp,>.fl-bos)>.fl-eyl{grid-row:4}}"
  "</style>")
FL_ANA_CSS = ("<style>"
  ".fl-not{position:relative;display:grid;grid-template-columns:136px 1fr;grid-auto-rows:min-content;gap:2px 14px;align-content:center;padding:12px;background:var(--cet);color:var(--mur);box-shadow:0 10px 0 rgba(0,0,0,.4);transform:rotate(-1deg)}"
  ".fl-not .fl-nres{grid-row:1/span 4;align-self:center;display:block}.fl-not .fl-nres img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:4px;margin:0}"
  ".fl-not .fl-nbos{display:flex;flex-direction:column;justify-content:center;align-items:center;aspect-ratio:16/9;border-radius:4px;background:#2A1C10;color:#FFF4DE;line-height:1.15}"
  ".fl-not .fl-nbos i{font-style:normal;font-weight:800;font-size:15px}.fl-not .fl-nbos i+i{color:var(--cet);font-weight:700}"
  # 21:00 öncesi: tarih düz yazı (kutu, zemin yok; düğmeye benzemez)
  ".fl-bekle>.fl-nbos{align-items:flex-start;background:none;border-radius:0;padding-left:4px;color:var(--mur);cursor:default}.fl-bekle>.fl-nbos i{font-size:19px}.fl-bekle>.fl-nbos i+i{color:#9A1B15;font-size:17px}"
  ".fl-not small{display:block;font-size:15px;font-weight:700;color:#9A1B15}.fl-not b{display:block;font-size:20px;line-height:1.15;margin:0}"
  ".fl-not em{font-style:normal;font-size:14px;color:var(--yum)}"
  ".fl-not .fl-neyl{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;margin-top:6px}"
  ".fl-not .fl-nyt{background:#9A1B15;color:#FFF4DE;border-radius:999px;padding:4px 12px;font-size:14.5px;font-weight:700;text-decoration:none;white-space:nowrap}.fl-not .fl-nyt:hover{background:#2A1C10}"
  ".fl-not .fl-nhep{font-size:14.5px;font-weight:700;color:var(--mur);text-decoration:underline;text-underline-offset:3px;white-space:nowrap}"
  ".fl-not a:focus-visible{outline:3px solid var(--mur);outline-offset:2px}"
  # yığında yedi öğe (film kartı + altı kart): masaüstünde kartlar biraz daha incelir
  "@media (min-width:1001px){.cuma-grup:has(>.fl-not){gap:8px;top:52%}.cuma-grup:has(>.fl-not) .cuma-not{padding:6px 12px;grid-template-columns:96px 1fr;gap:0 14px}"
  ".cuma-grup:has(>.fl-not) .cuma-not small{font-size:13px}.cuma-grup:has(>.fl-not) .cuma-not b{font-size:16.5px}.cuma-grup:has(>.fl-not) .cuma-not span{font-size:13px;line-height:1.22}"
  ".cuma-grup .fl-not{padding:9px 12px;grid-template-columns:150px 1fr}.cuma-grup .fl-not b{font-size:18.5px}}"
  "@media (min-width:901px) and (max-width:1240px){.cuma-grup .fl-not{grid-template-columns:120px 1fr}.cuma-grup .fl-not em{display:none}}"
  "@media (min-width:901px) and (max-height:760px){.cuma-grup:has(>.fl-not){gap:6px;top:55%}.cuma-grup:has(>.fl-not) .cuma-not span:not(.bul){display:none}.cuma-grup:has(>.fl-not) .cuma-not{grid-template-columns:84px 1fr}.cuma-grup .fl-not em{display:none}}"
  "@media (max-width:900px){.cuma-grup .fl-not,.yazi .fl-mob{grid-column:1/-1;margin:0;grid-template-columns:minmax(0,48%) 1fr;gap:0 12px;align-items:center;padding:8px 8px 10px;transform:rotate(.6deg)}"
  ".cuma-grup .fl-not small,.yazi .fl-mob small{font-size:12.5px;line-height:1.2}.cuma-grup .fl-not b,.yazi .fl-mob b{font-size:16.5px;margin-top:2px}.cuma-grup .fl-not em,.yazi .fl-mob em{font-size:13px}.cuma-grup .fl-not .fl-neyl,.yazi .fl-mob .fl-neyl{gap:6px 10px}}"
  # k54 düzeltme 1: telefonda film kartı arama kutusunun üstünde (ilk ekranda bütün); yığındaki eşi telefonda gizli, masaüstü aynen
  ".yazi .fl-mob{display:none}@media (max-width:900px){.yazi .fl-mob{display:grid;margin:12px 4px 22px}.cuma-grup>.fl-not{display:none}}"
  "</style>")

# ---- parçalar
def _fl_bos(t, en=False):
    if en: return f'<span class="fl-bos" aria-hidden="true"><i>{E(fl_tarih_en(t).split(", ")[0])}</i><i>{E(fl_tarih_en(t).split(", ")[1])}</i></span>'
    return f'<span class="fl-bos" aria-hidden="true"><i>{E(fl_tarih(t).split(", ")[0])}</i><i>{E(fl_tarih(t).split(", ")[1])}</i></span>'
def fl_sayfa_yol(f): return f"/filmler/{f['slug']}/"
def fl_en_yol(f): return f"/en/films/{f['en'].get('slug') or f['slug']}/"
def _fl_kart_acik(f):
    yt = fl_yt(f["youtube"], FILM_LISTE)
    return (f'<a class="fl-a" href="{E(yt)}" aria-label="{E(f["soru"])} {E(f["dizi"])}, YouTube\'da yeni sekmede açılır">'
      + (f'<img src="{f["k640"]}" alt="" loading="lazy" width="640" height="360">' if f.get("k640") else "")
      + f'<b>{E(f["soru"])}</b><span>{E(f["dizi"])} · {fl_sure_h(f["sure_sn"])}</span></a>'
      f'<div class="fl-pay"><a class="fl-yt" href="{E(yt)}">YouTube\'da izleyin</a><button type="button" data-fl-pay="{SITE}{fl_sayfa_yol(f)}" data-fl-yazi="Paylaş" data-fl-ok="Adres kopyalandı" data-fl-ad="Paylaşım adresi" data-fl-kop="Adresi kopyalayın">Paylaş</button></div>')
def fl_kart(f):
    if fl_acik(f): return f'<li class="kart fl-k" id="f-{f["slug"]}">{_fl_kart_acik(f)}</li>'
    return (f'<li class="kart fl-k fl-kapali" id="f-{f["slug"]}" data-fl data-yayin="{f["acilis"]}" data-href="{E(fl_yt(f["youtube"], FILM_LISTE))}" data-kapak="{f.get("k640") or ""}">'
      f'{_fl_bos(f["acilis"])}<b>{E(f["dizi"])}</b><span>Açılış: {fl_tarih(f["acilis"])}</span><template>{_fl_kart_acik(f)}</template></li>')
def _fl_kart_acik_en(f):
    e = f["en"]; yt = fl_en_yt(f)
    return (f'<a class="fl-a" href="{E(yt)}" aria-label="{E(e["soru"])}, opens YouTube in a new tab">'
      + (f'<img src="{e["k640"]}" alt="" loading="lazy" width="640" height="360">' if e.get("k640") else f'<span class="kart-soru">{E(e["soru"])}</span>')
      + f'<b>{E(e["soru"])}</b><span>{E(e["dizi"]) + " · " if e.get("dizi") else ""}{fl_sure_h(f["en"].get("sure_sn") or f["sure_sn"], True)}</span></a>'
      f'<div class="fl-pay"><a class="fl-yt" href="{E(yt)}">Watch on YouTube</a><button type="button" data-fl-pay="{SITE}{fl_en_yol(f)}" data-fl-yazi="Share" data-fl-ok="Link copied" data-fl-ad="Link to share" data-fl-kop="Copy the link">Share</button></div>')
def fl_kart_en(f):
    if fl_en_acik(f): return f'<li class="kart fl-k" id="f-{f["slug"]}">{_fl_kart_acik_en(f)}</li>'
    if not f["en"]["youtube"]:  # g207: kimlik bekliyor; betik açmaz
        return (f'<li class="kart fl-k fl-kapali" id="f-{f["slug"]}">{_fl_bos(fl_en_ac(f), True)}<b>{E(f["en"].get("dizi") or "New film")}</b>'
          f'<span>Opens {fl_tarih_en(fl_en_ac(f))}, Istanbul time</span></li>')
    return (f'<li class="kart fl-k fl-kapali" id="f-{f["slug"]}" data-fl data-yayin="{fl_en_ac(f)}" data-href="{E(fl_en_yt(f))}" data-kapak="{f["en"].get("k640") or ""}">'
      f'{_fl_bos(fl_en_ac(f), True)}<b>{E(f["en"].get("dizi") or "New film")}</b><span>Opens {fl_tarih_en(fl_en_ac(f))}, Istanbul time</span><template>{_fl_kart_acik_en(f)}</template></li>')

# ---- ana sayfa kartı: saati gelmiş en son film; hiçbiri gelmediyse ilk filmin adı ve açılış saati (kapak ve YouTube bağlantısı yok)
def _fl_ana_ic(f, en=False):
    if en:
        e = f["en"]; yt = fl_en_yt(f)
        res = f'<a class="fl-nres" href="{E(yt)}" tabindex="-1" aria-hidden="true">' + (f'<img src="{e["k640"]}" alt="">' if e.get("k640") else f'<span class="fl-nbos"><i>{E(e["soru"])}</i></span>') + '</a>'
        return (res + f'<small>{fl_ust(f, True)}</small><b>{E(e["soru"])}</b>' + (f'<em>{E(e["dizi"])}</em>' if e.get("dizi") else '') +
          f'<div class="fl-neyl"><a class="fl-nyt" href="{E(yt)}">Watch on YouTube</a><a class="fl-nhep" href="/en/films/">All films</a></div>')
    yt = fl_yt(f["youtube"], FILM_LISTE)
    return (f'<a class="fl-nres" href="{E(yt)}" tabindex="-1" aria-hidden="true"><img src="{f["k640"]}" alt=""></a>'
      f'<small>{fl_ust(f)}</small><b>{E(f["soru"])}</b><em>{E(f["dizi"])}</em>'
      f'<div class="fl-neyl"><a class="fl-nyt" href="{E(yt)}">YouTube\'da izleyin</a><a class="fl-nhep" href="/filmler/">Bütün filmler</a></div>')
def fl_ek_de(t):  # "21.00'de", "20.30'da": saatin okunuşuna göre bulunma eki
    h, m = int(t[11:13]), int(t[14:16]); n = m or h
    if n % 10: return ["", "de", "de", "te", "te", "te", "da", "de", "de", "da"][n % 10]
    return {10: "da", 20: "de", 30: "da", 40: "ta", 50: "de"}.get(n, "da")
def _fl_ana_bekle(f, en=False):
    if en:
        return (f'<span class="fl-nres fl-nbos" aria-hidden="true"><i>{E(fl_tarih_en(fl_en_ac(f)).split(", ")[0])}</i><i>{E(fl_tarih_en(fl_en_ac(f)).split(", ")[1])}</i></span>'
          f'<small>{fl_ust(f, True)}</small><b>The first film opens {E(fl_tarih_en(fl_en_ac(f)))}, Istanbul time</b>'
          '<div class="fl-neyl"><a class="fl-nhep" href="/en/films/">All films</a></div>')
    return (f'<span class="fl-nres fl-nbos" aria-hidden="true"><i>{E(fl_tarih(f["acilis"]).split(", ")[0])}</i><i>{E(fl_tarih(f["acilis"]).split(", ")[1])}</i></span>'
      f'<small>{fl_ust(f)}</small><b>İlk film {E(fl_tarih(f["acilis"]))}\'{fl_ek_de(f["acilis"])} açılıyor</b>'
      '<div class="fl-neyl"><a class="fl-nhep" href="/filmler/">Bütün filmler</a></div>')
def fl_ana_kart(liste, en=False):
    if not liste: return ""
    acik, saat = (fl_en_acik, fl_en_ac) if en else (fl_acik, lambda f: f["acilis"])
    ac = [i for i, f in enumerate(liste) if acik(f)]
    i = ac[-1] if ac else -1
    ic = _fl_ana_ic(liste[i], en) if i >= 0 else _fl_ana_bekle(liste[0], en)
    sab = "".join(f'<template data-yayin="{saat(f)}">{_fl_ana_ic(f, en)}</template>' for f in liste)
    return f'<div class="fl-not{"" if i >= 0 else " fl-bekle"}" data-fl-ana data-fl-i="{i}">{ic}{sab}</div>'
FILM_NOT = fl_ana_kart(FILMLER)
ANA_KART_CSS += FL_ANA_CSS
# İngilizce ana sayfa (/en/): Vitrin kartının üstünde. Yalnız en.youtube dolu film varsa (src/sayfalar.py globals().get ile okur).
# k56: EN kartın sırası EN açılış saatine göre; aynı saatte açılanlardan Türkçe sırada ilk olan gösterilir (The Starting Machine)
FILM_EN_ANA = sorted([f for f in FILM_EN if f["en"]["youtube"]], key=lambda f: (fl_en_ac(f), -FILMLER.index(f)))
FILM_EN_NOT = ('<section class="ebfl" aria-label="New series">' + fl_ana_kart(FILM_EN_ANA, True) + '</section>') if FILM_EN else ""
# k58 (#277): Videolar sayfasının ve EN Videos bölümünün en üstünde film kartı; ana sayfa kartıyla aynı saat betiği (data-fl-ana), son açılan filmi gösterir.
# Biçim kartın kendi <style>'ında (sayfa() başlığa ek almaz; CSP style-src 'unsafe-inline'). Ana sayfa kartından ayrı: eğik değil, gölgesiz.
_VD_CSS = ("<style>.vdfl{margin:4px 0 26px}.vdfl .fl-not{transform:none;box-shadow:none;border-radius:14px;padding:16px;grid-template-columns:260px 1fr;gap:4px 24px}"
  ".vdfl .fl-bekle>.fl-nbos{aspect-ratio:auto}.vdfl .fl-not b{font-size:26px;font-weight:800}.vdfl .fl-not small{font-size:15px}"
  "@media (max-width:900px){.vdfl .fl-not{grid-template-columns:minmax(0,45%) 1fr;gap:2px 14px;padding:12px}.vdfl .fl-not b{font-size:18px}}</style>")
FILM_VD_NOT = (FL_ANA_CSS + _VD_CSS + '<section class="vdfl" aria-label="Seri filmler">' + fl_ana_kart(FILMLER) + '</section>') if FILMLER else ""
FILM_EN_VD_NOT = (_VD_CSS + '<div class="vdfl" role="region" aria-label="Films">' + fl_ana_kart(FILM_EN_ANA, True) + '</div>') if FILM_EN else ""  # k58: EN Videos bölümü (#english) en üstü
FILM_EN_CSS = (FL_ANA_CSS + "<style>.ebfl{margin-top:22px}.ebfl .fl-not{transform:none;box-shadow:none;border-radius:14px;padding:16px;grid-template-columns:260px 1fr;gap:4px 24px}"
  ".ebfl .fl-not b{font-size:28px;font-weight:800}.ebfl .fl-not small{font-size:15px}@media (max-width:900px){.ebfl .fl-not{grid-template-columns:minmax(0,45%) 1fr;gap:2px 14px;padding:12px}.ebfl .fl-not b{font-size:19px}}</style>") if FILM_EN else ""

# ---- arama dizini ve llms.txt için kayıtlar (yalnız açık filmler)
ara.append(dict(t="video", tl="Video", b="Seri filmler", a="14 bölüm, tek film", k="film dizi seri " + " ".join(f["dizi"] for f in FILMLER if fl_acik(f)), u="/filmler/"))

def filmler_sayfalari():
    """/filmler/, /filmler/<slug>/ ve (EN film varsa) /en/films/, /en/films/<slug>/. sayfalar.py'den sonra çağrılır (yaz, _EN_UST, _EN_ALT, _en_yol orada)."""
    _ev = '<p class="yol"><a class="eve" href="/" title="Ana sayfa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10M10 20v-6h4v6"/></svg>Ana sayfa</a>'
    acik = [f for f in FILMLER if fl_acik(f)]
    son_acik = max((f["acilis"] for f in acik), default=None)
    # Türkçe liste
    aciklama = "Her dizi 14 bölüm, bölümler tek filmde bir arada. Filmler sırayla, her akşam bir tane açılır ve YouTube'da izlenir."
    sema = [{"@context":"https://schema.org","@type":"CollectionPage","name":"Seri filmler","description":aciklama,"inLanguage":"tr","url":SITE+"/filmler/",
             "hasPart":[{"@type":"VideoObject","name":f["youtube_baslik"],"url":SITE+fl_sayfa_yol(f)} for f in acik]}]
    govde = (f'<section class="en-pbas"><h1>Seri filmler</h1><p class="fl-giris">{E(aciklama)} Açılış saati İstanbul saatiyle yazılıdır. İngilizce filmler <a href="https://www.youtube.com/@MyFinchFilms" rel="noopener" style="font-weight:700">My Finch Films</a> kanalında.</p></section>'
      f'<ul class="kartlar fl-liste">{"".join(fl_kart(f) for f in FILMLER)}</ul>')
    alt_tr = [("tr", "/filmler/"), ("en", "/en/films/")] if FILM_EN else None
    yaz("/filmler/", bas("Seri filmler: 14 bölüm, tek film | Herkese Eğitim", aciklama, "/filmler/", ek_head=FL_CSS, sema=sema, og="/img/filmler-onizleme.jpg",
        og_baslik="Seri filmler · 14 bölüm, tek film", alt=alt_tr) + ust_koyu()
        + f'<main id="ana" class="sayfa"><div class="w">{_ev} / Seri filmler</p>{govde}</div></main>{ALT}')
    if son_acik: _YENI_LM["/filmler/"] = son_acik[:10]
    # Türkçe paylaşım sayfaları: her film için; saati gelmemiş sayfa kapalı basılır (noindex, site haritasında yok), betik saatinde açar
    for f in FILMLER:
        y = fl_sayfa_yol(f); yt = fl_yt(f["youtube"], FILM_LISTE)
        ic_acik = (f'<p class="fl-dz">{E(f["dizi"])} · {fl_tur(f)}</p><h1>{E(f["soru"])}</h1>'
          f'<a class="fl-kp" href="{E(yt)}" aria-label="YouTube\'da izleyin: {E(f["soru"])}"><img src="{f["k960"]}" alt="" width="960" height="540"></a>'
          f'<p class="fl-bil">{fl_sure_h(f["sure_sn"])} · YouTube\'da açılır</p>'
          f'<p class="fl-eyl"><a class="dugme" href="{E(yt)}">YouTube\'da izleyin</a><a class="dugme acik" href="/filmler/">Bütün filmler</a></p>')
        if fl_acik(f):
            gv = f'<article class="fl-sayfa">{ic_acik}</article>'
            sv = [{"@context":"https://schema.org","@type":"VideoObject","name":f["youtube_baslik"],"description":f'{f["soru"]} {f["dizi"]}: {fl_tur(f)}.',
                   "thumbnailUrl":SITE+f["k960"],"uploadDate":f["acilis"]+":00+03:00","duration":fl_iso_sure(f["sure_sn"]),"contentUrl":"https://www.youtube.com/watch?v="+f["youtube"],"inLanguage":"tr","publisher":{"@id":KURUM["@id"]}}]
            ek = FL_CSS
        else:
            gv = (f'<article class="fl-sayfa fl-kapali-s" data-fl data-yayin="{f["acilis"]}" data-href="{E(yt)}" data-kapak="{f["k960"]}">'
              f'<p class="fl-dz">{E(f["dizi"])} · {fl_tur(f)}</p><h1>{E(f["dizi"])}</h1>{_fl_bos(f["acilis"])}'
              f'<p class="fl-bil">Açılış: {fl_tarih(f["acilis"])}</p><p class="fl-eyl"><a class="dugme acik" href="/filmler/">Bütün filmler</a></p>'
              f'<template>{ic_acik}</template></article>')
            sv = None; ek = FL_CSS + '<meta name="robots" content="noindex">'
        yaz(y, bas(f["youtube_baslik"] + " | Herkese Eğitim", f'{f["soru"]} {f["dizi"]}: {fl_tur(f)}. YouTube\'da izleyin.', y, ek_head=ek, sema=sv,
            og=f["og"], og_baslik=f["youtube_baslik"], og_aciklama=f'{f["soru"]} {fl_tur(f)}.',
            alt=[("tr", y), ("en", fl_en_yol(f))] if f in FILM_EN else None) + ust_koyu()
            + f'<main id="ana" class="sayfa"><div class="w">{_ev} / <a href="/filmler/">Seri filmler</a> / {E(f["dizi"])}</p>{gv}</div></main>{ALT}')
        if fl_acik(f): _YENI_LM[y] = f["acilis"][:10]
        else: EK_YOLLAR.remove(y)
    if not FILM_EN: return
    # İngilizce: yalnız en.youtube dolu filmler; Türkçe filme bağlantı yok
    en_ac = "Each series has 14 episodes, put together in one film. Watch on YouTube."  # k56 madde 3
    sira_en = sorted(FILM_EN, key=lambda f: (fl_en_ac(f), FILMLER.index(f)))  # g207: EN listesi EN açılış sırasıyla
    acik_en = [f for f in sira_en if fl_en_acik(f)]
    yaz("/en/films/", bas("Films: 14 episodes, one film | Herkese Eğitim", en_ac, "/en/films/", ek_head=FL_CSS, dil="en", og="/img/films-preview-en.jpg",
        og_baslik="Films · 14 episodes, one film", alt=[("en", "/en/films/"), ("tr", "/filmler/")],
        sema=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Films","description":en_ac,"inLanguage":"en","url":SITE+"/en/films/",
               "hasPart":[{"@type":"VideoObject","name":f["en"]["baslik"],"url":SITE+fl_en_yol(f)} for f in acik_en]}]) + _EN_UST
        + f'<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Films", None))}<section class="en-pbas"><h1>Films</h1><p class="fl-giris">{E(en_ac)} New films open on our film channel, <a href="https://www.youtube.com/@MyFinchFilms" rel="noopener" style="font-weight:700">My Finch Films</a>.</p></section>'
        f'<ul class="kartlar fl-liste">{"".join(fl_kart_en(f) for f in sira_en)}</ul></div></main>{_EN_ALT}')
    if acik_en: _YENI_LM["/en/films/"] = max(fl_en_ac(f) for f in acik_en)[:10]
    for f in FILM_EN:
        e = f["en"]; y = fl_en_yol(f); yt = fl_en_yt(f)
        res = (f'<a class="fl-kp" href="{E(yt)}" aria-label="Watch on YouTube: {E(e["soru"])}"><img src="{e["k960"]}" alt="" width="960" height="540"></a>' if e.get("k960") else "")
        ic_acik = (f'<p class="fl-dz">{E(e["dizi"]) + " · " if e.get("dizi") else ""}{fl_tur(f, True)}</p><h1>{E(e["soru"])}</h1>{res}<p class="fl-bil">{fl_sure_h(f["en"].get("sure_sn") or f["sure_sn"], True)} · opens on YouTube</p>'
          f'<p class="fl-eyl"><a class="dugme" href="{E(yt)}">Watch on YouTube</a><a class="dugme acik" href="/en/films/">All films</a></p>')
        if fl_en_acik(f):
            gv = f'<article class="fl-sayfa">{ic_acik}</article>'; ek = FL_CSS
            sv = [{"@context":"https://schema.org","@type":"VideoObject","name":e["baslik"],"description":e["soru"]+f" {fl_tur(f, True)}.","thumbnailUrl":SITE+(e.get("k960") or "/img/films-preview-en.jpg"),
                   "uploadDate":fl_en_ac(f)+":00+03:00","duration":fl_iso_sure(f["en"].get("sure_sn") or f["sure_sn"]),"contentUrl":"https://www.youtube.com/watch?v="+e["youtube"],"inLanguage":"en","publisher":{"@id":KURUM["@id"]}}]
        elif not e["youtube"]:  # g207: kimlik bekliyor: video gömülmez, bağlanmaz; betik açmaz
            gv = (f'<article class="fl-sayfa fl-kapali-s"><p class="fl-dz">{fl_tur(f, True)}</p><h1>New film</h1>{_fl_bos(fl_en_ac(f), True)}'
              f'<p class="fl-bil">Opens {fl_tarih_en(fl_en_ac(f))}, Istanbul time</p><p class="fl-eyl"><a class="dugme acik" href="/en/films/">All films</a></p></article>')
            sv = None; ek = FL_CSS + '<meta name="robots" content="noindex">'
        else:
            gv = (f'<article class="fl-sayfa fl-kapali-s" data-fl data-yayin="{fl_en_ac(f)}" data-href="{E(yt)}" data-kapak="{e.get("k960") or ""}"><p class="fl-dz">{fl_tur(f, True)}</p><h1>New film</h1>'
              f'{_fl_bos(fl_en_ac(f), True)}<p class="fl-bil">Opens {fl_tarih_en(fl_en_ac(f))}, Istanbul time</p><p class="fl-eyl"><a class="dugme acik" href="/en/films/">All films</a></p><template>{ic_acik}</template></article>')
            sv = None; ek = FL_CSS + '<meta name="robots" content="noindex">'
        yaz(y, bas(e["baslik"] + " | Herkese Eğitim", e["soru"] + f" {fl_tur(f, True)}. Watch on YouTube.", y, ek_head=ek, sema=sv, dil="en",
            og=e.get("og") or "/img/films-preview-en.jpg", og_baslik=e["baslik"], og_aciklama=e["soru"] + f" {fl_tur(f, True)}.",
            alt=[("en", y), ("tr", fl_sayfa_yol(f))]) + _EN_UST
            + f'<main id="ana" class="sayfa en"><div class="w">{_en_yol(("Films", "/en/films/"), ("Film", None))}{gv}</div></main>{_EN_ALT}')
        if fl_en_acik(f): _YENI_LM[y] = fl_en_ac(f)[:10]
        else: EK_YOLLAR.remove(y)
