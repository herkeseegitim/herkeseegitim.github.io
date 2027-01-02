# Oyunlar durağı (İdiye 1 Ocak: "oyunların kategorisi ya da amacı belli olmalı, insanlar bilinçli seçmeli", "sıfatları unutma").
# Başlık, küçük etiketteki sıfat ve oyunlar: (ad, adres, amaç). Amaç yalnız burada yazılır; durak, Araçlar kartları ve arama buradan okur.
# Yeni oyun: uygun başlığın altına bir satır. İngilizcesi olmayan oyun yalnız TR'de durur; boş kalan başlık hiç konmaz.
OYUN_GRUP = {
 "oyunlar": [
  ("Eskiyi keşfedin", "gizemli", [
   ("Çekmece seni tanıyor", "/oyna/cekmece/", "Eski eşyalardan yaşınızı bulur"),
   ("Vapur", "/oyna/vapur/", "Eski İstanbul'da karşıya geçersiniz"),
   ("Eşyası gitti", "/oyna/esyasi-gitti/", "Sözlerdeki eski eşyayı bulursunuz")]),
  ("Yapay zekâyı tanıyın", "merak uyandıran", [
   ("Bunu Kim Söyledi?", "/oyna/bunu-kim-soyledi/", "İnanmadan önce kaynağını sorarsınız")]),
  ("Matematikle düşünün", "şaşırtıcı", [
   ("Kaç fener lazım?", "/oyna/tek-isik/", "Işığı izler, kuralı bulursunuz")]),
  ("Gülün, eğlenin", "hayal gücü yüksek", [
   ("2050 Kazısı", "/oyna/2050-kazisi/", "Bugüne gelecekten bakarsınız"),
   ("Ertelenenler", "/oyna/ertelenenler/", "Ertelediğiniz iş müzelik olur"),
   ("Tuttum!", "/oyna/tuttum/", "Kıymetliyi tutar, yoranı bırakırsınız")]),
  ("Sınıfça oynayın", "eğlenceli", [
   ("Atasözü oyunu", "/oyna/atasozu-oyunu/", "Eksik sözcüğü bulursunuz"),
   ("Ritim Meyveleri", "/oyna/ritim-meyveleri/", "Birlikte ritim tutarsınız")])],
 "games": [
  ("Explore old things", "mysterious", [
   ("The drawer knows you", "/en/play/the-drawer/", "It guesses your age from old things"),
   ("Ferry", "/en/play/ferry/", "Cross the Bosphorus in old Istanbul"),
   ("The word stayed", "/en/play/the-word-stayed/", "Find the old thing inside a saying")]),
  ("Get to know AI", "curious", [
   ("Says Who?", "/en/play/says-who/", "Find the source before you believe it")]),
  ("Think with maths", "surprising", [
   ("How Many Lanterns?", "/en/play/how-many-lanterns/", "Follow the light, find the rule")]),
  ("Have a laugh", "imaginative", [
   ("2050 Dig", "/en/play/2050-dig/", "See today's things from the future"),
   ("Museum of Later", "/en/play/museum-of-later/", "What you put off ends up in a museum"),
   ("Tuttum!", "/en/play/tuttum/", "Keep what matters, let the rest go")]),
  ("Play as a class", "fun", [
   ("Holidays", "/en/holidays-around-the-world/", "A class quiz on world holidays"),
   ("Rhythm Fruits", "/en/tools/rhythm-fruits/", "Tap out a rhythm together")])],
}
OYUN_AMAC = {u: am for _g in OYUN_GRUP.values() for _b, _s, _l in _g for _ad, u, am in _l}
# Kendi klasörü yerinde olmayan oyunun düğmesi konmaz; başlık boş kalırsa o da konmaz. Klasör gelince ikisi de kendiliğinden açılır.
OYUN_GRUP = {k: [(b, t, o) for b, t, l in g for o in [[x for x in l if x[1] not in ("/oyna/bunu-kim-soyledi/", "/en/play/says-who/") or os.path.exists(os.path.join(KOK, x[1].strip("/"), "index.html"))]] if o] for k, g in OYUN_GRUP.items()}
