"""Ana sayfa (/ ve /en/): vapur yolculuğu, bekleme salonu, iskele.
build.py en sonda çalıştırır, B = derlemenin bütün verisi. Eski ana sayfa yine bellekte kurulur: başlık, tanım, og, şema (<head>)
ve denetimler ondan gelir, burada yalnız gövde değişir. Çizimler, müzik, css ve js: yolculuk/. Küçük kapaklar burada üretilir (h-*.webp).
Duraklar: TR, EN. Kısa metinler: S. Rafın, televizyonun, sorunun, ödevin verisi derlemeden gelir; elle güncellenmez."""
import re,json,html,os,datetime,hashlib
from PIL import Image
e=html.escape; OUT=B["OUT"]
ESKI={"tr":open(OUT+"/index.html",encoding="utf-8").read(),"en":open(OUT+"/en/index.html",encoding="utf-8").read()}

# ============================================================= duraklar ve metinler
# (kimlik, cag, ada, menü adı, ad, cümle, bağlantılar[(ad,adres)], noktalar{nokta:(ad,adres)})
M='/icinde-ne-var/muze/'
TR=[
 ('muze',0,'muze-3','Müze','Kayıp Aletler Müzesi','Bir zamanlar her evde olan aletler gece burada bekliyor. Dokunun, içini açın.',
  [('Telefon',M+'telefon/'),('Kaset',M+'kaset/'),('Gaz lambası',M+'gaz-lambasi/'),('Video kaset',M+'video-kaset/'),('Ansiklopedi',M+'ansiklopedi/'),('Semaver','/icinde-ne-var/semaver-su-isiticisi/'),('Fotoğraf filmi',M+'fotograf-filmi/'),('Modem',M+'modem/'),('Bilyeli fare',M+'fare/'),('Disket','/icinde-ne-var/disket-usb/'),('Bütün vitrinler','/icinde-ne-var/'),('Müzeye girin',M)],
  {'telefon':('Çevirmeli telefon',M+'telefon/'),'kaset':('Kaset',M+'kaset/'),'gaz-lambasi':('Gaz lambası',M+'gaz-lambasi/'),'video-kaset':('Video kaset',M+'video-kaset/'),'ansiklopedi':('Ansiklopedi',M+'ansiklopedi/'),'semaver-su-isiticisi':('Semaver','/icinde-ne-var/semaver-su-isiticisi/'),'fotograf-filmi':('Fotoğraf filmi',M+'fotograf-filmi/'),'modem':('Modem',M+'modem/'),'fare':('Bilyeli fare',M+'fare/'),'disket-usb':('Disket ve USB','/icinde-ne-var/disket-usb/')}),
 ('vapur-iskelesi',0,'kiz-kulesi','','Vapur kalkıyor','Jetonu atın, güverteye çıkın, martıları doyurun.',
  [('Oyunu açın','/oyna/vapur/')],{'vapur':('Vapur kalkıyor','/oyna/vapur/')}),
 ('sozler',0,'sozler','Sözler','Sözler','Eskilerin sözleri ve unutulmaya yüz tutmuş sözcükler, kısa filmleriyle.',
  [('Atasözleri','/atasozleri/'),('Unutulan sözcükler','/videolar/#dizi=unutulmaya'),('Atasözü oyunu','/oyna/atasozu-oyunu/')],
  {'sozcukler':('Unutulan sözcükler','/videolar/#dizi=unutulmaya'),'atasozleri':('Atasözleri','/atasozleri/')}),
 ('izle',1,'izle','İzle','Açık hava sineması','Birkaç dakikalık filmler. Çoğunda tek söz yok, kâğıt ve hamur anlatıyor.',
  [('Filmler','/filmler/'),('Bütün videolar','/videolar/'),('İki Yol','/iki-yol/'),('Emin misin?','/emin-misin/')],
  {'perde':('Filmler','/filmler/'),'fener':('Bütün videolar','/videolar/')}),
 ('araclar',1,'araclar','Araçlar','Araçlar','Tarayıcıda açılan tahta, klavye dersi, saniyede bulan kitaplık ve dile gelen bir sandalye.',
  [('Çiztahta','/urun/ciztahta/'),('Yaztahta','/urun/yaztahta/'),('Vitrin','/vitrin/'),('Sıcak Sandalye','/sicak-sandalye/'),('Chrome eklentileri','/araclar/#eklentiler'),('Bütün araçlar','/araclar/')],
  {'ciztahta':('Çiztahta','/urun/ciztahta/'),'sicak-sandalye':('Sıcak Sandalye','/sicak-sandalye/'),'vitrin':('Vitrin','/vitrin/'),'yaztahta':('Yaztahta','/urun/yaztahta/'),'eklenti':('Chrome eklentileri','/araclar/#eklentiler')}),
 ('dersler',1,'dersler','Dersler','Dersler','Önce tahmin edin, sonra deneyin. Makara, bellek ve yüzde ekranda çalışıyor.',
  [('Basit Makineler','/urun/basit-makineler/'),('Bilgisayarın İçi','/urun/bilgisayarin-ici/'),('Yüzdeler','/urun/yuzdeler/'),('Kara Kutu','/oyna/kara-kutu/'),('Öğretmenim','/ogretmenim/'),('Bütün atölyeler','/atolyeler/')],
  {'basit-makineler':('Basit Makineler','/urun/basit-makineler/'),'bilgisayarin-ici':('Bilgisayarın İçi','/urun/bilgisayarin-ici/'),'yuzdeler':('Yüzdeler','/urun/yuzdeler/')}),
 ('oyunlar',1,'oyunlar','Oyunlar','Oyunlar','Hepsi tarayıcıda açılır. Birini seçin, vapur bekler.',
  B['OYUN_GRUP']['oyunlar'],
  {'ritim':('Ritim Meyveleri','/oyna/ritim-meyveleri/'),'ertelenenler':('Ertelenenler','/oyna/ertelenenler/'),'atasozu':('Atasözü oyunu','/oyna/atasozu-oyunu/'),'tatiller':('Dünyada tatiller (İngilizce)','/en/holidays-around-the-world/'),'vapur':('Vapur kalkıyor','/oyna/vapur/'),'kazi':('2050 Kazısı','/oyna/2050-kazisi/'),'esyasi':('Eşyası gitti, sözü kaldı','/oyna/esyasi-gitti/'),'cekmece':('Çekmece seni tanıyor','/oyna/cekmece/')}),
 ('bilinmeyen',1,'bilinmeyen','Bilinmeyen','Bilinmeyenin Kutusu','Bir konu yazın, insanlığın o konuda hâlâ bilmediğini öğrenin.',
  [('Kutuyu açın','/bilinmeyen/')],{'bilinmeyen':('Bilinmeyenin Kutusu','/bilinmeyen/')}),
 ('vitrin-2050',2,'vitrin-2050','','2050 Vitrini','Bugünün eşyaları kehribar içinde bulunmuş. Rehber ne işe yaradıklarını tahmin ediyor.',
  [('Telefon','/2050/telefon/'),('Direksiyon','/2050/direksiyon/'),('Kumanda','/2050/kumanda/'),('Şifre','/2050/sifre/'),('2050’ye girin','/2050/')],
  {'direksiyon':('Direksiyon','/2050/direksiyon/'),'kumanda':('Kumanda','/2050/kumanda/'),'telefon':('Telefon','/2050/telefon/'),'anahtarlik':('Anahtarlık','/2050/anahtarlik/'),'sarj-kablosu':('Şarj kablosu','/2050/sarj-kablosu/'),'arama-kutusu':('Arama kutusu','/2050/arama-kutusu/'),'sifre':('Şifre','/2050/sifre/'),'robot-degilim':('Robot değilim','/2050/robot-degilim/')}),
 ('kazi',2,'kazi','','2050 Kazısı','Toprağı fırçalayın, kehribarı çıkarın, müze etiketini siz yazın.',
  [('Kazıya başlayın','/oyna/2050-kazisi/')],{'kazi':('2050 Kazısı','/oyna/2050-kazisi/')}),
 ('ertelenenler',2,'ertelenenler','','Ertelenenler Müzesi','Ertelediğiniz işi yazın, komik etiketiyle vitrine girsin.',
  [('Vitrine koyun','/oyna/ertelenenler/')],{'ertelenenler':('Ertelenenler Müzesi','/oyna/ertelenenler/')}),
]
E_='/en/museum/'
EN=[
 ('museum',0,'muze-3','Museum','Museum of Lost Tools','Tools every home once had are waiting here at night. Pick one and open it up.',
  [('Dial phone',E_+'phone/'),('Cassette',E_+'cassette/'),('Kerosene lamp',E_+'kerosene-lamp/'),('Video tape',E_+'video-tape/'),('Encyclopedia',E_+'encyclopedia/'),('Samovar','/en/inside/semaver-su-isiticisi/'),('Photo film',E_+'photo-film/'),('Modem',E_+'modem/'),('Ball mouse',E_+'ball-mouse/'),('Floppy disk','/en/inside/disket-usb/'),('All display cases','/en/inside/'),('Enter the museum',E_)],
  {'telefon':('Dial phone',E_+'phone/'),'kaset':('Cassette',E_+'cassette/'),'gaz-lambasi':('Kerosene lamp',E_+'kerosene-lamp/'),'video-kaset':('Video tape',E_+'video-tape/'),'ansiklopedi':('Encyclopedia',E_+'encyclopedia/'),'semaver-su-isiticisi':('Samovar','/en/inside/semaver-su-isiticisi/'),'fotograf-filmi':('Photo film',E_+'photo-film/'),'modem':('Modem',E_+'modem/'),'fare':('Ball mouse',E_+'ball-mouse/'),'disket-usb':('Floppy & USB','/en/inside/disket-usb/')}),
 ('ferry-pier',0,'kiz-kulesi','','All aboard the Istanbul ferry','Drop the token, go on deck, feed the gulls.',
  [('Open the game','/en/play/ferry/')],{'vapur':('All aboard the Istanbul ferry','/en/play/ferry/')}),
 ('words',0,'sozler','Words','Turkish proverbs','What they say, word by word, and what they mean.',
  [('Proverbs','/en/proverbs/'),('Proverb game','/en/tools/proverb-game/')],
  {'atasozleri':('Turkish proverbs','/en/proverbs/')}),
 ('watch',1,'izle','Watch','The open‑air cinema','Films a few minutes long. Most have no words at all, only paper and clay.',
  [('Films','/en/films/'),('All videos','/en/videos/'),('Two Ways','/en/two-ways/'),('Are You Sure?','/en/are-you-sure/')],
  {'perde':('Films','/en/films/'),'fener':('All videos','/en/videos/')}),
 ('tools',1,'araclar','Tools','Tools','A whiteboard in your browser, a keyboard class, a library for your bookmarks and a chair that talks back.',
  [('Çiztahta','/en/tools/ciztahta/'),('Yaztahta','/en/tools/yaztahta/'),('Vitrin','/en/vitrin/'),('Grumpy Chair','/en/grumpy-chair/'),('Chrome extensions','/en/tools/#extensions'),('All tools','/en/tools/')],
  {'ciztahta':('Çiztahta','/en/tools/ciztahta/'),'sicak-sandalye':('Grumpy Chair','/en/grumpy-chair/'),'vitrin':('Vitrin','/en/vitrin/'),'yaztahta':('Yaztahta','/en/tools/yaztahta/'),'eklenti':('Chrome extensions','/en/tools/#extensions')}),
 ('lessons',1,'dersler','Lessons','Lessons','Guess first, then try it. Pulleys, memory and percentages run on the screen.',
  [('Simple machines','/en/tools/simple-machines/'),('Loops','/en/play/loops-simulator/'),('Inside the computer','/en/tools/inside-the-computer/'),('Percentages','/en/tools/percentages/')],
  {'basit-makineler':('Simple machines','/en/tools/simple-machines/'),'bilgisayarin-ici':('Inside the computer','/en/tools/inside-the-computer/'),'yuzdeler':('Percentages','/en/tools/percentages/')}),
 ('games',1,'oyunlar','Games','Games','They all open in your browser. Pick one, the ferry will wait.',
  B['OYUN_GRUP']['games'],
  {'ritim':('Rhythm Fruits','/en/tools/rhythm-fruits/'),'ertelenenler':('Museum of Later','/en/play/museum-of-later/'),'atasozu':('Proverb game','/en/tools/proverb-game/'),'tatiller':('Holidays Around the World','/en/holidays-around-the-world/'),'vapur':('Istanbul ferry','/en/play/ferry/'),'kazi':('2050 Dig','/en/play/2050-dig/'),'esyasi':('The object is gone. The word stayed.','/en/play/the-word-stayed/'),'cekmece':('The drawer knows you','/en/play/the-drawer/')}),
 ('unknown',1,'bilinmeyen','Unknown','The Box of the Unknown','Type a topic. The box tells you what humanity still does not know about it.',
  [('Open the box','/en/unknown/')],{'bilinmeyen':('The Box of the Unknown','/en/unknown/')}),
 ('case-2050',2,'vitrin-2050','','The 2050 Case','Things we use today, found in amber. The guide guesses what they were for.',
  [('Phone','/en/2050/phone/'),('Steering wheel','/en/2050/wheel/'),('Remote','/en/2050/remote/'),('Password','/en/2050/password/'),('Enter 2050','/en/2050/')],
  {'direksiyon':('Steering wheel','/en/2050/wheel/'),'kumanda':('Remote','/en/2050/remote/'),'telefon':('Phone','/en/2050/phone/'),'anahtarlik':('Keys','/en/2050/keys/'),'sarj-kablosu':('Charging cable','/en/2050/charging-cable/'),'arama-kutusu':('Search box','/en/2050/search-box/'),'sifre':('Password','/en/2050/password/'),'robot-degilim':('I’m not a robot','/en/2050/not-a-robot/')}),
 ('dig',2,'kazi','','2050 Dig','Brush away the soil, free the amber, write the museum label yourself.',
  [('Start digging','/en/play/2050-dig/')],{'kazi':('2050 Dig','/en/play/2050-dig/')}),
 ('later',2,'ertelenenler','','Museum of Later','Write down the job you keep putting off and see it on display with a funny label.',
  [('Put it on display','/en/play/museum-of-later/')],{'ertelenenler':('Museum of Later','/en/play/museum-of-later/')}),
]
# çalgılar: 2-4 ana sayfada, 5-8 öbür sayfalarda saklı (şarkı: Dokuz Sekiz)
CALGI={'tr':{'2':('Klarnet','Klarneti vapura alın','Klarnet vapura bindi.'),'3':('Darbuka','Darbukayı vapura alın','Darbuka vapura bindi.'),'4':('Kehribar kadehler','Kadehleri vapura alın','Kehribar kadehler vapura bindi.'),
 '5':('Bariton saksofon','Saksofonu vapura alın','Saksofon vapura bindi.'),'6':('Kanun','Kanunu vapura alın','Kanun vapura bindi.'),'7':('Akordeon','Akordeonu vapura alın','Akordeon vapura bindi.'),'8':('Tahta kaşık','Kaşıkları vapura alın','Tahta kaşıklar vapura bindi.')},
'en':{'2':('Clarinet','Take the clarinet aboard','The clarinet is aboard.'),'3':('Darbuka','Take the darbuka aboard','The darbuka is aboard.'),'4':('Amber glasses','Take the amber glasses aboard','The amber glasses are aboard.'),
 '5':('Baritone sax','Take the saxophone aboard','The saxophone is aboard.'),'6':('Kanun','Take the kanun aboard','The kanun is aboard.'),'7':('Accordion','Take the accordion aboard','The accordion is aboard.'),'8':('Wooden spoons','Take the spoons aboard','The wooden spoons are aboard.')}}
