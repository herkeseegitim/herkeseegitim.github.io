# build.py içinden exec ile çalışır (KARAR #279, Sokak): /videolar/ sayfasının üstü kanal kapağındaki "Bir Zamanlar" sokağının çizim diliyle.
# Her süren dizi bir dükkân (tabelada dizi adı, vitrinde son bölümün kapağı); seri filmler sokağın sineması (film kartı, saat betiği aynen).
# Dükkâna dokununca o dizinin bölümleri sokağın altında açılır. Biten diziler sokağın sonunda, ayrı ve sakin. Tarih sıralı tam liste "Hepsi"nde.
# Süren / biten: SK_BITTI listesinde olan dizi biten, olmayan süren (KARAR #284; tarih ölçütü yok). Dizi bitince anahtarı buraya elle yazılır.
# Sıra (KARAR #284): ilk sıra sinema + SK_ILK; sonra süren diziler son bölüm tarihine göre; en sonda SK_SON (tanıtımlar). Biten diziler en altta, kepenkli.
# Tohumlu üretim: her dükkânın cephe rengi, kat ve pencere düzeni, tente biçimi, tabela biçimi, kapı yanı kendi anahtarının crc32 tohumundan; yan yana iki dükkân aynı görünmez.
# Biçim ve betik yalnız sokak olan sayfaya girer (site.css ve site.js değişmez; CSP'ye betiğin özeti eklenir).
import zlib, math, random as _sk_random
SK_BITTI = {"hikaye", "tahmin", "bilgisayarin-icinde", "iki-yol", "bekleyis", "didi",  # TR anahtarları (data/icerik.json "dizi")
            "two-ways"}  # EN: İki Yol'un İngilizce eşi
SK_ILK = ["muze", "atasozu", "museum"]  # ilk sırada sinemanın yanında (EN: museum)
SK_SON = ["tanitim", "tools"]  # süren dizilerden sonra, en sonda (EN: tools)
SK_TABELA = {"tanitim": "Araç tanıtımları"}  # tabelada dizi adı yerine
# İngilizce videolu dizi TR sokakta da dükkân olur; videolar TR listesine, Hepsi'ne, aramaya girmez (g128 kuralı). Kartlar YouTube'a gider.
SK_TR_EN = {"your-sentence-animated": ("Cümleni canlandırdım", "X'te paylaşılan bir cümleyi kâğıt kuşlar canlandırıyor. Videolar İngilizce.", "var(--pet)")}
SK_SIRA = 4  # masaüstünde bir sırada en çok bu kadar bina (sinema dahil)
_SK_CEPHE = ["#CCA88C", "#BE9C84", "#CEA688", "#B89882", "#E6CBA8", "#C79E80", "#D4B394"]  # kapak binaları (204,168,140) (190,156,132) (206,166,136) (184,152,130) ve aradakiler
_SK_PERDE = ["#E2AA96", "#AABEA0", "#E8D2A0", "#BEB0C8"]
_SK_TENTE = ["dilim", "yay", "duz"]
_SK_TABELA = ["levha", "kemer"]

def sk_suren(anahtar):
    return anahtar not in SK_BITTI

def _sk_tohum(anahtar): return _sk_random.Random(zlib.crc32(("sokak:" + anahtar).encode()))

def _sk_tente_yol(tip, n):
    """tentenin alt kenarı: clip-path çokgeni (yüzde)"""
    w = 100 / n; p = ["0% 0%", "100% 0%"]
    if tip == "duz": return "polygon(0% 0%,100% 0%,100% 100%,0% 100%)"
    for i in range(n, 0, -1):
        x1, x0 = i * w, (i - 1) * w
        if tip == "dilim": p += [f"{x1:.2f}% 66%", f"{x1 - w / 2:.2f}% 100%", f"{x0:.2f}% 66%"]
        else:
            for k in range(7):
                t = k / 6
                p.append(f"{x1 - t * w:.2f}% {64 + 34 * math.sin(math.pi * t):.1f}%")
    return "polygon(" + ",".join(p) + ")"

