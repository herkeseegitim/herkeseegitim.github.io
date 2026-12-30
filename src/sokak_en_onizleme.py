# /en/videos/ (KARAR #300, İdiye 26 Ara 18:05 'ok'): İngilizce Sokak gerçek sayfa; hreflang TR /videolar/ ile eşli, EN menüdeki Videos buraya gider.
# (KARAR #279'daki /en/_sokak-onizleme/ ön izleme sayfası kalktı, yayına girmez.)
# Yalnız İngilizce videosu olan diziler (videolar_en). Tabelalar İngilizce.
def _sken_anahtar(v):
    if v["dizi"] == "whats-inside": return ("museum", "Museum of Lost Tools")  # g206: İçinde Ne Var? dizi olarak kapandı; sayfaları müzede
    return {"two-ways": ("two-ways", "Two Ways"), "tools": ("tools", "Tools"), "which-one-is-real": ("which-one-is-real", "Which One Is Real?"), "your-sentence-animated": ("your-sentence-animated", "Your Sentence, Animated")}.get(v["dizi"], (v["dizi"], v["dizi"]))
_SKEN_RENK = {"museum": "var(--cet)", "two-ways": "var(--gul)", "tools": "var(--tur)", "which-one-is-real": "var(--mor)", "your-sentence-animated": "var(--pet)"}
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
# İdiye 30 Ara 07:23: The Wait ve Fading Words kartları /videolar/ yerine buraya açılır. Videolar Türkçe konuşur (açıklamada yazar), adları burada İngilizce; İngilizce adı yazılmayan bölüm listeye girmez.
_SKEN_TR = {"bekleyis": ("The Wait", "Spoken in Turkish. One question, one number: guess how long people waited", "var(--sol)"),
            "unutulmaya": ("Fading Words", "Spoken in Turkish. Old Turkish words few people use today", "var(--mor)")}
_SKEN_AD = {
 "p5AF9Zlsnkc": "How many years did it take to get a phone line at home?", "L-XhoY3MoEU": "How many minutes did it take to download a song?",
 "4JMRacCwMJg": "How many hours did it take to call another city?", "jtRr5Z8SpRw": "How many minutes did it take to fill a cassette?",
 "RzAEDDnU624": "How many minutes did you wait for a dial tone?", "6xAZ1TTKIzs": "How many days did you wait for your photos?",
 "rIHzum97OX4": "How many minutes did you wait for a CD to burn?", "QgLW5f_9L3Y": "How long did we wait, and for what? Episodes 1 to 7",
 "Y994842WmGw": "How many minutes did you wait for a one-page fax?", "1-Z9t148Aac": "How many seconds before you gave your seat to an elder?",
 "wIl4DScQn6g": "How many years did you wait for colour TV?", "F0oL7wBv0Jo": "How many days did you wait for your exam results?",
 "08r8nrODMLk": "How many days did you wait for the gas bottle seller?", "7nhS2k_ZSI8": "How many years did you wait for a second TV channel?",
 "uL6t7sK6zlE": "How many hours until you were called home from play?", "GEtBxOUhjuo": "How many minutes did you turn the aerial for a picture?",
 "hfXEebQ04nk": "How many hours did you wait for TV to come on air?", "uJOlzZkl0DM": "How long did we wait, and for what? Episodes 8 to 14",
 "Q-vX7IGHn-I": "How many minutes before you helped an elder?", "mOO9Yk1x1zY": "How many days did a village wait for a letter?",
 "d92rM_DH2XU": "A long queue at the phone box: what would you do?", "A02kitmOyEI": "Where did the census takers go?",
 "-1VzikG1o3Q": "What happened to the passport?", "hKok6M0JhiI": "What happened to the waiting list for a car?",
 "7xHLD7CMsHE": "How many years did women wait for the right to vote and be elected?", "ZPZu_Jvotbc": "What happened to newspaper coupons?",
 "a-Xr9_fVw0w": "How many years did you wait for AI to arrive?",
 "ClAZvVzsNaY": "What does “testi” mean?", "ngdBZNMQV3E": "What does “yel” mean?", "ujNAEOFcEzw": "What does “akçe” really mean?",
 "D2ZAWUei7N0": "What does “harman” mean?", "K2OomrrfVug": "What does “yonga” mean?", "8zhKB5SBW9c": "What does “mektep” mean?",
 "ASerdWQ_2Mk": "What does “muallim” mean?", "SXmj4mRFXgo": "What does “çuvaldız” mean?", "sw4iZ8mHlAU": "What does “arşın” mean?", "iIW8OqP2_bg": "What does “okka” mean?"}
def _sken_tr():
    out = []
    for k, (ad, acik, renk) in _SKEN_TR.items():
        l = [v for v in videolar if v.get("dizi") == k and v["id"] in _SKEN_AD]
        if not l: continue
        son = next((v for v in l if v.get("kapak_w")), l[0]); ic = ""
        for v in l:
            img = f'<img src="{E(v["kapak_w"])}" alt="" loading="lazy" width="420" height="746">' if v.get("kapak_w") else ""
            ic += (f'<li class="vg-k" data-dizi="{k}" style="--r:{renk}"><a href="https://www.youtube.com/watch?v={E(v["id"])}"><span class="vg-g">{img}</span>'
                   f'<span class="vg-dz">{ad}</span><b>{E(_SKEN_AD[v["id"]])}</b><span class="vg-a">{_tarih_en(v["tarih"])}</span></a></li>')
        out.append(dict(anahtar=k, ad=ad, aciklama=acik, n=len(l), son_tarih=max(_vt(v) for v in l), kapak=son.get("kapak_w"), dik=True, renk=renk, href=f"#skp-{k}", ic=ic))
    return out
_sken_film = (FL_ANA_CSS + fl_ana_kart(FILM_EN_ANA, True)) if globals().get("FILM_EN") else ""
_sken_ic = SK_CSS + f'''<section id="english" class="en-pbas"><h1>In English · Videos</h1><p>Videos made in English, one shop for each series.</p>
<div class="sk sk-en"><div class="sk-sokak">{sokak_html(sorted(sk_en_diziler() + _sken_tr(), key=lambda d: d["son_tarih"], reverse=True), _sken_film, en=True)}</div></div></section>'''
yaz("/en/videos/", bas("Videos | Herkese Eğitim", "Short videos from Herkese Eğitim in English: the Museum of Lost Tools, Two Ways, Your Sentence, Animated, and Turkish proverbs with English subtitles.", "/en/videos/", ek_head=_EB_VT_CSS, dil="en", alt=[("tr", "/videolar/"), ("en", "/en/videos/")])
    + _EN_UST + f'<main id="ana" class="sayfa en"><div class="w">{_ske_yol if (_ske_yol := _en_yol(("Videos", None))) else ""}{_sken_ic}</div></main>{_EN_ALT}')