# güvertedeki yerleri: (no, sol %, alt %, genişlik %, resim); arka sıra önce
GUVERTE=(('6',28.5,80.2,13.4,'bugun-kanun'),('2',14.2,83.9,10.4,'dun-klarnet'),('3',19.4,84.2,9.8,'bugun-darbuka'),('4',28.2,84.4,9,'gelecek-kadehler'),('5',53.2,84.6,10,'bugun-saksofon'),('8',58.6,84.6,7.6,'bugun-kasik'),('7',67.4,87.2,14.5,'bugun-akordeon'))
S={'tr':dict(
 baslik='Herkese Eğitim',h1='Geçmişin bilgeliği, bugünün teknolojisi',
 alt='Öğretmen, öğrenci ve merak eden herkes için eski aletlerin müzesi, 2050 vitrini, kısa filmler, oyunlar, atasözleri ve derste açılan araçlar. Hepsi aynı vapurda.',
 bin='Vapura binin',kaydir='Kaydırın, vapur kalksın',ben='İdiye',ben2='Öğrenme ve öğretme aşkıyla.',
 atla='İçeriğe geç',menu='Ana menü',diger='EN',diger_l='English',ev='Herkese Eğitim ana sayfa',
 ses_ac='Müziği açın',ses_kapa='Müziği kapatın',onceki='Önceki iskele',sonraki='Sonraki iskele',hat='Vapurun uğradığı iskeleler',
 dun='Dün',bugun='Bugün',ge='2050',iskele='iskelesi',
 calgi=CALGI['tr'],
 ses_ipucu='Müziği açınca duyulur.',merhaba='MERHABA',
 son_b='Son iskele',son_c='Bütün çalgılar burada bir arada çalar.',ad_l='Vapurun adı ne olsun?',ad_i='Adınız ya da sınıfınız',ad_not='Yazdığınız ad yalnız bu cihazda kalır.',
 bize='Size de bir vapur yapalım mı?',
 zil='Zil çaldı',zil_a='Yarın yine buradayız. Çıkmadan bir ödev:',mik='Mıknatısları tahtada gezdirebilirsiniz.',
),'en':dict(
 baslik='Herkese Eğitim',h1='Yesterday’s wisdom, today’s technology',
 alt='For teachers, students and anyone curious: a museum of lost tools, a display case from 2050, short films, games, Turkish proverbs and tools for class. All on the same ferry.',
 bin='Come aboard',kaydir='Scroll and the ferry sets off',ben='İdiye',ben2='For the love of learning and teaching.',
 atla='Skip to content',menu='Main',diger='TR',diger_l='Türkçe',ev='Herkese Eğitim, English home',
 ses_ac='Turn the music on',ses_kapa='Turn the music off',onceki='Previous pier',sonraki='Next pier',hat='Piers on this route',
 dun='Yesterday',bugun='Today',ge='2050',iskele='pier',
 calgi=CALGI['en'],
 ses_ipucu='Turn the music on to hear it.',merhaba='HELLO',
 son_b='Last pier',son_c='Every instrument plays together here.',ad_l='What should we call the ferry?',ad_i='Your name or your class',ad_not='The name stays on this device only.',
 bize='Shall we build a ferry for you too?',
 zil='The bell rang',zil_a='See you tomorrow. One piece of homework before you go:',mik='You can move the magnets around the board.',
)}