def sk_bicim(anahtar, onceki=None):
    r = _sk_tohum(anahtar)
    b = dict(cephe=r.randrange(len(_SK_CEPHE)), tente=r.choice(_SK_TENTE), serit=r.randint(5, 8), kat=r.randint(1, 2), sut=r.choice([2, 3, 3]),
             tabela=r.choice(_SK_TABELA), kapi=r.choice(["sol", "sag"]), boy=round(r.uniform(1.0, 1.3), 2))
    b["pen"] = [(r.random() < .34, r.choice(_SK_PERDE) if r.random() < .32 else "") for _ in range(b["kat"] * b["sut"])]
    if onceki:  # ikizleme yok: komşuyla aynı cephe ya da aynı tente + kat olmaz
        if b["cephe"] == onceki["cephe"]: b["cephe"] = (b["cephe"] + 2) % len(_SK_CEPHE)
        if b["tente"] == onceki["tente"] and b["kat"] == onceki["kat"]: b["tente"] = _SK_TENTE[(_SK_TENTE.index(b["tente"]) + 1) % 3]
        if b["kapi"] == onceki["kapi"] and b["sut"] == onceki["sut"]: b["kapi"] = "sag" if b["kapi"] == "sol" else "sol"
    return b

def _sk_katlar(b):
    i = "".join(f'<i class="{"y" if y else "s"}"' + (f' style="--pr:{p}"' if p else "") + "></i>" for y, p in b["pen"])
    return f'<div class="sk-kat" aria-hidden="true" style="--sut:{b["sut"]}">{i}</div>'

def sk_dukkan(d, b, en=False, biten=False):
    """d: anahtar, ad, n, son_tarih, kapak, dik, renk, href"""
    t = d["son_tarih"]
    if en: tt = f'{int(t[8:10])} {_AY_EN[int(t[5:7]) - 1][:3]}'
    else: tt = f'{int(t[8:10])} {AYLAR[int(t[5:7]) - 1]}'
    bil = (f'{d["n"]} episode{"s" if d["n"] != 1 else ""} · latest {tt}' if en else f'{d["n"]} bölüm · son {tt}') if not biten else \
          (f'{d["n"]} episode{"s" if d["n"] != 1 else ""} · finished' if en else f'{d["n"]} bölüm · tamamlandı')
    img = f'<img src="{E(d["kapak"])}" alt="" loading="lazy" width="{420 if d["dik"] else 960}" height="{746 if d["dik"] else 540}">' if d.get("kapak") else ""
    kapi = '<span class="sk-kapi" aria-hidden="true"></span>'
    cam = f'<span class="sk-vit{" dik" if d["dik"] else ""}">{img}</span>'
    ten = "" if biten else f'<span class="sk-ten" aria-hidden="true" style="--n:{b["serit"]};clip-path:{_sk_tente_yol(b["tente"], b["serit"])}"></span>'
    kat = "" if biten else _sk_katlar(b)
    return (f'<li class="sk-dk{" sk-bt" if biten else ""} t-{b["tabela"]}" data-dizi="{E(d["anahtar"])}" data-tarih="{E(t)}" style="--cep:{_SK_CEPHE[b["cephe"]]};--r:{d["renk"]}{"" if biten else ";flex-grow:" + str(b["boy"])}">'
            f'{kat}<a class="sk-on" href="{E(d["href"])}" aria-controls="skp-{E(d["anahtar"])}" data-sk="{E(d["anahtar"])}">'
            f'<span class="sk-tab">{E(d["ad"])}</span>{ten}<span class="sk-cam k-{b["kapi"]}">{kapi if b["kapi"] == "sol" else ""}{cam}{kapi if b["kapi"] == "sag" else ""}</span>'
            f'<span class="sk-bil">{bil}</span></a></li>')

def sk_sinema(kart, en=False):
    ad, alt = ("CINEMA", "Films · 14 episodes, one film") if en else ("SİNEMA", "Seri filmler · 14 bölüm, tek film")
    return (f'<li class="sk-sin" style="flex-grow:1.25"><div class="sk-mar"><b>{ad}</b><span>{alt}</span></div>'
            f'<div class="sk-perde">{kart}</div></li>')

