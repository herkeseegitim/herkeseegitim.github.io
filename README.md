# herkeseegitim.com

Herkese Eğitim'in sitesi. Sayfalar `build.py` ile `data/icerik.json`'dan üretilir; GitHub her gönderide ve her gece 00:10'da siteyi yeniden üretip yayınlar.

## Yeni içerik nasıl eklenir
Yalnız `data/icerik.json` değişir, sayfalara elle dokunulmaz.

- **Yeni atölye ya da araç:** `urunler` listesine bir kayıt: `id`, `ad`, `tur` (arac, atolye, oyun), `lansman` (YYYY-AA-GG), `sinif` (["7"] ya da ["hepsi"]), `brans` (["matematik"]), `kazanim` (öğrenme çıktısı kodu, ["MAT.7.1.7"]), `url`, `video` (YouTube kimliği). Kapak `data/kapak/<id>.png`, tek dosya HTML `data/canta/`. Sitede doğrudan oynanacak tek dosya ürün `build.py` içindeki `OYNA` kümesine girer; dosya `/oyna/<id>/` adresine değişmeden kopyalanır. Anlatım metni `build.py` içindeki `URUN` sözlüğüne. Lansman tarihi gelene kadar sitede "yakında" görünür.
- **Yeni video:** `videolar` listesine: `id`, `baslik`, `dizi` (tahmin, atasozu, didi, bekleyis, unutulmaya, nesnelerin-masallari, ozel-gun, bilgisayarin-icinde, tanitim; yeni dizi `build.py` DIZI ile `src/sayfalar.py` VRENK ve VSIRA'ya birlikte girer), `urun`, `tarih`, isteğe bağlı `metin` (cevabın düz metni), `platformlar` (`ig`, `tt`, `x` adresleri). Kapak `data/kapak/<id>.png`.
- **Yeni İngilizce video (Two Ways):** `videolar` listesine GİRMEZ; `videolar_en` listesine: `id`, `baslik` (YouTube başlığı aynen, sonu "| Two Ways"), `tarih`, `no` (bölüm no), `tr` (aynı bölümün Türkçe video kimliği, Türkçesi sitedeyse). Kapak `data/kapak/<id>.png`, 562x1000. Yalnız yayına girmiş (oEmbed 200) bölüm eklenir. Sayfası `/en/two-ways/<başlıktan-adres>/` kendiliğinden çıkar; `tr` varsa Türkçe video sayfasıyla hreflang ile bağlanır.
- **Yeni atasözü:** `atasozleri` listesine: `no`, `soz`, `soru`, `anlam`, `sozcuk` ({kelime, anlam}), `video`, `tarih`.
- **Takvim:** `build.py` içindeki `takvim`.

## Görünüm: vapur yolculuğu
- Ana sayfanın gövdesi `src/anasayfa.py`, iç sayfaların kabuğu `src/vapur.py`: `build.py` sayfaları kurar, en sonda bu ikisi giydirir. Adres ve metin burada değişmez.
- Çizimler, müzik, css ve js `yolculuk/` içinde. Örümcekli başlık sahneleri `yolculuk/bas/`; başlık yazıları `yolculuk/bas/sayfa.json`.
- Yeni bir klasör açılırsa `src/vapur.py` içindeki `ONEK` listesine hangi durağa ait olduğu yazılır. Yazılmazsa sayfa Araçlar durağında durur ve kurulum "UYARI: kabuk" der, yayın durmaz.

## Kurallar
Çerez ve takip yok. Ziyaretler GoatCounter ile kişisel veri toplanmadan sayılır (yalnız site sayfalarında; araç, atölye, oyun ve çanta dosyalarında sayaç yok). Başka dış istek yok; YouTube videosu dokununca yüklenir. Okul adı yok. Metin kısa, süssüz, ünlemsiz; hitap "siz".