# ============================================================= yolculuk
CAG=('dun','bugun','gelecek')
# ada -> (w,h,[katman...]) katman=(dosya, sınıf, pivot, süre)
A={
'muze-1':(60,46,'dun',[('muze-1',),('muze-1-isik','a-yan','71.4% 54%','2.6s'),('muze-1-kadran','a-tit','19.13% 70.18%','2.8s'),('muze-1-durak',),('muze-1-alev','a-alev','71.4% 57%','1.3s')]),
'muze-2':(60,39,'dun',[('muze-2',),('muze-2-makara1','a-do','39.92% 38.7%','7.75s'),('muze-2-makara2','a-do','58.26% 40.42%','7.75s'),('muze-2-kalem',),('muze-2-isik','a-adm','','1.1s')]),
'muze-3':(60,56,'dun',[('muze-3',),('muze-3-isin','a-yan','82.45% 45.6%','2.6s'),('muze-3-kadran','a-tit','17.55% 52.59%','2.8s'),('muze-3-durak',),('muze-3-alev','a-alev','82.45% 46.3%','1.3s'),('muze-3-makara1','a-do','42.79% 43.56%','7.75s'),('muze-3-makara2','a-do','57.26% 44.38%','7.75s'),('muze-3-kalem',),('muze-3-isik','a-adm','','1.1s')]),
'kiz-kulesi':(36,40,'dun',[('kiz-kulesi',)]),
'sozler':(60,38,'dun',[('sozler',),('sozler-damla','a-dam','','3.2s'),('sozler-yaprak','a-suz','','9s')]),
'izle':(60,50,'bugun',[('izle',),('PERDE',),('izle-huzme','a-yan','','1.8s'),('izle-balon','a-sal','71% 73.5%','4.4s')]),
'araclar':(60,50,'bugun',[('araclar',),('araclar-buhar','a-alev','49.3% 31.7%','2.4s'),('araclar-ucurtma','a-sal','88.3% 44.5%','5s')]),
'dersler':(60,50,'bugun',[('dersler',),('dersler-yuk','a-sal','33% 17.7%','4s')]),
'oyunlar':(60,50,'bugun2',[('oyunlar-vapur','a-sal','36.33% 51.23%','3.6s'),('oyunlar',),('oyunlar-cekmece',),('oyunlar-meyve','a-zip','16% 66.42%','.968s'),('oyunlar-telefon','a-tit','67.33% 45.33%','2.8s')]),
'bilinmeyen':(34,44,'bugun2',[('bilinmeyen-isik','a-yan','','3s'),('bilinmeyen-kapak','a-kapak','80.36% 63.58%','3.874s'),('bilinmeyen',),('bilinmeyen-goz','a-goz','','4.5s'),('bilinmeyen-yildiz','a-ucs','','7s')]),
'vitrin-2050':(60,50,'gelecek',[('vitrin-2050',)]),
'kazi':(60,50,'gelecek',[('kazi',),('kazi-firca','a-firca','57.7% 57.6%','1.937s')]),
'ertelenenler':(60,50,'gelecek',[('ertelenenler',)]),
}
NOK=json.load(open(B["KOK"]+"/src/anasayfa_nokta.json",encoding="utf-8"))
NOTA='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18V5l11-2.4V15.6" fill="none" stroke="currentColor" stroke-width="2.4"/><ellipse cx="6" cy="18.4" rx="3.6" ry="2.9" fill="currentColor"/><ellipse cx="17" cy="16" rx="3.6" ry="2.9" fill="currentColor"/></svg>'
OK_={'sozler':('2','klarnet','klarnet'),'izle':('3','darbuka','darbuka'),'ertelenenler':('4','kadehler','kadehler')}
# açık hava perdesinde dönen dört kare: en son açılan filmler
def perde(dil): return [film_g(f,dil) for f in (B['FILMLER'] if dil=='tr' else B['FILM_EN_ANA']) if (B['fl_acik'] if dil=='tr' else B['fl_en_acik'])(f)][-4:][::-1]
def ada(dil,i,d):
    kim,cag,ad,_,baslik,_,_,nok=d; w,h,on,kat=A[ad]; o=''
    for k in kat:
        if k[0]=='PERDE':
            o+='<div class="perde" style="left:13.9%;top:20.1%;width:51.6%;height:34.5%">'+''.join(f'<img data-src="{g}" alt="">' for g in perde(dil))+'</div>'; continue
        st=''
        if len(k)>1: st=f' class="{k[1]}" style="'+(f'transform-origin:{k[2]};' if k[2] else '')+f'animation-duration:{k[3]}"'
        o+=f'<img data-src="img/{on}-{k[0]}.webp" alt=""{st}>'
    if ad=='kiz-kulesi': o+='<img class="jeton" data-src="img/dun-jeton.webp" alt="">'
    for n in NOK[ad]:
        if n['id'] in nok:
            a,u=nok[n['id']]; o+=f'<a href="{u}" tabindex="-1" aria-hidden="true" style="left:{n["x"]}%;top:{n["y"]}%;width:{n["w"]}%;height:{n["h"]}%"><span>{e(a)}</span></a>'
    if ad in OK_:
        no,id_,_=OK_[ad]; n=next(x for x in NOK[ad] if x['id']==id_); c=S[dil]['calgi'][no]
        o+=f'<button class="calgi" type="button" tabindex="-1" data-c="{no}" aria-label="{e(c[1])}" style="left:{n["x"]}%;top:{n["y"]}%;width:{n["w"]}%;height:{n["h"]}%"><i>{NOTA}</i><i>{NOTA}</i></button>'
    return f'<div class="ada{' dolu' if ad=='muze-3' else ''}" data-i="{i}" style="--w:{w};--h:{h}">{o}</div>'
def gemi(g):
    s={'dun':'dun','bugun':'kil','gelecek':'kehribar'}.get(g,g)
    c=''.join(f'<span class="alt-c" data-c="{n}" hidden style="left:{x}%;top:{a}%;width:{w}%"><img data-src="img/{f}.webp" alt=""></span>' for n,x,a,w,f in GUVERTE)
    return f'<div class="gemi"><div class="gemi-i"><img class="g" data-src="img/gemi-{s}-kadran.webp" alt=""><img class="fin" data-src="img/my-finch.webp" alt=""><p class="fla"></p>{c}<img class="sefi" data-sef="kasik {s}" data-src="img/sef-{s}.webp" alt=""></div></div>'
def bul(on,liste): return ''.join(f'<div class="bul" data-x="{x}" data-p="{p}" style="--w:{w};--h:{h};top:{t}%"><img data-src="img/{on}-{f}.webp" alt=""></div>' for f,w,h,x,t,p in liste)
ARKA={
'dun':('<div class="gun" style="--w:30;--x:.62;--y:.1"><img class="a-do" style="animation-duration:160s" data-src="img/dun-gunes-dis.webp" alt=""><img class="a-ter" style="animation-duration:110s" data-src="img/dun-gunes-ic.webp" alt=""></div>'
  +bul('dun',[('bulut-1',26,12,12,14,.12),('bulut-2',17,7,58,27,.18),('bulut-1',22,10,112,9,.15),('bulut-2',17,7,150,24,.2),('bulut-1',26,12,190,16,.12)]),'istanbul'),
'bugun':('<div class="gun" style="--w:19;--x:.4;--y:.13"><img class="a-do" style="animation-duration:60s" data-src="img/bugun-gunes-isin.webp" alt=""><img data-src="img/bugun-gunes.webp" alt=""></div>'
  +bul('bugun',[('bulut-3',25,12,6,16,.12),('bulut-1',18,11.5,70,10,.16),('bulut-2',13,9,104,26,.2),('bulut-3',25,12,150,12,.12),('bulut-1',18,11.5,196,20,.16),('bulut-2',13,9,235,12,.2)]),''),
'gelecek':('<div class="gun" style="--w:30;--x:.42;--y:.08"><img class="a-do" style="animation-duration:120s" data-src="img/gelecek-gunes-isin.webp" alt=""><img data-src="img/gelecek-gunes-cekirdek.webp" alt=""></div>'
  +bul('gelecek',[('baloncuk-1',5,5,20,22,.14),('baloncuk-2',6,6,48,12,.2),('baloncuk-3',5,5,90,30,.16),('baloncuk-4',7,7,120,15,.22),('baloncuk-5',5,5,150,26,.14)]),'ufuk')}
DAL={'dun':(1,2,3),'bugun':(3,2,1),'gelecek':(3,2,1)}
def dal(c,s,k): n=DAL[c][k]; return f'<div class="dal {s}" data-c="{c}{n}"><i></i></div>'
CER='<div class="cer" data-b="{b}"><img data-src="img/bugun2-cerceve-{y}.webp" alt=""></div>'
def sahne(dil,D):
    o=''
    for k,c in enumerate(CAG):
        a,u=ARKA[c]; bs=[b for b in(k,k+1) if 0<b<3]
        o+=f'<div class="cag c{k}" data-k="{k}"><div class="ic">{a}'
        if u: o+=f'<div class="ufk {u}"></div>'
        o+=dal(c,'b',0)+'<div class="dny">'+''.join(ada(dil,i,d) for i,d in enumerate(D) if d[1]==k)+''.join(CER.format(b=b,y='arka') for b in bs)+'</div>'
        o+=dal(c,'m',1)+gemi(c)+'<div class="dny on">'+''.join(CER.format(b=b,y='on') for b in bs)+'</div>'+dal(c,'o',2)+'<div class="dny">'+''.join(f'<img class="kopuk" data-b="{b}" data-src="img/kopuk.webp" alt="">' for b in bs)+'</div></div></div>'
    return o