_SK_DOLGU = '<li class="sk-dol" aria-hidden="true" style="--cep:{c};flex-grow:{g}"><div class="sk-kat" style="--sut:{s}">{p}</div><div class="sk-dol-z"></div></li>'
def _sk_dolgu(anahtar, onceki):
    b = sk_bicim("dolgu:" + anahtar, onceki); b["kat"] = 3
    p = "".join(f'<i class="{"y" if (i * 7 + len(anahtar)) % 5 == 0 else "s"}"></i>' for i in range(3 * b["sut"]))
    return _SK_DOLGU.format(c=_SK_CEPHE[b["cephe"]], g=0.9, s=b["sut"], p=p)

def sk_panel(d, en=False, ic=""):
    acik = d.get("aciklama") or ""
    say = (f'{d["n"]} episode{"s" if d["n"] != 1 else ""}' if en else f'{d["n"]} bölüm')
    hep = "" if en or d["n"] <= 12 else f'<p class="sk-hep"><button type="button" class="dugme acik" data-sk-hep="{E(d["anahtar"])}">Bütün {d["n"]} bölüm, Hepsi\'nde</button></p>'
    return (f'<section class="sk-pn" id="skp-{E(d["anahtar"])}" aria-labelledby="skh-{E(d["anahtar"])}" style="--r:{d["renk"]}" hidden>'
            f'<div class="sk-pn-b"><div><h3 id="skh-{E(d["anahtar"])}" tabindex="-1">{E(d["ad"])}</h3><p>{E(acik) + " · " if acik else ""}{say}</p></div>'
            f'<button type="button" class="sk-kapa">{"Close" if en else "Kapat"}</button></div><ul class="sk-bl">{ic}</ul>{hep}</section>')

def sokak_html(diziler, film_kart, en=False):
    """diziler: sk_dukkan sözlükleri (son tarih yeniden eskiye). film_kart: fl_ana_kart çıktısı ya da boş."""
    suren = [d for d in diziler if sk_suren(d["anahtar"])]; biten = [d for d in diziler if not sk_suren(d["anahtar"])]
    ilk = [d for k in SK_ILK for d in suren if d["anahtar"] == k]; son = [d for k in SK_SON for d in suren if d["anahtar"] == k]
    bas = ([("sin", None)] if film_kart else []) + [("dk", d) for d in ilk]
    kalan = [("dk", d) for d in suren if d not in ilk and d not in son] + [("dk", d) for d in son]
    siralar = ([bas] if bas else []) + [kalan[i:i + SK_SIRA] for i in range(0, len(kalan), SK_SIRA)]
    h = ""; onceki = None
    for si, sira in enumerate(siralar):
        li = ""; pn = ""
        for tur, d in sira:
            if tur == "sin": li += sk_sinema(film_kart, en); onceki = None; continue
            b = sk_bicim(d["anahtar"], onceki); onceki = b
            li += sk_dukkan(d, b, en); pn += sk_panel(d, en, d.get("ic", ""))
        if len(sira) < SK_SIRA and len(siralar) > 1 and not (si == 0 and bas): li += _sk_dolgu(str(si), onceki)  # ilk sıra (sinema + SK_ILK) dolgusuz
        h += f'<div class="sk-sira{" ilk" if si == 0 else ""}"><ul class="sk-cep">{li}</ul><div class="sk-yol" aria-hidden="true"></div></div>{pn}'
    bh = ""
    if biten:
        li = ""; pn = ""; onceki = None
        for d in biten:
            b = sk_bicim(d["anahtar"], onceki); onceki = b
            li += sk_dukkan(d, b, en, biten=True); pn += sk_panel(d, en, d.get("ic", ""))
        bas_b = "Finished series" if en else "Biten diziler"
        bh = f'<div class="sk-son"><h2 class="sk-h">{bas_b}</h2><ul class="sk-cep sk-cep-b">{li}</ul></div>{pn}'
    bas_s, yon = (("Series on air", "Tap a shop. Its episodes open below the street.") if en else ("Süren diziler", "Dükkâna dokunun, bölümleri sokağın altında açılır."))
    return f'<h2 class="sk-h">{bas_s} <small>{yon}</small></h2><div class="sk-sokak-i">{h}</div>{bh}'

