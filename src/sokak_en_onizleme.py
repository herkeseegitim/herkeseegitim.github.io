# /en/videos/ (KARAR #300, İdiye 26 Ara 18:05 'ok'): İngilizce Sokak gerçek sayfa; hreflang TR /videolar/ ile eşli, EN menüdeki Videos buraya gider.
# (KARAR #279'daki /en/_sokak-onizleme/ ön izleme sayfası kalktı, yayına girmez.)
# Yalnız İngilizce videosu olan diziler (videolar_en). Tabelalar İngilizce.
def _sken_anahtar(v):
    if v["dizi"] == "whats-inside": return ("museum", "Museum of Lost Tools") if (v.get("etiket") == "Museum of Lost Tools" or "Museum of Lost Tools" in (v.get("baslik") or "")) else ("whats-inside", "What's Inside?")
    return {"two-ways": ("two-ways", "Two Ways"), "tools": ("tools", "Tools"), "which-one-is-real": ("which-one-is-real", "Which One Is Real?"), "your-sentence-animated": ("your-sentence-animated", "Your Sentence, Animated")}.get(v["dizi"], (v["dizi"], v["dizi"]))
_SKEN_RENK = {"museum": "var(--cet)", "whats-inside": "var(--pet)", "two-ways": "var(--gul)", "tools": "var(--tur)", "which-one-is-real": "var(--mor)", "your-sentence-animated": "var(--pet)"}
def _sken_kart(v, ad):
    href = en_bolum(v) if v["dizi"] == "two-ways" else f'https://www.youtube.com/watch?v={v["id"]}'
    img = f'<img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="420" height="746">' if v.get("kapak_w") else ""
    return (f'<li class="vg-k" data-dizi="{E(_sken_anahtar(v)[0])}" style="--r:{_SKEN_RENK.get(_sken_anahtar(v)[0], "var(--sol)")}"><a href="{E(href)}"><span class="vg-g">{img}</span>'
            f'<span class="vg-dz">{E(ad)}</span><b>{E(v["kisa_ad"])}</b><span class="vg-a">{_tarih_en(v["tarih"])}</span></a></li>')
def sk_en_diziler():
    g = {}
    for v in sorted(videolar_en, key=lambda v: (v.get("tarih") or "", v.get("no") or 0), reverse=True):
        k, ad = _sken_anahtar(v); g.setdefault(k, (ad, []))[1].append(v)
    out = []
    for k, (ad, l) in g.items():
        son = next((v for v in l if v.get("kapak_w")), l[0])
        out.append(dict(anahtar=k, ad=ad, n=len(l), son_tarih=max(v["tarih"] for v in l), kapak=son.get("kapak_w"), dik=True,
                        renk=_SKEN_RENK.get(k, "var(--sol)"), href=f"#skp-{k}", ic="".join(_sken_kart(v, ad) for v in l[:12])))
    return sorted(out, key=lambda d: d["son_tarih"], reverse=True)
_sken_film = (FL_ANA_CSS + fl_ana_kart(FILM_EN_ANA, True)) if globals().get("FILM_EN") else ""
_sken_ic = SK_CSS + f'''<section id="english" class="en-pbas"><h1>In English · Videos</h1><p>Videos made in English, one shop for each series.</p>
<div class="sk sk-en"><div class="sk-sokak">{sokak_html(sk_en_diziler(), _sken_film, en=True)}</div></div></section>'''
yaz("/en/videos/", bas("Videos | Herkese Eğitim", "Short videos from Herkese Eğitim in English: the Museum of Lost Tools, Two Ways, Your Sentence, Animated, and Turkish proverbs with English subtitles.", "/en/videos/", ek_head=_EB_VT_CSS, dil="en", alt=[("tr", "/videolar/"), ("en", "/en/videos/")])
    + _EN_UST + f'<main id="ana" class="sayfa en"><div class="w">{_ske_yol if (_ske_yol := _en_yol(("Videos", None))) else ""}{_sken_ic}</div></main>{_EN_ALT}')