YON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>'
SIRA=['oyunlar','dersler','araclar','muze','izle','sozler','bilinmeyen']
ZIL='<svg class="zil-b" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6c-11 0-18 8-18 20v12l-6 8h48l-6-8V26C50 14 43 6 32 6z"/><circle cx="32" cy="52" r="5"/><rect x="29" y="1" width="6" height="7" rx="2"/></svg>'
# mıknatıslar: (kısa ad, adres, TR ad, EN ad, simge çizgisi)
MIK=[
('yt', 'https://www.youtube.com/@egitimtek', 'Video kanalımız', 'Our video channel', 'M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z'),
('ig', 'https://www.instagram.com/egitimtek/', 'Instagram', 'Instagram', 'M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.76 6.162 6.162 6.162 3.405 0 6.162-2.76 6.162-6.162 0-3.405-2.76-6.162-6.162-6.162zM12 16c-2.21 0-4-1.79-4-4s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405c0 .795-.646 1.44-1.44 1.44-.795 0-1.44-.646-1.44-1.44 0-.794.646-1.439 1.44-1.439.793-.001 1.44.645 1.44 1.439z'),
('fb', 'https://www.facebook.com/profile.php?id=100071231929402', 'Facebook', 'Facebook', 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z'),
('tt', 'https://www.tiktok.com/@egitimtek', 'TikTok', 'TikTok', 'M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z'),
('x', 'https://x.com/cincinosos', 'X', 'X', 'M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z'),
('in', 'https://www.linkedin.com/in/idiye/', 'LinkedIn', 'LinkedIn', 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z'),
('wp', 'https://egitimteknoloji.wordpress.com/', 'Blog', 'Blog', 'M21.469 6.825c.84 1.537 1.318 3.3 1.318 5.175 0 3.979-2.156 7.456-5.363 9.325l3.295-9.527c.615-1.54.82-2.771.82-3.864 0-.405-.026-.78-.07-1.11m-7.981.105c.647-.03 1.232-.105 1.232-.105.582-.075.514-.93-.067-.899 0 0-1.755.135-2.88.135-1.064 0-2.85-.15-2.85-.15-.585-.03-.661.855-.075.885 0 0 .54.061 1.125.09l1.68 4.605-2.37 7.08L5.354 6.9c.649-.03 1.234-.1 1.234-.1.585-.075.516-.93-.065-.896 0 0-1.746.138-2.874.138-.2 0-.438-.008-.69-.015C4.911 3.15 8.235 1.215 12 1.215c2.809 0 5.365 1.072 7.286 2.833-.046-.003-.091-.009-.141-.009-1.06 0-1.812.923-1.812 1.914 0 .89.513 1.643 1.06 2.531.411.72.89 1.643.89 2.977 0 .915-.354 1.994-.821 3.479l-1.075 3.585-3.9-11.61.001.014zM12 22.784c-1.059 0-2.081-.153-3.048-.437l3.237-9.406 3.315 9.087c.024.053.05.101.078.149-1.12.393-2.325.609-3.582.609M1.211 12c0-1.564.336-3.05.935-4.39L7.29 21.709C3.694 19.96 1.212 16.271 1.211 12M12 0C5.385 0 0 5.385 0 12s5.385 12 12 12 12-5.385 12-12S18.615 0 12 0'),
('gh', 'https://github.com/herkeseegitim', 'GitHub', 'GitHub', 'M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12'),
]
def ayak(dil):
    m='<div class="miknatis" role="list" aria-label="'+('Sosyal medya' if dil=='tr' else 'Social media')+'">'
    for k,u,t,n,c in MIK:
        a=t if dil=='tr' else n
        m+=f'<a role="listitem" class="m m-{k}" href="{e(u)}" target="_blank" rel="noopener" aria-label="{a}" title="{a}"><b><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{c}"/></svg></b></a>'
    return ZIL,(B['_oh'] if dil=='tr' else B['_en_odev']),m+'</div>'
ZARF='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 6h17v12.5h-17zM4 6.8l8 6.4 8-6.4"/></svg>'
MAIL=('herkeseegitimtek@gmail.com','mailto:herkeseegitimtek@gmail.com')
AYAK={'tr':[MAIL,('Filmler','/filmler/'),('2050','/2050/'),('Çanta','/canta/'),('Konu önerin','/konu/'),('Hakkında','/hakkinda/'),('Gizlilik','/gizlilik/')],'en':[MAIL,('Films','/en/films/'),('2050','/en/2050/'),('About','/en/about/'),('Privacy','/en/privacy/')]}
GIZ={'tr':'Sitede çerez yok, sizi tanıyan bir takip yok. Hangi sayfanın kaç kez açıldığı sayılır. Videolar siz dokunana kadar yüklenmez. Vapurunuzun adı ve bulduğunuz çalgılar kendi cihazınızda kalır. © 2026 Herkese Eğitim','en':'Herkese Eğitim is Turkish for “education for everyone”. No cookies, and nothing that identifies you. We count how many times each page is opened. Videos load only when you tap them. Your ferry’s name and the instruments you find stay on your own device. © 2026 Herkese Eğitim'}
IZLEDIN='<a class="izledin" id="izledin" href="#" hidden><img alt=""><div><small class="iz-k"></small><b class="iz-b"></b><span class="iz-i"></span></div></a>'  # biyografi bağlantısından gelen (?ig ?tt ?yt ?x ?li ?v=) için; ana.js doldurur
def gruplu(i,d,cag):  # Oyunlar durağı: başlıklar, sıfatlar, her oyunun amacı (src/oyunlar.py). Dar ekranda başlıklar düğme olur, seçilenin oyunları görünür
    k=d[0]; g=d[6]
    return (f'<section class="levha gr c{d[1]}" id="{k}" data-i="{i}" tabindex="-1" aria-labelledby="{k}-b"><div class="lv-ad"><small>{cag[d[1]]}</small><h2 id="{k}-b">{e(d[4])}</h2><p>{e(d[5])}</p></div><div class="lv-y">'
      f'<div class="gr-t n{len(g)}">'+''.join(f'<button type="button" aria-pressed="{"false" if j else "true"}" aria-controls="{k}-{j}"><b>{e(b)}</b><i>{e(s_)}</i></button>' for j,(b,s_,_) in enumerate(g))+'</div>'
      f'<div class="gr-k n{len(g)}">'+''.join(f'<div class="gr-p{"" if j else " s"}" id="{k}-{j}"><h3>{e(b)} <i>{e(s_)}</i></h3><ul>'+''.join(f'<li><a href="{u}"><b>{e(a)}</b> <span>{e(am)}</span></a></li>' for a,u,am in l)+'</ul></div>' for j,(b,s_,l) in enumerate(g))+'</div></div></section>')
def govde(dil):
    D,s=(TR,S['tr']) if dil=='tr' else (EN,S['en'])
    ad2kim={t[2]:e_[0] for t,e_ in zip(TR,D)}; menu={d[2]:d for d in D if d[3]}
    m2a={'oyunlar':'oyunlar','dersler':'dersler','araclar':'araclar','muze':'muze-3','izle':'izle','sozler':'sozler','bilinmeyen':'bilinmeyen'}
    MUZ='/icinde-ne-var/' if dil=='tr' else '/en/inside/'   # Müze menüden doğrudan kendi sayfasını açar (İdiye 30 Ara); durağa kaydırınca yine işaretlenir
    nav=''.join(f'<a href="{MUZ}" data-lev="{menu[m2a[k]][0]}">{e(menu[m2a[k]][3])}</a>' if k=='muze' else f'<a href="#{menu[m2a[k]][0]}">{e(menu[m2a[k]][3])}</a>' for k in SIRA)
    cag=(s['dun'],s['bugun'],s['ge'])
    lev=''
    for i,d in enumerate(D):
        if d[0] in B['OYUN_GRUP']: lev+=gruplu(i,d,cag); continue
        lev+=f'<section class="levha c{d[1]}" id="{d[0]}" data-i="{i}" tabindex="-1" aria-labelledby="{d[0]}-b"><div class="lv-ad"><small>{cag[d[1]]}</small><h2 id="{d[0]}-b">{e(d[4])}</h2></div><div class="lv-y"><p>{e(d[5])}</p><ul class="lv-l">'+''.join(f'<li><a href="{u}">{e(a)}</a></li>' for a,u in d[6])
        if d[2] in OK_:
            no=OK_[d[2]][0]; lev+=f'<li class="cg"><button type="button" class="calgi-d" data-c="{no}">{NOTA}{e(s["calgi"][no][1])}</button></li>'
        lev+='</ul></div></section>'
    h1=s['h1'].split(', '); zil,odev,mik=ayak(dil)
    veri=dict(merhaba=s['merhaba'],calgi=s['calgi'],ipucu=s['ses_ipucu'],ac=s['ses_ac'],kapa=s['ses_kapa'])
    sal,ek=salon(dil)
    return f'''<body>
<a class="atla" href="#{D[0][0]}">{s['atla']}</a>
<header class="yu"><a class="yu-ad" href="{'/' if dil=='tr' else '/en/'}" aria-label="{e(s['ev'])}"><img class="ev" src="/yolculuk/img/gulen-gemi.svg" width="34" height="34" alt="">Herkese Eğitim</a><nav aria-label="{s['menu']}">{nav}</nav>
<a class="yu-d" href="{'/en/' if dil=='tr' else '/'}" hreflang="{'en' if dil=='tr' else 'tr'}" lang="{'en' if dil=='tr' else 'tr'}" aria-label="{s['diger_l']}">{s['diger']}</a>
<button class="dur" type="button" aria-haspopup="dialog" aria-label="{'Sitede ara' if dil=='tr' else 'Search the site'}" title="{'Sitede ara' if dil=='tr' else 'Search the site'}"><img src="/yolculuk/durbun/simge.webp" width="38" height="38" alt=""><span>{'Ara' if dil=='tr' else 'Search'}</span></button>
<button class="ses"{' id="t-ses"' if dil=="tr" else ""} type="button" aria-pressed="false" aria-label="{s['ses_ac']}" title="{s['ses_ac']}" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 9.5v5h3.6l5.4 4.3V5.2L7.1 9.5z" fill="currentColor"/><path class="d" d="M16 8.6a5 5 0 0 1 0 6.8M18.8 6a9 9 0 0 1 0 12"/><path class="y" d="m16.5 9.7 4.8 4.8m0-4.8-4.8 4.8"/></svg></button></header>
<main>
<section class="ac" id="ana" aria-label="Herkese Eğitim"><div class="ac-s"><div class="ac-g"><div class="ac-cer">
<i class="ac-yan l"></i><i class="ac-yan r"></i><i class="ac-tepe"></i>
<img class="ac-tam ac-ilk" src="img/ac-ilk-fener.webp" alt=""><video class="ac-tam ac-v" muted playsinline preload="auto" tabindex="-1" aria-hidden="true"></video>
<div class="ac-hal ac-tam"><img class="ac-tam" src="img/ac-zemin-fener.webp" srcset="img/ac-zemin-fener-k.webp 900w,img/ac-zemin-fener.webp 1760w" sizes="(max-width:760px) 125vw,75vw" alt=""></div>
<div class="ac-hal ac-tam ac-gemi-g"><div class="ac-tam ac-gemi"><img class="g" src="img/ac-gemi-fener.webp" srcset="img/ac-gemi-fener-k.webp 900w,img/ac-gemi-fener.webp 1760w" sizes="(max-width:760px) 125vw,75vw" alt=""></div></div><div class="ac-hal ac-tam ac-su"><img src="img/ac-su-fener.webp" srcset="img/ac-su-fener-k.webp 900w,img/ac-su-fener.webp 1760w" sizes="(max-width:760px) 125vw,75vw" alt=""></div>
{''.join(f'<div class="ac-hal ac-k ac-{k}"><img{' data-sef="duz ac"' if k=="orumcek" else ""} src="img/ac-{k}{'-fener' if k in('ay','balon') else ''}.webp" alt=""></div>' for k in('balon','ay','orumcek','kus'))}
</div></div><div class="ac-y"><h1 id="h1"><span>{e(h1[0])},</span> <span>{e(h1[1])}</span></h1><p class="ac-a">{e(s['alt'])}</p>{IZLEDIN if dil=="tr" else ""}
<div class="ac-e"><a class="bin" href="#{D[0][0]}">{s['bin']} {YON.format('M12 4v15m-6-6 6 6 6-6')}</a><a class="ben" href="{'/hakkinda/' if dil=='tr' else '/en/about/'}"><img src="img/avatar.webp" alt="" width="54" height="54"><span>{s['ben']}<small>{s['ben2']}</small></span></a></div></div></div></section>
<div class="yol"><div class="yol-s"><div aria-hidden="true">{sahne(dil,D)}</div>{lev}
<nav class="rota" aria-label="{s['hat']}"><button type="button" class="r-o" aria-label="{s['onceki']}">{YON.format('m6 15 6-6 6 6')}</button><ol>{''.join(f'<li><button type="button" data-i="{i}" aria-label="{e(d[4])}"></button></li>' for i,d in enumerate(D))}</ol><button type="button" class="r-s" aria-label="{s['sonraki']}">{YON.format('m6 9 6 6 6-6')}</button></nav>
</div></div>
{sal}
</main>
<footer class="son" id="son"><div class="son-w"><div class="dal b" data-c="gece3"><i></i></div><div class="son-s"><picture><source media="(max-width:1100px)" srcset="img/bugun2-iskele-dar.webp"><img class="isk" loading="lazy" src="img/bugun2-iskele.webp" alt=""></picture><picture><source media="(max-width:1100px)" srcset="img/bugun2-iskele-dar-kuyruk.webp"><img class="isk k" loading="lazy" src="img/bugun2-iskele-kuyruk.webp" alt=""></picture><img class="isk c" loading="lazy" src="img/bugun2-iskele-can.webp" alt=""><img class="isk-isik" loading="lazy" src="img/bugun2-iskele-isik.webp" alt="">
<div class="pano"><div class="zil-blok">{zil}<div><p class="cikis-b">{s['zil']}</p><p class="cikis-a">{e(s['zil_a'])}</p></div></div>{odev}<div class="mik-kol">{mik}<p class="miknatis-not">{e(s['mik'])}</p></div></div></div>
<div class="dal m" data-c="gece2"><i></i></div>{gemi('gece')}<div class="dal o" data-c="gece1"><i></i></div>
<form class="son-f"><label for="gad">{s['ad_l']}</label><div class="son-k"><input id="gad" name="ad" maxlength="14" autocomplete="off" placeholder="{e(s['ad_i'])}"><p class="son-n">{s['ad_not']}</p><p class="son-b">{s['son_c']}</p><p class="son-q"><a href="{MAIL[1]}">{s['bize']}{ZARF}</a></p></div></form></div>
<div class="ayak"><ul>{''.join(f'<li><a href="{u}">{a}</a></li>' for a,u in AYAK[dil])}</ul><p class="fn"><img src="img/my-finch.webp" alt="" width="28" height="28">{'Claude ile birlikte hazırlandı' if dil=='tr' else 'Made together with Claude'}</p><p>{GIZ[dil]}</p></div></footer>
<p class="soz-c" role="status"></p>
<script type="application/json" id="yv">{json.dumps(veri,ensure_ascii=False)}</script>{ek}'''

# ============================================================= bekleme salonu: eski ana sayfada duran ne varsa
OYN='https://www.youtube.com/playlist?list='
W='https://www.youtube.com/watch?v='
URET={}
def img(yol,ad,w,h=None,kes=None):
    """sitedeki görselin yolculuğa sığan boyu, derlemede üretilir; asıl dosyaya dokunulmaz"""
    if ad not in URET:
        g=Image.open(OUT+yol).convert('RGB')
        if kes: g=g.crop(tuple(int(k*b) for k,b in zip(kes,(g.width,g.height)*2)))
        if h:
            o=w/h; b=g.width/g.height
            if b>o: k=int(g.height*o); x=(g.width-k)//2; g=g.crop((x,0,x+k,g.height))
            else: k=int(g.width/o); y=(g.height-k)//2; g=g.crop((0,y,g.width,y+k))
        g.resize((w,round(w*g.height/g.width)),Image.LANCZOS).save(f'{OUT}/yolculuk/img/h-{ad}.webp',quality=80,method=6); URET[ad]=(yol,w,h)
    assert URET[ad]==(yol,w,h),(ad,yol,URET[ad])
    return f'img/h-{ad}.webp'
def film_g(f,dil): k=(f if dil=='tr' else f['en']).get('k640') or f['k640']; return img(k,os.path.basename(k)[:-5],576,324)
def kisa_ad(u): return {'atasozu-oyunu':'Atasözü Oyunu'}.get(u['id'],u['ad'].replace(' Atölyesi',''))
OK='<svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
OYNA='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.2v15.6L20 12z" fill="currentColor"/></svg>'
def ks(x): return x.replace("&#x27;","’").replace("'","’")
def ust(b,a,oz=''): return f'<header class="sal-bas"{oz}><h2 id="sal-b">{b}</h2><p>{a}</p></header>'
def pano(b,s):
    return f'<div class="kalkis"><h3>{b}</h3><ul>'+''.join(f'<li{" id="+chr(34)+i+chr(34) if i else ""}><b>{k}</b><p>{m}</p><a href="{u}">{l}{OK}</a></li>' for i,k,m,u,l in s)+'</ul></div>'
# ------------------------------------------------------------- raf
RENK=['#E12745','#FFC928','#1746C6','#3FA44A','#8A56C8','#FF8A1F','#E12745','#1C9FB5','#FFC928']
def raf(oge,b,a,ids,bid,kac):
    o=f'<section class="raf" id="{ids}" aria-labelledby="{bid}"><h3 id="{bid}">{b}</h3><p class="alt">{a}</p><p class="kapi-s" id="kapi-sonuc" role="status"></p><ol class="raf-l n{kac}">'
    for n,x in enumerate(oge):
        i,ad,g,mt,kim,say,dg,veri=x[:8]; m=re.sub(r'\s+',' ',mt)
        gor=f'<span class="kt" style="--k:{RENK[n%9]}">'+(f'<img src="{g}" alt="" loading="lazy">' if g else f'<i>{ad}</i>')+'</span>'
        o+=f'<li id="{i}"{veri}><a class="kt-a" href="{say}" tabindex="-1" aria-hidden="true">{gor}</a><span class="tahta-r" aria-hidden="true"></span><div class="et"><span class="uy" hidden></span><h4><a href="{say}">{ad}</a></h4><p>{e(m)}</p><small>{kim}</small>{dg}</div>{x[8] if len(x)>8 else ""}</li>'
    return o+'</ol></section>'
def tv(b,a,ek,filmler,liste,alt,ids,bid,dil):
    """filmler: [(resim, küçük yazı, başlık, adres, saat ya da None)]"""
    f=filmler[0]
    o=f'<section class="tv-b" id="{ids}" aria-labelledby="{bid}"><div class="tv-k"><h3 id="{bid}">{b}</h3><p class="alt">{a}</p><div class="tv"><img src="img/salon-tv.webp" alt="" loading="lazy" width="900" height="794"><a class="tv-e" href="{f[3]}"><img class="bul" src="{f[0]}" alt="" loading="lazy"><img class="net" src="{f[0]}" alt="" loading="lazy"><span class="tv-o">{OYNA}</span><span class="gizli">{"İzle: " if dil=="tr" else "Watch: "}{f[2]}</span></a>'
    o+=f'<button class="dug d1" type="button" aria-label="{"Sonraki kanal" if dil=="tr" else "Next channel"}"></button><button class="dug d2" type="button" aria-label="{"Önceki kanal" if dil=="tr" else "Previous channel"}"></button></div><span class="sehpa" aria-hidden="true"></span><p class="tv-y"><small>{f[1]}</small><a href="{f[3]}">{f[2]}</a></p></div>'
    o+=f'<div class="prog"><h4>{ek}</h4><ol>'+''.join(f'<li{" id="+chr(34)+x[4]+chr(34) if len(x)>4 else ""}{" data-tarih="+chr(34)+x[5]+chr(34) if len(x)>5 else ""}><a href="{x[3]}" data-g="{x[0]}"><b>{x[2]}</b><small>{x[1]}</small></a></li>' for x in liste)+f'</ol>{alt}</div></section>'
    return o
def portre(b,k,dil):
    return f'<section class="biz" id="biz" aria-labelledby="biz-b"><h3 id="biz-b" class="gizli">{b}</h3>'+''.join(f'<figure><span class="cer-k"><img src="{g}" alt="{al}" loading="lazy" width="260" height="260"></span><figcaption><b>{ad}</b><span>{s}</span>{l}</figcaption></figure>' for g,al,ad,s,l in k)+'</section>'
def afis(k):
    return ''.join(f'<li id="{i}"><a href="{u}"><img src="{g}" alt="" loading="lazy" width="560" height="315"><b{" id="+chr(34)+i+"-b"+chr(34) if i in("notebooklm","padlet","wordwall") else ""}>{b}</b><span>{m}</span><em>{l}{OK}</em></a>{ek}</li>' for i,g,b,m,u,l,ek in k)

def tr():
    HEDEF={}
    o=ust('Bekleme salonu','Vapuru beklerken bakılacak çok şey var. Oturun, dokunun, karıştırın.')
    o+=pano('Kalkışlar',[('merak','Merak edenler','Her gün bir atasözü, 3 saniyelik tahmin soruları.','#gunun','Günün sorusu'),
     ('ogretmen','Öğretmenler','Tahtada açılan araçlar, öğrenme çıktısına bağlı atölyeler, çevrimdışı çanta.','#kitaplik','Oyuncak rafı'),
     ('ogrenci','Öğrenciler','Atölyelerde kendi hızında çalışma: tahmin eder, dener, sonucu görür.','#atolyeler','Atölyeler'),
     ('ogr-not','Veliler','Öğrenci atölyeyi öğretmeninin ya da sizin verdiğiniz adresten açar; hesap gerekmez.','#kapi','Üç soru')])
    # gişe
    S=[('kim','Kimsiniz?',[('ogretmen','Öğretmenim'),('veli','Veliyim'),('ogrenci','Öğrenciyim'),('merakli','Merak ettim')]),
       ('kademe','Hangi sınıf?',[('ilkokul','İlkokul'),('ortaokul','Ortaokul'),('lise','Lise')]),
       ('ihtiyac','Ne lazım?',[('tahta','Tahtada araç'),('giris','Derse giriş sorusu'),('atolye','Konuyu keşfettiren atölye'),('kendim','Evde kendi çalışma')])]
    o+='''<div class="gise"><div class="gise-t" aria-hidden="true">GİŞE</div><div class="cer-g"><form class="ara" role="search"><label for="ara">Ara: araç, atölye, atasözü, video</label><input id="ara" type="search" autocomplete="off" spellcheck="false" placeholder="yüzde, klavye, harman, makara" role="combobox" aria-expanded="false" aria-controls="ara-sonuc" aria-autocomplete="list"><div id="ara-sonuc" role="listbox" aria-label="Arama sonuçları" hidden></div><p class="gizli" id="ara-durum" role="status"></p></form>
<form class="kapi" id="kapi"><h3 id="kapi-b">Üç soru</h3><p class="alt">Seçtiklerinize uyanları rafın başına alırım. Seçiminiz yalnız bu cihazda kalır.</p>'''+''.join(f'<fieldset><legend>{b}</legend>'+''.join(f'<label class="blt"><input type="radio" name="{n}" value="{v}"><span>{y}</span></label>' for v,y in s)+'</fieldset>' for n,b,s in S)+'<div class="kapi-a"><a class="bin kp" href="#kitaplik">Rafa bak'+OK+'</a><button type="reset" class="sil">Seçimleri temizle</button></div></form></div></div>'
    V=json.loads(B['ana_veri']); gunno=(B['BUGUN']-datetime.date(1970,1,1)).days; g=V['gs'][gunno%len(V['gs'])]; soz=V['soz'][gunno%len(V['soz'])]
    o+=f'''<section class="saat-b" id="gunun" aria-labelledby="gs-b"><div class="saat"><img src="img/salon-saat.webp" alt="" loading="lazy" width="460" height="606"><button type="button" class="saat-d" aria-label="3 saniyeyi başlat"><span>3</span><small>saniye</small></button></div><div class="kgt"><h3 id="gs-b">3 saniye düşünün</h3><p class="alt">Her gün bir soru. Cevabı videosunda.</p><p class="gs-s">{e(g["s"])}</p><div class="gs-l">'''+''.join(f'<button type="button"><b>{h})</b> <span>{e(s)}</span></button>' for h,s in zip('ABC',g['se']))+f'''</div><p class="gs-c" role="status"></p><a class="gs-v" href="{g["u"]}">Videosu{OK}</a></div></section>'''
    # raf: kitaplıktaki ürünler (data/), sırası ve adresleri derlemeden
    def dgm(u):
        k=u['id']; mgz='chromewebstore' in (u['url'] or '')
        if u['durum']!='yayinda': return '<div class="dg"><span class="in">'+(("Bugün açılıyor" if u.get("bugun") else B['tarih_tr'](u["lansman"])) if u.get("lansman") else "Yakında")+'</span></div>'
        if mgz: return f'<div class="dg"><a class="qr" href="{u["url"]}">Mağazada aç</a><button type="button" class="in" data-q="{k}">Karekod</button></div>'
        if u['url']: return f'<div class="dg"><button type="button" class="qr" data-q="{k}">Tahtada aç</button></div>'
        return '<div class="dg">'+(f'<a class="qr" href="{u["oyna"]}">Oynayın</a>' if u.get('oyna') else '')+f'<a class="in" href="/indir/{k}.html" download="{e(u["dosya_ad"])}">İndir</a></div>'
    KES={'atasozu-oyunu':(0,.01,1,.76),'eklenti':(0,.172,1,.524)}; O=[]
    for u in B['urunler']:
        k=u['id']; hf=u is B['hafta_u']
        O.append(('u-'+k,e(kisa_ad(u)),img(u['kapak_w'],k,480,270,KES.get(k)) if u.get('kapak_w') else '',u['kisa'].replace("'","’"),e(u['sinif'])+(' · '+e(B['ETIKET']) if hf and B['ETIKET']=='Haftanın atölyesi' else ''),f'/urun/{k}/',dgm(u),
          f' data-kademe="{u["kademe"]}" data-ihtiyac="{u["ihtiyac"]}" data-kim="{u["kim"].replace("ı","i")}" data-tarih="{u.get("lansman") or ""}"','<span class="hedef" id="hafta"></span><span class="hedef" id="hafta-b"></span>' if hf else ''))
    for h in ('atolye','eklenti'):  # /#atolyeler ve /#eklentiler: rafta o türün ilki
        u=next(u for u in B['urunler'] if (u['tur']=='atolye' if h=='atolye' else 'chromewebstore' in (u['url'] or ''))); HEDEF[u['id']]={'atolye':'atolyeler','eklenti':'eklentiler'}[h]
    r=raf(O,'Oyuncak rafı','Hepsi ücretsiz, hesap istemez. Tahtada açmak için düğmeye dokunun: karekod ve kısa adres çıkar.','kitaplik','kit-b',4)
    for k,h in HEDEF.items():
        a=f'<h4><a href="/urun/{k}/"'; assert r.count(a)==1,k; r=r.replace(a,f'<h4 id="{h}"><a'+(' id="ek-b"' if h=='eklentiler' else '')+f' href="/urun/{k}/"')
    o+=r
    # televizyon
    # ilk kanal: en son açılan film; saati gelmemiş olanlar açılış saatinde ziyaretçinin tarayıcısında kanala girer
    def kanal(f): return film_g(f,'tr'),B['fl_ust'](f),e(f['soru'].replace("'","’")),e(B['fl_yt'](f['youtube'],B['FILM_LISTE']))
    acik=[f for f in B['FILMLER'] if B['fl_acik'](f)]
    zaman=[(f['acilis'],kanal(f)[0],B['fl_ust'](f),f['soru'],B['fl_yt'](f['youtube'],B['FILM_LISTE'])) for f in B['FILMLER'] if not B['fl_acik'](f) and f['youtube']]
    vid=B['videolar']; DZ=B['DIZI']; dis=B['ANA_DISI']
    son=sorted([v for v in vid if v.get('tarih') and v.get('dizi') not in dis],key=lambda v:v['tarih'],reverse=True)[:10]
    L=[(img(v['kapak_w'],'v-'+v['id'],340) if v.get('kapak_w') else 'img/salon-tv.webp',DZ.get(v.get('dizi'),('Kısa video',))[0],e((v.get('kisa_ad') or v['baslik']).replace("'","’")),B['video_sayfa'](v),'v-'+v['id'],v['tarih'][:10]) for v in son]
    say={d:sum(1 for v in vid if v.get('dizi')==d) for d in DZ}; SIR=['tahmin','atasozu','bekleyis','iki-yol','muze','unutulmaya','dogru-bilinen-yanlislar','ozel-gun','emin-misin','hikaye']
    cip=[(d,DZ[d][0],say[d]) for d in sorted(DZ,key=lambda d:SIR.index(d) if d in SIR else 99+(d=='tanitim')) if say[d] and d not in dis]
    alt='<ul class="cip">'+''.join(f'<li><a href="/videolar/#dizi={k}">{e(a)} <span>{n}</span></a></li>' for k,a,n in cip)+f'</ul><p class="hep"><a class="bin kp" href="/videolar/">Bütün videolar ({len(vid)}){OK}</a><a class="bin kp mv" href="/filmler/">Bütün filmler{OK}</a></p>'
    o+=tv('Salonun televizyonu','Düğmeleri çevirin, kanal değişsin.','Yeni videolar',[kanal(acik[-1])],L,alt,'videolar','vid-b','tr')
    # kara tahta
    o+='''<section class="kt-b" id="tahta" aria-labelledby="bsoz-b"><div class="kara"><div class="kara-y"><h3 id="bsoz-b">Bugünün atasözü</h3><p class="ts"><a href="'''+soz['u']+'''">'''+e(soz['s'])+'''</a></p></div><canvas aria-hidden="true"></canvas></div><div class="kara-a"><p id="t-ipucu">Bu tahta sizin de. Kalemi alın, yazın.</p><button type="button" id="t-kalem" aria-pressed="false">Kalem</button><button type="button" id="t-temizle">Temizle</button><a class="ts-a" href="'''+soz['u']+f'''">Anlamı ve videosu{OK}</a><a href="/atasozleri/">Bütün atasözleri{OK}</a></div></section>'''
    o+=portre('Biz kimiz?',[('img/avatar.webp','İdiye','İdiye','Öğrenme ve öğretme aşkıyla.',f'<a href="/hakkinda/">Hakkında{OK}</a>'),('img/my-finch.webp','My Finch: kâğıttan katlanmış ispinoz','My Finch','Kelimelerden hayat bulan bir ekip arkadaşı.','')],'tr')
    o+='<section class="afis" aria-labelledby="afis-b"><h3 id="afis-b">Nasıl kullanılır?</h3><ul>'+afis([(k,img(d['kapak_w'],'a-'+k,560,315),e(d['ad']),e(d['kisa']),d['liste'],'Bütün bölümler','') for k,d in(('notebooklm',B['NOTEBOOKLM']),('padlet',B['PADLET']),('wordwall',B['WORDWALL']))])+'</ul></section>'
    o+='''<section class="bvl" id="canta" aria-labelledby="canta-b"><div class="bvl-y"><h3 id="canta-b">Çanta</h3><p>Atölye ve araçları tek zip dosyasında indirin. Her dosya çift tıklayınca tarayıcıda açılır, internet istemez.</p></div><div class="bvl-g"><img src="img/salon-bavul.webp" alt="" loading="lazy" width="560" height="464"><ul>'''+''.join(f'<li><a href="/canta/#{k}">{a}</a></li>' for k,a in(('ogretmen','Öğretmen çantası'),('ogrenci','Öğrenci çantası'),('herkes','Herkes için')))+'</ul></div></section>'
    o+=B['qr_gizli']()+'<dialog id="kare" aria-labelledby="kare-b"><h3 id="kare-b"></h3><div class="kare-q"></div><p class="kare-a"></p><p class="kare-i">Adresi tahtadaki tarayıcıya yazın ya da karekodu telefonla okutun.</p><div class="dg"><a class="qr" href="#">Bu cihazda aç</a><button type="button" class="in kare-k">Kapat</button></div></dialog>'
    veri=dict(gs=V['gs'],soz=V['soz'],film=zaman,qr={u['id']:(kisa_ad(u),u['url']) for u in B['urunler'] if u['durum']=='yayinda' and u['url']})
    return o,veri

def en():
    n=ESKI['en']
    o=ust('The waiting room','The ferry leaves when you scroll. Until then, touch everything.')
    o+=pano('Departures',[('','Film lovers','Paper birds, one lost sock, a machine built from thirteen first tries.','#series','Series'),
     ('','Teachers','Free tools and games for the board. No account.','#teachers','The toy shelf'),
     ('','Curious people','A Turkish proverb, word by word. Tap a word.','#tahta','The blackboard'),
     ('','Everyone else','Turkish videos you can follow without a word of Turkish.','#turkish','Postcards')])
    kes=lambda x: x.replace("'","’")
    def kanal(f): x=f['en']; return film_g(f,'en'),e(kes(x['dizi'])),e(kes(x['soru'])),e(B['fl_en_yt'](f))
    FE=B['FILM_EN_ANA']; acik=[f for f in FE if B['fl_en_acik'](f)]
    za=[(B['fl_en_ac'](f),film_g(f,'en'),kes(f['en']['dizi']),kes(f['en']['soru']),B['fl_en_yt'](f)) for f in FE if not B['fl_en_acik'](f)]
    L=[kanal(f) for f in acik[-4:][::-1]]+[
     (img('/img/dizi-your-sentence.webp','dizi-your-sentence',576,364),'Your Sentence, Animated','Sentences people posted on X, acted out by paper birds.',OYN+'PLM8KuLKeuEww'),(img('/img/en-v-rs_VLEBGBKE.webp','en-v-rs_VLEBGBKE',340),'Two Ways','The same child on two different paths, without words.','/en/two-ways/'),(img('/img/dizi-museum.webp','dizi-museum',576,364),'Museum of Lost Tools','A small online museum of things we stopped using.','/en/museum/')]
    yak=sorted([(B['fl_en_ac'](f),kes(f['en']['dizi'])) for f in B['FILM_EN'] if B['fl_en_ac'](f)>B['_an']]); sk=all(z[11:]=='20:00' for z,_ in yak)
    gun=lambda z: (lambda t: t.split(', ')[0] if sk else t)(B['fl_tarih_en'](z))
    alt=(f'<h5>Coming up{", 8 pm Istanbul time" if sk else ", Istanbul time"}</h5><ul class="yak">'+''.join(f'<li data-t="{z}"><b>{gun(z)}</b> {e(a)}</li>' for z,a in yak)+'</ul>' if yak else '')+f'<p class="hep"><a class="bin kp" href="/en/films/">All films{OK}</a><a class="bin kp mv" href="/en/videos/">All videos{OK}</a><a class="bin kp mv" href="/en/are-you-sure/">Are You Sure?{OK}</a><a class="bin kp mv" href="https://www.youtube.com/@MyFinchFilms">My Finch Films{OK}</a></p>'
    o+=tv('Series','Turn the knobs and the channel changes.','Programme',[kanal(acik[-1])],L,alt,'series','series-b','en')
    H=[('','The drawer knows you',img('/en/play/the-drawer/og.png','the-drawer-en',480,270),'Seven things come out, it watches your hands, it guesses your age.','New game','/en/play/the-drawer/'),
     ('','Tuttum! (Got it!)',img('/en/play/tuttum/og.png','tuttum-en',480,270),'The cat pushes things off the table. Catch what matters just above the floor, let go of what wears you out.','New game','/en/play/tuttum/'),
     ('','Museum of Later',img('/img/ertelenenler-kart-en.webp','ertelenen-en',480,270),'Type something you keep putting off. It gets a museum case and a funny label. Do it, and the exhibit runs away.','New game','/en/play/museum-of-later/'),
     ('','2050 Dig',img('/img/kazi-sahne-en.webp','kazi-en',480,270,(0,.18,1,.82)),'Brush the soil until something from today comes out in amber. No one knows what it is. You write the museum label.','Game','/en/play/2050-dig/'),
     ('','All aboard the Istanbul ferry',img('/img/vapur-kart-en.webp','vapur-en',480,270),'Drop the token, go on deck, feed the gulls. Plays in your browser, with sound.','Game','/en/play/ferry/'),
     ('','The object is gone. The word stayed.',img('/en/play/the-word-stayed/the-word-stayed-preview-en-v2.jpg','soz-en',480,270),'Seven museum pieces in one text.','Game','/en/play/the-word-stayed/'),
     ('','The Box of the Unknown',img('/en/unknown/og.png','kutu-en',480,270),'Type a topic. The box tells you what humanity still does not know about it, with sources.','Web page','/en/unknown/'),
     ('','Holidays Around the World','','Teams take turns. A right answer opens one square. Play all 36 questions in your browser.','Classroom game, free','/en/holidays-around-the-world/'),
     ('','ÇizTahta',img('/img/en-v-ydp5nstgcnI.webp','ciztahta-en',480,270),'A whiteboard that opens in your browser. Open a PDF and write on every page. No account.','Browser tool','/en/tools/ciztahta/'),
     ('','YazTahta',img('/img/en-v-rl2sh79E0o0.webp','yaztahta-en',480,270),'Keyboard skills for grades 1 to 4. Where each key is and what it does. English interface, US layout.','Browser tool','/en/tools/yaztahta/'),
     ('','Rhythm Fruits','img/bugun2-oyunlar-meyve.webp','Tap a fruit and hear its name as a beat, one syllable per sound. Line fruits up and play your own rhythm. Has an English tab.','Classroom game','/en/tools/rhythm-fruits/')]
    for h in re.findall(r'"(/en/[^"]+/)"',str([k for k in B['_EB_BILET']]).replace("'",'"')):
        if h not in [x[5] for x in H]: print(f'UYARI: ana sayfa (EN) oyuncak rafında yok: {h}')
    r=raf([(f'en-r{i}',)+x[1:]+('','') for i,x in enumerate(H)],'The toy shelf','Free, open in your browser, no account.','teachers','teachers-b',9)
    o+=r.replace('<p class="kapi-s" id="kapi-sonuc" role="status"></p>','')
    s=[('Lafla','with talk'),('peynir','cheese'),('gemisi','ship (of cheese)'),('yürümez.','doesn’t move')]
    o+='<section class="kt-b" id="tahta" aria-labelledby="bsoz-b"><div class="kara"><div class="kara-y"><h3 id="bsoz-b">A Turkish proverb, word by word. Tap a word.</h3><p class="ts sz" lang="tr">'+''.join(f'<button type="button" data-e="{b}"><b>{a}</b><i lang="en">{b}</i></button>' for a,b in s)+f'</p><p class="eb-l" id="eb-lit" role="status" hidden>In English: A cheese ship doesn’t move with talk.<br>Closest English saying: Fine words butter no parsnips.</p></div><canvas aria-hidden="true"></canvas></div><div class="kara-a"><p id="t-ipucu">This board is yours too. Take the chalk.</p><button type="button" id="t-kalem" aria-pressed="false">Chalk</button><button type="button" id="t-temizle">Wipe</button><button type="button" id="eb-again">Start over</button><a href="/en/proverbs/">More Turkish proverbs{OK}</a></div></section>'
    o+=portre('Who makes this?',[('img/avatar.webp','İdiye','İdiye','For the love of learning and teaching. Makes the tools and the videos, and shares them for free.',f'<a href="/en/about/">About{OK}</a>'),('img/my-finch.webp','My Finch: a finch folded from paper','My Finch','A teammate who comes to life from words.','')],'en')
    o+='<section class="afis iki" aria-labelledby="afis-b"><h3 id="afis-b">Free Chrome extensions</h3><ul>'+afis([
     ('eb-vt',img('/img/vitrin-eklenti-kart.webp','vitrin-en',560,315),'Vitrin','Find anything you saved on X in a second. Vitrin sorts your bookmarks onto shelves by topic.','/en/vitrin/','See how it works',f'<a class="mgz" href="{B["VITRIN_URL"]}">Get it on Chrome Web Store</a>'),
     ('eb-gc',img('/img/sicak-sandalye/sicak-sandalye-kart.webp','sandalye-en',560,315),'Grumpy Chair','Sit too long and your chair speaks up. Not for your health. It just needs to breathe.','/en/grumpy-chair/','See how it works',f'<a class="mgz" href="{B["SANDALYE_URL"]}">Get it on Chrome Web Store</a>')])+'</ul></section>'
    kart=[]
    for h,ic in re.findall(r'<a class="ebfr[^"]*"[^>]*href="([^"]*)"[^>]*>(.*?)</a>',n,re.S):
        g=re.search(r'src="(/[^"]+)"',ic); by=re.search(r'</span><b>(.*?)</b><small>(.*?)</small>',ic) or re.search(r'<b>(.*?)</b><small>(.*?)</small>',ic)
        kart.append((h,img(g[1],'k-'+os.path.basename(g[1])[:-5],260,300) if g else '*'+re.search(r'<small lang="tr">(.*?)</small>',ic)[1],ks(by[1]),ks(by[2])))
    def resim(g): return f'<span class="yzk" lang="tr">{g[1:]}</span>' if g[0]=='*' else f'<img src="{g}" alt="" loading="lazy" width="260" height="300">'
    def ip(ids,b,a,k): return f'<section class="ip" id="{ids}" aria-labelledby="{ids}-b"><h3 id="{ids}-b">{b}</h3><p class="alt">{a}</p><ul tabindex="0" aria-label="{b}">'+''.join(f'<li><a href="{h}">{resim(g)}<b>{x}</b><small>{y}</small></a></li>' for h,g,x,y in k)+'</ul></section>'
    o+=ip('english','Videos and subtitles in English','Turkish proverbs with English subtitles, and videos made in English.',kart)
    v=lambda s:img(f'/img/v-{s}.webp','k-v-'+s,260,300)
    o+=ip('turkish','Postcards from Turkish','These videos are spoken in Turkish. The pictures do most of the work.',[('/en/videos/#skp-bekleyis',v('p5AF9Zlsnkc'),'The Wait','How long did we wait for a home phone line, a song, a photo? One question, one number.'),('/en/videos/#skp-unutulmaya',v('ClAZvVzsNaY'),'Fading Words','Old Turkish words few people use today. Guess the meaning, then see the word.'),('/en/two-ways/',img('/img/en-v-SzZEfDrlwAA.webp','k-en-iki-yol',260,300),'Stories','Two Ways: short stories without words. The same child on two different paths.'),('/en/museum/',img('/img/muze-koridor-en.webp','k-koridor',260,300),'The Museum of Lost Tools','The cassette, the telephone, the encyclopedia, the ball mouse.')])
    return o,dict(film=za)

def salon(dil):
    o,v=(tr if dil=='tr' else en)()
    return f'<section class="sal {dil}" id="salon" aria-label="{"Bekleme salonu" if dil=="tr" else "The waiting room"}">@@YER@@<div class="sal-tente" aria-hidden="true"></div><img class="sal-sef" data-sef="asili ac" src="img/sef-kil.webp" alt="" loading="lazy" aria-hidden="true"><div class="sal-ic">{o}</div><div class="sal-zemin" aria-hidden="true"></div></section>',f'<script type="application/json" id="veri">{json.dumps(v,ensure_ascii=False).replace("</","<"+chr(92)+"/")}</script>'

# ------------------------------------------------------------- yazım
def surum(f): return hashlib.md5(open(f'{OUT}/yolculuk/{f}','rb').read()).hexdigest()[:8]
def bas(dil):
    """eski <head>: yalnız css, tema rengi ve betik özeti değişir"""
    h=ESKI[dil]; h=h[:h.index('</head>')]
    h=re.sub(r'<style\b.*?</style>','',h,flags=re.S); h=re.sub(r'<script\b[^>]*\bsrc=[^>]*></script>','',h)
    h,n=re.subn(r'<link\b[^>]*rel="stylesheet"[^>]*>','',h); assert n>=1
    h,n=re.subn(r'(<meta name="theme-color" content=")[^"]*',r'\g<1>#0A0530',h); assert n==1
    oz=' '.join("'sha256-"+B['base64'].b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'" for s in re.findall(r'<script>(.*?)</script>',h,re.S))
    h,n=re.subn(r"script-src [^;\"]*",f"script-src 'self' {oz}",h); assert n==1 and oz
    return h+f'<link rel="preload" as="image" href="/yolculuk/img/ac-ilk-fener.webp"><link rel="stylesheet" href="/yolculuk/ana.css?v={surum("ana.css")}"></head>\n'
def sayfa(dil):
    g=govde(dil); sem=re.findall(r'<script type="application/ld\+json">.*?</script>',ESKI[dil][ESKI[dil].index('</head>'):],re.S)
    # eski ana sayfanın her bölüm adresi (/#...) çalışır: karşılığı yazılmamış olan varsa salonun başına iner ve derleme söyler
    kim=lambda t: re.findall(r'\sid="([^"]+)"',re.sub(r'<script\b.*?</script>','',t[t.index('<body'):],flags=re.S))
    var=kim(g); cift={x for x in var if var.count(x)>1}; assert not cift,cift
    yok=[x for x in dict.fromkeys(kim(ESKI[dil])) if x not in var and x!='veri']
    if yok: print(f'UYARI: ana sayfa ({dil}) eski bölüm adresleri salonun başına bağlandı: {" ".join(yok)}')
    g=g.replace('@@YER@@',''.join(f'<span class="hedef" id="{x}"></span>' for x in yok))
    g=re.sub(r'((?:src|data-src|href)=")(img/)',r'\1/yolculuk/\2',g); g=re.sub(r'srcset="[^"]*"',lambda m:re.sub(r'(?<![\w/])img/','/yolculuk/img/',m[0]),g)
    g+=''.join(sem)+f'<script data-goatcounter="https://herkeseegitim.goatcounter.com/count" async src="/assets/count.js"></script><script src="/yolculuk/sef.js?v={surum("sef.js")}"></script><script src="/yolculuk/ana.js?v={surum("ana.js")}"></script>\n</body></html>'
    return bas(dil)+re.sub(r'<a ([^>]*?)>',B['_dis_sekme'],g)
for _k in('avatar','my-finch'):  # asıl resimler, yalnız boyu küçültülür
    Image.open(f'{OUT}/img/{_k}.png').convert('RGB').resize((240,240),Image.LANCZOS).save(f'{OUT}/yolculuk/img/{_k}.webp',quality=90,method=6)
open(OUT+'/yolculuk/son.json','w',encoding='utf-8').write(json.dumps(json.loads(B['ana_veri'])['son'],ensure_ascii=False,separators=(',',':')))
YENI={d:sayfa(d) for d in('tr','en')}
for _d,_y in(('tr','/index.html'),('en','/en/index.html')): open(OUT+_y,'w',encoding='utf-8').write(YENI[_d])