def sk_tr_diziler():
    g = {}
    for v in videolar:  # tarih sırası: yeniden eskiye
        g.setdefault(v.get("dizi") or "tanitim", []).append(v)
    out = []
    for k, l in g.items():
        son = next((v for v in l if v.get("kapak_w")), l[0])
        out.append(dict(anahtar=k, ad=SK_TABELA.get(k) or DIZI.get(k, ("Video",))[0], aciklama=DIZI.get(k, ("", ""))[1], n=len(l), son_tarih=max(_vt(v) for v in l),
                        kapak=son.get("kapak_w"), dik=bool(son.get("dik")), renk=f'var(--{VRENK.get(k, "sol")})', href="#hepsi"))
    for k, (ad, acik, renk) in SK_TR_EN.items():
        l = sorted([v for v in videolar_en if v["dizi"] == k], key=lambda v: (v.get("tarih") or "", v.get("no") or 0), reverse=True)
        if not l: continue
        son = next((v for v in l if v.get("kapak_w")), l[0])
        out.append(dict(anahtar=k, ad=ad, aciklama=acik, n=len(l), son_tarih=l[0]["tarih"], kapak=son.get("kapak_w"), dik=True, renk=renk,
                        href=f"#skp-{k}", ic="".join(sk_yt_kart(v, ad, k, renk) for v in l[:12])))
    return sorted(out, key=lambda d: d["son_tarih"], reverse=True)

def sk_yt_kart(v, ad, anahtar, renk, en=False):
    """YouTube'a giden bölüm kartı (sitede sayfası olmayan İngilizce video)"""
    img = f'<img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="420" height="420">' if v.get("kapak_w") else ""
    alt = _tarih_en(v["tarih"]) if en else tarih_tr(v["tarih"]) + " · İngilizce"
    return (f'<li class="vg-k" data-dizi="{E(anahtar)}" style="--r:{renk}"><a href="https://www.youtube.com/watch?v={E(v["id"])}"><span class="vg-g">{img}</span>'
            f'<span class="vg-dz">{E(ad)}</span><b lang="en">{E(v["kisa_ad"])}</b><span class="vg-a">{alt}</span></a></li>')

SK_CSS = ("<style>.vg-k[data-dizi=your-sentence-animated] .vg-g img{object-fit:contain;background:var(--kag)}"
  # sayfa başı: torba küçülür
  ".vg-bas{margin-bottom:18px;align-items:center}.vg-bas h1{font-size:clamp(40px,5.4vw,64px)}.vg-bas p{font-size:17px}"
  ".vg-oyna{grid-template-columns:72px minmax(0,1fr);gap:14px}.vg-torba{width:72px}.vg-oy-m .vg-oy-b{font-size:20px;margin-bottom:2px}.vg-oy-m p{font-size:15px}.vg-oy-a{margin-top:8px!important}.vg-oy-a .dugme{min-height:40px;padding:8px 16px;font-size:15px}"
  # çubuk: görünüm + arama
  ".sk-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 24px;margin:0 0 18px}"
  ".sk-gor:not(:has(button:not([hidden]))){display:none}.sk-gor{display:inline-flex;border:2px solid var(--mur);border-radius:999px;padding:3px;background:var(--kag)}"
  ".sk-gor button{font:inherit;font-weight:700;font-size:16px;border:0;border-radius:999px;background:none;color:var(--mur);padding:7px 18px;min-height:40px;cursor:pointer}"
  ".sk-gor button i{font-style:normal;font-weight:500;opacity:.7;font-size:14px;margin-left:5px}.sk-gor button[aria-pressed=true]{background:var(--mur);color:var(--krem)}"
  ".sk-bar .vg-ara{flex:0 1 340px;min-width:220px}"
  ".sk-h{font-size:22px;margin:6px 0 12px;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px}.sk-h small{font-size:16px;font-weight:500;color:var(--sol)}"
  # sokak sırası: gökyüzü, binalar, kaldırım, yol
  ".sk-sira{position:relative;background:linear-gradient(#EFBA9C,#F8D2B2 55%,#FCE2C4);border-radius:14px 14px 0 0;padding:34px 14px 0;margin-top:14px;overflow:hidden}"
  ".sk-sira::before,.sk-sira::after{content:\"\";position:absolute;width:120px;height:34px;border-radius:30px;background:#FCF6EE;top:14px;left:12%;box-shadow:34px -10px 0 4px #FCF6EE,70px 2px 0 -2px #FCF6EE}"
  ".sk-sira::after{left:auto;right:18%;top:22px;transform:scale(.7)}"
  ".sk-sira.ilk{background:radial-gradient(circle at 88% 30px,#FAC86E 0 34px,#FCE8B4 35px 50px,transparent 51px),linear-gradient(#EFBA9C,#F8D2B2 55%,#FCE2C4)}"
  ".sk-cep{list-style:none;margin:0;padding:0;display:flex;align-items:flex-end;gap:0;position:relative;z-index:1}"
  ".sk-yol{height:46px;background:linear-gradient(#BEB2A0 0 4px,#D0C6B8 4px 26px,#968E86 26px 30px,#ACA6A4 30px);margin:0 -14px;position:relative}"
  ".sk-yol::after{content:\"\";position:absolute;left:0;right:0;top:4px;height:22px;background:repeating-linear-gradient(90deg,transparent 0 44px,#C4B8A8 44px 46px)}"
  ".sk-yol::before{content:\"\";position:absolute;left:0;right:0;bottom:6px;height:4px;background:repeating-linear-gradient(90deg,transparent 0 40px,#DCD6CC 40px 92px,transparent 92px 140px)}"
  # bina
  ".sk-dk,.sk-dol{flex:1 1 0;min-width:0;display:flex;flex-direction:column;background:var(--cep);border-radius:6px 6px 0 0;margin:0 2px;box-shadow:inset 0 6px 0 rgba(60,40,30,.12)}"
  ".sk-kat{display:grid;grid-template-columns:repeat(var(--sut),40px);justify-content:space-evenly;gap:16px 10px;padding:18px 12px 14px}"
  ".sk-kat i{display:block;height:40px;border:3px solid #ECE2D2;border-radius:3px;box-shadow:0 5px 0 -1px #967860;"
  "background:linear-gradient(90deg,transparent 46%,#ECE2D2 46% 54%,transparent 54%),linear-gradient(transparent 46%,#ECE2D2 46% 54%,transparent 54%),#C4DAE6}"
  ".sk-kat i.y{background-color:#F8D68C}"
  ".sk-kat i[style]{background:linear-gradient(100deg,var(--pr) 0 16%,transparent 17%),linear-gradient(-100deg,var(--pr) 0 16%,transparent 17%),linear-gradient(90deg,transparent 46%,#ECE2D2 46% 54%,transparent 54%),linear-gradient(transparent 46%,#ECE2D2 46% 54%,transparent 54%),#C4DAE6}"
  ".sk-kat i.y[style]{background-color:#F8D68C}"
  ".sk-dol-z{height:150px}"
  # dükkân önü
  ".sk-on{display:flex;flex-direction:column;align-items:stretch;padding:0 10px 10px;color:var(--mur);text-decoration:none;border-top:8px solid #967054;background:linear-gradient(rgba(255,250,240,.28),rgba(255,250,240,.28))}"
  ".sk-tab{align-self:center;margin:10px 4px 8px;background:#FAF0DC;border:3px solid #967054;border-radius:8px;color:#962820;font-weight:750;font-size:17px;line-height:1.2;text-align:center;padding:6px 12px;box-shadow:3px 4px 0 rgba(60,40,30,.22);max-width:100%}"
  ".t-kemer .sk-tab{border-radius:22px 22px 6px 6px;padding-top:8px}"
  ".sk-ten{display:block;height:36px;margin:0 -16px 0;background:linear-gradient(#967054 0 7px,transparent 7px),repeating-linear-gradient(90deg,var(--r) 0 calc(100% / var(--n)),#FCF6E9 calc(100% / var(--n)) calc(200% / var(--n)));filter:drop-shadow(0 3px 0 rgba(60,40,30,.18))}"
  ".sk-cam{display:flex;align-items:flex-end;gap:8px;margin-top:6px}"
  ".sk-vit{position:relative;flex:1;min-width:0;aspect-ratio:16/9;display:flex;justify-content:center;background:linear-gradient(#DCE8EE,#C8DAE4);border:6px solid #967054;border-radius:3px;overflow:hidden;box-shadow:0 6px 0 -1px #B8906C}"
  ".sk-vit img{display:block;width:100%;height:100%;object-fit:cover}.sk-vit.dik{aspect-ratio:5/4;align-items:flex-end;background:linear-gradient(transparent 88%,#B8906C 88% 91%,transparent 91%),linear-gradient(#DCE8EE,#C8DAE4)}.sk-vit.dik img{width:auto;max-width:100%;height:94%;object-fit:contain;box-shadow:0 0 0 3px #FAF0DC,4px 6px 0 3px rgba(60,40,30,.25);margin-bottom:4%}"
  ".sk-vit::after{content:\"\";position:absolute;inset:0;background:linear-gradient(120deg,transparent 30%,rgba(255,255,255,.22) 31% 40%,transparent 41%)}"
  ".sk-kapi{flex:none;width:34px;height:88%;max-height:120px;min-height:70px;align-self:flex-end;background:linear-gradient(#C8DAE4 0 34%,#967054 34% 38%,#B8906C 38%);border:4px solid #967054;border-bottom:0;border-radius:4px 4px 0 0;position:relative}"
  ".sk-kapi::after{content:\"\";position:absolute;right:4px;top:58%;width:5px;height:5px;border-radius:50%;background:#F8D68C}"
  ".sk-bil{display:block;margin-top:9px;font-size:14.5px;font-weight:650;line-height:1.3;text-align:center;color:var(--mur)}"
  ".sk-on:hover .sk-tab{text-decoration:underline;text-underline-offset:3px}"
  ".sk-on:focus-visible{outline:3px solid var(--odak);outline-offset:-3px;border-radius:4px}"
  ".sk-on[aria-expanded=true] .sk-vit{border-color:var(--mur);box-shadow:0 0 0 4px var(--cet)}"
  ".sk-on[aria-expanded=true] .sk-tab{background:var(--cet);color:var(--mur)}"
  ".sk-dk.yeni .sk-vit::before{z-index:2;content:\"Yeni\";position:absolute;z-index:1;right:8px;bottom:8px;background:var(--cet);color:var(--mur);font-weight:800;font-size:13px;padding:4px 10px;border-radius:999px;transform:rotate(-4deg)}"
  # sinema
  ".sk-sin{flex:1 1 0;min-width:0;margin:0 2px;background:#B06452;border-radius:6px 6px 0 0;padding:14px 12px 12px;display:flex;flex-direction:column;gap:12px;box-shadow:inset 0 6px 0 rgba(60,30,20,.18)}"
  ".sk-mar{background:#FAF0DC;border:3px solid #6E3A2C;border-radius:10px;text-align:center;padding:8px 10px 7px;position:relative;"
  "box-shadow:0 0 0 5px #B06452,0 0 0 8px #F8D68C}"
  ".sk-mar b{display:block;font-size:26px;letter-spacing:.18em;color:#962820;line-height:1.1}.sk-mar span{display:block;font-size:14px;font-weight:650;color:var(--yum)}"
  ".sk-perde{background:#6E3A2C;border-radius:6px;padding:8px}"
  ".sk-sin .fl-not{transform:none;box-shadow:none;border-radius:4px;background:#2A2420;color:var(--krem);grid-template-columns:1fr;gap:4px;padding:8px 10px 12px}"
  ".sk-sin .fl-not .fl-nres{grid-row:auto}.sk-sin .fl-not small{color:var(--cet);font-size:13.5px}.sk-sin .fl-not b{font-size:18px;color:var(--krem)}.sk-sin .fl-not em{color:#E6D8BD;font-size:14px}"
  ".sk-sin .fl-not .fl-nhep{color:var(--krem)}.sk-sin .fl-not .fl-nyt:hover{background:#9A1B15;text-decoration:underline}.sk-sin .fl-not a:focus-visible{outline-color:var(--cet)}"
  ".sk-sin .fl-bekle>.fl-nbos{color:var(--krem)}.sk-sin .fl-bekle>.fl-nbos i+i{color:var(--cet)}"
  # açılan bölüm
  ".sk-pn{scroll-margin-top:90px;background:var(--kag);border:2px solid var(--mur);border-top:8px solid var(--r);border-radius:0 0 16px 16px;padding:18px 22px 24px;margin:0 0 8px}"
  ".sk-pn-b{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:16px}.sk-pn h3{font-size:26px;margin:0 0 2px;outline:0}.sk-pn-b p{margin:0;color:var(--sol);font-size:16px;max-width:70ch}"
  ".sk-kapa{flex:none;font:inherit;font-weight:700;font-size:15px;background:none;border:2px solid var(--mur);border-radius:999px;padding:6px 16px;min-height:40px;color:var(--mur);cursor:pointer}.sk-kapa:hover{background:var(--cet)}"
  ".sk-bl{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(165px,1fr));gap:24px 18px;grid-auto-flow:dense}"
  ".sk-hep{margin:22px 0 0;text-align:center}"
  ".sk-pn:target{display:block}"
  # biten: sakin, ayrı
  ".sk-son{margin-top:40px;padding-top:18px;border-top:2px dashed var(--cizgi)}.sk-son .sk-h{color:var(--sol);font-size:19px}"
  ".sk-cep-b{gap:14px;align-items:stretch;padding-bottom:12px;border-bottom:10px solid #D0C6B8}"
  ".sk-bt{flex:0 1 250px;margin:0;filter:saturate(.45);opacity:.92;background:#D8CBB8;box-shadow:none}"
  ".sk-bt .sk-on{border-top-width:6px;flex:1}.sk-bt .sk-tab{font-size:15px;color:var(--yum);box-shadow:none}"
  ".sk-bt .sk-vit::before{content:\"\";position:absolute;z-index:1;left:0;right:0;top:0;height:38%;background:repeating-linear-gradient(#B4ACA2 0 5px,#9C948A 5px 7px)}"
  ".sk-bt .sk-bil{font-weight:500;color:var(--yum)}"
  # Hepsi
  ".sk-hepsi{margin-top:10px}.sk-en .sk-dk.yeni .sk-vit::before{content:\"New\"}"
  "@media (max-width:1000px){.sk-kat{grid-template-columns:repeat(var(--sut),32px)}.sk-kat i{height:32px}.sk-tab{font-size:15.5px}}"
  # telefon (KARAR #284): dükkânlar alt alta iki sütun, sinema tam genişlik; yana kaydırma yok
  "@media (max-width:700px){.vg-oyna{grid-template-columns:56px minmax(0,1fr)}.vg-torba{width:56px}"
  ".sk-bar{flex-direction:column;align-items:stretch}.sk-gor{align-self:flex-start}.sk-bar .vg-ara{flex:1 1 auto}"
  ".sk-sira{padding:22px 8px 0;border-radius:10px 10px 0 0}.sk-cep{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 6px;align-items:end}"
  ".sk-dk,.sk-sin{flex:none!important;margin:0}.sk-sin{grid-column:1/-1}.sk-dol{display:none}.sk-yol{margin:0 -8px}"
  ".sk-kat{grid-template-columns:repeat(var(--sut),20px);gap:0 8px;grid-auto-rows:0;overflow:hidden;padding:12px 6px 30px}.sk-kat i{height:20px;border-width:2px;box-shadow:0 3px 0 -1px #967860}"
  ".sk-on{padding:0 6px 8px;border-top-width:6px}.sk-tab{font-size:14px;padding:4px 8px;margin:8px 0 6px;border-width:2px}.sk-ten{height:24px;margin:0 -6px}"
  ".sk-cam{gap:4px}.sk-kapi{width:18px;min-height:44px;border-width:3px}.sk-vit{border-width:4px}.sk-bil{font-size:13px;margin-top:6px}"
  ".sk-pn{padding:14px 14px 18px}.sk-pn h3{font-size:22px}.sk-bl{grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 12px}"
  ".sk-cep-b{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.sk-bt{flex:none!important;margin:0}}"
  "@media (prefers-reduced-motion:reduce){.sk-pn{scroll-behavior:auto}}"
  "</style>")

# betik: görünüm (Sokak / Hepsi), dükkân aç-kapa, Hepsi'ye geçiş. Kart klonları Hepsi listesinden alınır (TR); EN'de bölüm kartları sayfada hazırdır.
SK_JS = ('/*sk*/(function(){var s=document.querySelector(".sk");if(!s)return;'
  'var hep=document.getElementById("hepsi"),sok=s.querySelector(".sk-sokak"),gb=[].slice.call(s.querySelectorAll("[data-gor]")),q=document.getElementById("vg-q"),'
  'az=window.matchMedia("(prefers-reduced-motion: reduce)").matches,on=[].slice.call(s.querySelectorAll(".sk-on"));'
  'function gor(g){if(!hep)return;var h=g==="hepsi";sok.hidden=h;hep.hidden=!h;gb.forEach(function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-gor")===g));});}'
  'gb.forEach(function(b){b.hidden=false;b.addEventListener("click",function(){gor(b.getAttribute("data-gor"));});});'
  'if(q)q.addEventListener("input",function(){if(q.value.trim())gor("hepsi");});'
  'function pn(a){return document.getElementById(a.getAttribute("aria-controls"));}'
  'function kapa(a,odak){var p=pn(a);a.setAttribute("aria-expanded","false");if(p){p.hidden=true;p.style.display="none";}if(odak)a.focus();}'
  'function ac(a){on.forEach(function(x){if(x!==a&&x.getAttribute("aria-expanded")==="true")kapa(x);});var p=pn(a);if(!p)return;var ul=p.querySelector(".sk-bl");'
  'if(hep&&!ul.children.length){var d=a.getAttribute("data-sk");[].slice.call(hep.querySelectorAll("ul.vg .vg-k")).filter(function(k){return k.getAttribute("data-dizi")===d;}).slice(0,12).forEach(function(k){var c=k.cloneNode(true);c.hidden=false;c.removeAttribute("hidden");ul.appendChild(c);});}'
  'a.setAttribute("aria-expanded","true");p.hidden=false;p.style.display="";var h=p.querySelector("h3");if(h)h.focus({preventScroll:true});p.scrollIntoView({block:"nearest",behavior:az?"auto":"smooth"});}'
  'on.forEach(function(a){a.setAttribute("role","button");a.setAttribute("aria-expanded","false");'
  'a.addEventListener("click",function(e){e.preventDefault();if(a.getAttribute("aria-expanded")==="true")kapa(a,true);else ac(a);});'
  'a.addEventListener("keydown",function(e){if(e.key===" "){e.preventDefault();a.click();}});});'
  '[].forEach.call(s.querySelectorAll(".sk-pn"),function(p){var a=s.querySelector(\'.sk-on[aria-controls="\'+p.id+\'"]\');'
  'p.querySelector(".sk-kapa").addEventListener("click",function(){kapa(a,true);});'
  'p.addEventListener("keydown",function(e){if(e.key==="Escape"){kapa(a,true);}});});'
  's.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-sk-hep]");if(!b||!hep)return;gor("hepsi");'
  'var c=hep.querySelector(\'.vg-cip button[data-k="dizi"][data-d="\'+b.getAttribute("data-sk-hep")+\'"]\');if(c)c.click();hep.scrollIntoView({block:"start",behavior:az?"auto":"smooth"});});'
  'var now=Date.now();[].forEach.call(s.querySelectorAll(".sk-dk[data-tarih]"),function(k){var t=k.getAttribute("data-tarih");if(t&&now-new Date(t+"T00:00:00").getTime()<7*864e5)k.classList.add("yeni");});'
  'gor(/^#(hepsi|dizi=|brans=|d-)/.test(location.hash)?"hepsi":"sokak");'
  'if(/^#skp-[a-z0-9-]+$/.test(location.hash)){var hp=s.querySelector(\'.sk-on[aria-controls="\'+location.hash.slice(1)+\'"]\');if(hp){ac(hp);pn(hp).scrollIntoView({block:"start",behavior:"auto"});}}})();')
SK_EK = "<script>" + SK_JS + "</script>"
def sk_ekle(h):
    if ('class="sk"' not in h and 'class="sk sk-en"' not in h) or "/*sk*/" in h: return h
    _a, _b, _c = h.rpartition("</body>"); assert _b, "sokak: </body> yok"; h = _a + SK_EK + _b + _c
    if "Content-Security-Policy" in h:
        assert "script-src 'self' " in h, "sokak: CSP script-src bulunamadı"
        h = h.replace("script-src 'self' ", "script-src 'self' 'sha256-" + base64.b64encode(hashlib.sha256(SK_JS.encode()).digest()).decode() + "' ", 1)
    return h
