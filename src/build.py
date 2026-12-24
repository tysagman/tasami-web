#!/usr/bin/env python3
"""tasami.com.tr sayfalarını üretir: Türkçe (/) ve İngilizce (/en/).
Metinleri değiştirmek için aşağıdaki T sözlüğünü düzenleyin, sonra:  python3 src/build.py
Görseller assets/img/oyun/<ad>.webp (1920x1080) ve <ad>-k.webp (960x540); hepsi oyunun içinden çekildi.
"""
import html, json, pathlib
import pages

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "src" / "template.html").read_text(encoding="utf-8")

PLAY_URL = "https://tysagman.github.io/toprak-oyun/oyun/"
STORE_URL = "https://play.google.com/store/apps/details?id=com.tasami.topraginmirasi"
CONTACT = "info@tasami.com.tr"
SITE = "https://tasami.com.tr/"
YOUTUBE_ID = "VAp9sWofOYo"  # resmî fragman
YOUTUBE = "https://www.youtube.com/watch?v=" + YOUTUBE_ID
# Cloudflare Web Analytics (çerezsiz ziyaret sayacı): Cloudflare > Analytics & Logs > Web Analytics > Add a site
# ile alınan token buraya yazılır. Boşsa sayaç eklenmez.
CF_BEACON_TOKEN = "fb4c1c174d214c309af63e72ce75216d"
ANALYTICS = (f"<script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" data-cf-beacon='{{\"token\": \"{CF_BEACON_TOKEN}\"}}'></script>"
             if CF_BEACON_TOKEN else "")
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
         '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">\n'
         '<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
         '<link rel="manifest" href="/site.webmanifest">')
# Oyundan otomatik gelir (tools/oyun-senkron.js, .github/workflows/oyun-senkron.yml)
GAME = json.loads((ROOT / "src" / "game.json").read_text(encoding="utf-8"))
VERSION = GAME["version"]

# (görsel, TR başlık, EN başlık) — galeri sırası
GALLERY = [
    ("u-gunbatimi", "Hazar Gölü'nde gün batımı", "Sunset over Lake Hazar"),
    ("u-meydan", "Sivrice köy meydanı", "Sivrice village square"),
    ("u-gol", "Göl kıyısındaki köy", "The village on the lakeshore"),
    ("u-akpinar", "Akpınar'da pazar günü", "Market day in Akpınar"),
    ("u-ahir", "Çiftlik, sera ve çayır", "Farm, greenhouse and meadow"),
    ("u-gece", "Gece meydan", "The square at night"),
    ("u-camlibel", "Kuzey Diyarı · Çamlıbel", "The Northlands · Çamlıbel"),
    ("u-iskele", "İskele ve göl kıyısı", "The pier and the lakeshore"),
    ("u-sehir", "Elazığ şehri", "The city of Elazığ"),
    ("u-cayir", "Cami, çayır ve köy yolu", "Mosque, meadow and village road"),
    ("u-tarla", "Köy ve meyve bahçeleri", "The village and its orchards"),
    ("u-kartal", "Kartal tepesi", "Eagle hill"),
    ("u-konak", "Dedenin taş konağı", "Grandpa's stone mansion"),
    ("u-ciftlik", "Yolcu Çiftliği ve tarhlar", "Yolcu Farm and its garden beds"),
    ("u-fabrikalar", "Sanayi bölgesi", "The industrial zone"),
    ("u-fabrika", "Un fabrikası", "The flour mill"),
    ("u-karakter", "Köy meydanında köylülerle", "With villagers in the square"),
]

# görsellerin alt metinleri (galeri başlıkları + galeride olmayanlar)
SCENE = {n: (tr, en) for n, tr, en in GALLERY}
SCENE["fabrikalar"] = ("Fabrikalar", "Factories")
SCENE["genel"] = ("Hazar Gölü kıyısında köy ve çiftlik", "Village and farm on the shores of Lake Hazar")

CHAPTER_IMG = ["u-ciftlik", "u-tarla", "u-camlibel", "u-fabrikalar", "u-sehir", "u-konak"]
# journey map over genel.webp (viewBox 1600x900): pin of each chapter and where its photo card floats (% of the map)
JMAP_PINS = [(416, 477), (704, 572), (624, 342), (1290, 640), (1408, 351), (1158, 414)]
JMAP_CARDS = [(11, 30), (40, 87), (29, 11), (84, 88), (89, 12), (61, 12)]
JMAP_THUMB = ["u-ciftlik", "u-tarla", "u-camlibel", "u-fabrikalar", "u-iskele", "u-konak"]
# Unity bölümü: önce/sonra karşılaştırması (eski web görüntüsü, Unity görüntüsü)
UNITY_BEFORE = "koy-meydani"
UNITY_AFTER = "u-meydan"
# Unity sürümü Google Play'e çıkınca bunu True yapıp  python3 src/build.py  çalıştırın:
# aşağıdaki STATUS metinleri "çok yakında"dan "yayında"ya döner.
UNITY_LIVE = False
STATUS = {
    "tr": {
        False: {"badge": "Unity sürümü çok yakında Google Play'de",
                "u_cd": "Unity sürümü çok yakında", "u_date": "Son hazırlıklar · Google Play",
                "t_h": "Unity sürümü çok yakında",
                "t_sub": "Toprağın Mirası Google Play'de. Unity ile baştan kurduğumuz yeni sürüm tek kişilik ve internetsiz oynanır; çok yakında aynı sayfadan gelecek."},
        True: {"badge": "Unity sürümü Google Play'de",
               "u_cd": "Unity sürümü yayında!", "u_date": "Şimdi Google Play'de",
               "t_h": "Unity sürümü yayında",
               "t_sub": "Toprağın Mirası'nın Unity ile baştan kurduğumuz yeni sürümü Google Play'de. Android telefonuna ya da tabletine indir, dedenden kalan toprağa adım at."},
    },
    "en": {
        False: {"badge": "Unity version coming soon to Google Play",
                "u_cd": "Unity version coming soon", "u_date": "Final preparations · Google Play",
                "t_h": "The Unity version is coming soon",
                "t_sub": "Legacy of the Land is on Google Play. The new version, rebuilt from the ground up in Unity, is single-player and plays offline; it is coming soon to the same page."},
        True: {"badge": "Unity version out now on Google Play",
               "u_cd": "The Unity version is out now!", "u_date": "Now on Google Play",
               "t_h": "The Unity version is out now",
               "t_sub": "The new version of Legacy of the Land, rebuilt from the ground up in Unity, is on Google Play. Install it on your Android phone or tablet and step onto your grandfather's land."},
    },
}
U_ICONS = {
    "sun": '<circle cx="12" cy="12" r="4.5"/><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1"/>',
    "run": '<circle cx="14.5" cy="4" r="2"/><path d="M7 21l3.5-6 3 2.5V22M5 11.5l3.5-3.5 4.5 1 2.5 3.5 3 .5M10.5 15l2-6"/>',
    "door": '<path d="M5 21.5V3.5a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v18M2.5 21.5h19"/><circle cx="15" cy="12.5" r="1"/>',
    "wave": '<path d="M2 8c2.5-2 4.5-2 7 0s4.5 2 7 0 4.5-2 6 0M2 13c2.5-2 4.5-2 7 0s4.5 2 7 0 4.5-2 6 0M2 18c2.5-2 4.5-2 7 0s4.5 2 7 0 4.5-2 6 0"/>',
    "snow": '<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 3.5l3 2 3-2M9 20.5l3-2 3 2"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4M10 10h4v4h-4z"/>',
    "tractor": '<circle cx="7" cy="16.5" r="4"/><circle cx="18.5" cy="18" r="2.5"/><path d="M4 12.5V6h7l2 6h6.5v4M11 6v6.5M16 18h-5"/>',
    "sync": '<path d="M20 11a8 8 0 0 0-14.3-4.9L3.5 8.5M4 13a8 8 0 0 0 14.3 4.9l2.2-2.4M3.5 3.5v5h5M20.5 20.5v-5h-5"/>',
}
FEATURE_IMG = ["u-ciftlik", "u-ahir", "u-meydan", "u-fabrikalar", "u-gol", "u-karakter"]

T = {
    "tr": {
        "lang": "tr", "path": "", "base": "",
        "other_lang": "EN", "other_href": "en/", "other_name": "English",
        "title": "Toprağın Mirası: 3D çiftlik ve köy kurma oyunu | Tasami",
        "desc": "Toprağın Mirası: Hazar Gölü kıyısında dedenden kalan toprakta çiftlik, köy ve fabrika kurduğun 3D tek kişilik yaşam oyunu. Şimdi Google Play'de.",
        "locale": "tr_TR", "other_locale": "en_US",
        "og_alt": "Toprağın Mirası oyun logosu",
        "nav": ["Oyun", "Unity", "Hikâye", "Özellikler", "Görüntüler", "İndir", "Stüdyo"],
        "menu": "Menü", "foot_site": "Site", "foot_legal": "Yasal", "foot_contact": "İletişim", "other_lang_code": "en",
        "kicker": '<span><span lang="en">Unity</span> ile yeniden doğdu</span>',
        "game": "Toprağın Mirası",
        "tagline": "Dedenden kalan toprağa boş elle gel. Çiftliğini kur, köyünü büyüt, fabrikalarını işlet ve Hazar Gölü kıyısında kendi mirasını bırak.",
        "cta_test": "Google Play'den indir",
        "cta_watch": "Fragmanı izle",
        "scroll": "Keşfet",
        "presents": "sunar", "skip": "Geç", "yt_btn": "YouTube'da izle", "upd_k": "Oyunla eş zamanlı", "upd_h": "Son güncellemeler", "upd_v": "Sürüm", "slogan": "Topraktan Sanayiye",
        "trailer": "toprak-mirasi-fragman.mp4?v=1214",
        "marquee": ["Tarla", "Ahır", "Mandıra", "Koyun &amp; keçi", "Fabrika", "Liman", "Holding", "Balıkçılık", "Kooperatif", "Güneş paneli"],
        "play_tr": "Fragmanı oynat",
        "stats": [(str(GAME["quests"]), "hikâye görevi"), (str(GAME["chapters"]), "bölüm"), (str(GAME["languages"]), "dil"), ("400+", "yaşayan köylü")],
        "story_k": "Hikâye",
        "story_h": "Bir köyün yeniden doğuşu",
        "story": [
            "Rahmetli Hasan Dede'nin torunusun. Elinde bir çanta, cebinde birkaç altınla Sivrice'ye, yıllardır seni bekleyen çiftliğe geliyorsun.",
            "Önce odun toplayıp ip örüyor, ilk tavuklarını alıyorsun. Sonra tarlalar, ahırlar, meralar ve köy çeşmesi geliyor. Köy büyüdükçe mandıra ve kooperatif kuruluyor, ardından fabrikalar, kamyonlar ve ihracat gemileri.",
            "Yolda dedenin Çamlıbel'deki taş konağını satın alıp anı odasında onun eşyalarını, mektuplarını bulursun. Sonunda kendi holdingini kurup Hasan Dede'nin mirasını bir vakıfla köye devrediyorsun.",
        ],
        "ch_k": "6 bölüm", "ch_h": "Boş ellerden holdinge",
        "chapter": "Bölüm",
        "chapters": [
            ("Boş Eller", "Odun, ip, sepet ve ilk tavuklar. Dedenin evini onar, hayatta kalmayı öğren."),
            ("Toprağa Kök", "Ahır, tarlalar, ilk çalışanların, turistler ve göldeki dalış merkezi."),
            ("Köyün Umudu", "Kuzey Diyarı açılıyor: süt ve mandıra, kooperatif, banka ve Demirkol'la fiyat savaşı."),
            ("Fabrika Dumanı", "Un, yem ve şeker fabrikaları, tekstil atölyesi, toptancıyla sözleşmeler."),
            ("Yollar ve Limanlar", "Kamyon filosu ve ihracat gemileriyle Demirkol AŞ'ye karşı Pazar Savaşı: Elazığ, Malatya, Diyarbakır, İstanbul Gıda Fuarı ve kendi markan."),
            ("Miras", "Demirkol AŞ'yi devral: köylülerden pay topla, ihaleye gir, yönetim kurulunu yönet; sonunda Hasan Dede'nin son mektubu."),
        ],
        "u_k": '<span>Yeni motor · <span lang="en">Unity</span></span>', "u_h": "Toprağın Mirası, Unity ile yeniden doğdu",
        "u_sub": "Aynı hikâye, aynı köy, bambaşka bir dünya. Oyunu Unity oyun motorunda baştan kurduk: gerçek ışık ve gölge, canlı karakterler, içine girebildiğin binalar ve telefonuna göre ayarlanan grafikler.",
        "u_before": "Eski sürüm", "u_after": "Unity sürümü", "u_drag": "Kaydır ve farkı gör",
        "u_feats": [
            ("sun", "Gerçek ışık ve gölge", "Güneş gün boyunca yol alır, gölgeler uzayıp kısalır; akşam olunca köyün lambaları yanar."),
            ("run", "Canlı karakterler", "Hareket yakalama animasyonlarıyla yürüyen, koşan, odun kesen, kazma vuran karakterler."),
            ("door", "İçine girilen binalar", "Evin, dedenin konağı, kafe, banka, hastane, fabrikalar ve ibadethaneler: kapıdan gir, içini gez."),
            ("wave", "Akan su", "Dere yamaçtan göle akar, yaklaştıkça suyun sesini duyarsın."),
            ("snow", "Hava ve mevsim", "Yağmur, kar ve sis; kışın tarlalar beyaza bürünür, göl buz tutar."),
            ("chip", "Telefonuna göre ayar", "Oyun telefonunun gücünü tanır, grafikleri ona göre ayarlar: güçlü telefonda göz alıcı, giriş seviyesinde akıcı."),
            ("tractor", "Gerçek fizik", "Traktör, araba ve atınla yollarda, tarlalarda, yamaçlarda gerçekçi bir sürüş."),
            ("sync", "Oyunun içinden güncelleme", "Küçük yenilikler ve düzeltmeler mağazaya gitmeden, oyunu açtığında gelir."),
        ],
        "feat_k": "Özellikler", "feat_h": "Yaşayan bir dünya",
        "feats": [
            ("Sıfırdan bir çiftlik", "Buğday, arpa, mısır, ayçiçeği, şeker pancarı ya da pamuk ek; sula, hasat et, zeytinlik kurup fidan dik. Ahır, kümes, sera, sulama kanalı ve güneş panelleriyle çiftliğini adım adım büyüt; evini, tarlanı, ahırını istediğin yere yerleştir. Traktörüne pulluk, mibzer ya da biçer tak; kendi çiftlik mağazanı aç, köylüler ve turistler gelip alışveriş yapsın. Ürününü ambarda sakla, mevsiminde sat: hasatta ucuzlar, kışın değerlenir; süt ve balık ise çabuk bozulur. Çiftlik büyüyünce iş ilanı ver, gelen CV'leri incele, maaşını pazarlık edip bir kâhya tut: günlük işleri o halletsin.", ["Tarla ve sera", "Serbest yerleşim", "Güneş paneli"]),
            ("Hayvancılık", "İnek ahırı, koyun ve keçi ağılları; kuzular, oğlaklar, Veteriner Elif. Mandırada yoğurt, ayran, peynir, kaşar ve tereyağı üret, arı kovanlarından kavanoz kavanoz bal topla.", ["İnek · koyun · keçi", "Mandıra", "Veteriner"]),
            ("Yaşayan bir köy", "Yüzlerce köylü kendi işinde: kahvehane, ibadethane, pansiyon, turistler. Köyün ibadethanesi bölgene göre cami, kilise ya da sinagog olur. Herkesin bir işi var: akşam evine döner, sabah işinin başına geçer.", ["400+ köylü", "Cami · kilise · sinagog", "Köy projeleri"]),
            ("Fabrikadan limana", "Köyden ayrı sanayi bölgesinde un, yem, şeker ve yağ fabrikaları kur; içine gir, hammaddenin bantta ürüne dönüşmesini izle, vardiyayı elle çalıştır; makineler aşınır, planlı bakımla arızanın önüne geç. Toptancıyla sözleşme yap, kamyonlarla taşı, Mersin limanından ihracat yap. Ahır ve ağıllardaki gübreyi biyogaz tesisinde elektriğe çevir, laboratuvarda verimi artır. Otobüsle ya da Oto Galeri'den aldığın kendi arabanla Elazığ'a in; bankada, belediyede ve kafede işlerini hallet. Holding kurunca Mastar Dağı'nın yamacına göle bakan havuzlu dağ evini yaptır.", ["Fabrikalar", "Lojistik", "İhracat"]),
            ("Göl ve doğa", "Hazar Gölü'nde balık tut: iri balık zor çekilir ama pahalı satılır; şanslıysan 100 kiloyu aşan Mersin balığı bile vurur. Kuzey yamacındaki şelaleyi, Mastar Dağı'nın batısındaki ormanları ve Güney ovasını keşfet; atını ıslıkla çağır, gölün dibindeki Batık Şehir'e dal, istediğin yerde kamp ateşi yak, yaşadığın bölgenin iklimini oyunda yaşa, mantar topla, kara kışa (tarlalar kar altında kalır, göl buz tutar, köy yolları kapanır), gölden taşıp köyü basan sele, kurtlara ve kümesine dadanan tilkiye, kartala hazırlıklı ol.", ["Balıkçılık", "Şelale", "Mevsimler"]),
            ("Kendi köyün, kendi hızın", "Oyun tek kişilik ve internetsiz oynanır. Hesap açman gerekmez, reklam çıkmaz. Kaydın yalnız kendi telefonunda durur, bize oyun verin gelmez. İnternet varsa oyun yalnız küçük yenilikleri indirir.", ["Tek kişilik", "İnternetsiz", "Hesapsız · reklamsız"]),
        ],
        "gal_k": "Görüntüler", "gal_h": "Oyundan kareler", "gal_sub": "Tümü Unity sürümünün içinden, gerçek görüntülerdir.",
        "tr_k": "Resmî fragman", "tr_h": "Toprağın Mirası'nı izle", "tr_note": "Oyun içinden çekilmiştir",
        "keywords": "çiftlik oyunu, köy kurma oyunu, simülasyon, tek kişilik, çevrimdışı, Android, Unity",
        "t_k": "İndir",
        "t_and_h": "Google Play · Android",
        "t_and_p": "Toprağın Mirası'nı Google Play mağazasından indir.", "t_get": "Google Play'den indir", "t_ios_h": "App Store · iOS", "t_ios_p": "iPhone ve iPad sürümü üzerinde çalışıyoruz.", "t_soon": "Yakında",
        "old_h": "Eski sürümde mi oynuyorsun?",
        "old": ["Eski oyunu silmeden önce ana menüde <b>Yeni oyuna geç</b> düğmesine bas ve kayıt kodunu al.", "Kodu Notlar'a ya da WhatsApp'ta kendine yapıştır. Yalnız kopyalamak yetmez.", "Yeni oyunda <b>Kayıtlar › Web kaydımı getir</b>'e girip kodu yapıştır, kaldığın yerden devam et."],
        "old_note": "Eski sürümde hesap, sohbet ve sıralama kapandı. Kaydın eski hesabındaysa aynı ekrandaki «Kaydım eski hesabımda» düğmesiyle kodunu alabilirsin.",
        "about_k": "Stüdyo", "about_h": "Tasami hakkında",
        "about_org": "İki kimya mühendisinin kurduğu, oyun tasarımı, oyun geliştirme ve mobil uygulama stüdyosu.",
        "about": [
            "Tasami, oyun tasarlayan ve geliştiren, mobil ve web uygulamaları üreten bağımsız bir stüdyo. İki kimya mühendisi tarafından kuruldu.",
            "Önce ölçüyoruz, deniyoruz, iyileştiriyoruz, sonra sistemi kuruyoruz. Oyunlarımızda ekonomi, üretim zinciri ve dünya bu yüzden birbirine bağlı ve tutarlı. Oyunlarımızı Unity ile geliştiriyoruz.",
            "Adımız kurucularımızın adlarından geliyor: Taha ve Sami.",
        ],
        "services": ["Oyun tasarımı ve geliştirme", "Unity", "Mobil uygulamalar", "Web uygulamaları"],
        "contact_h": "Bize ulaşın",
        "contact": "Oyun hakkında görüşünüz, iş birliği teklifiniz ya da bir uygulama fikriniz mi var? Yazın, dönüş yapalım.",
        "mail": "E-posta gönder",
        "privacy": "Gizlilik politikası", "terms": "Kullanım koşulları", "delete": "Hesap silme", "home_label": "Ana sayfa", "updated_l": "Son güncelleme",
        "ck_text": "Bu site reklam ya da takip çerezi kullanmaz. Ziyaretleri çerezsiz sayarız; müzik tercihin gibi küçük ayarlar yalnızca tarayıcında kalır.", "ck_more": "Ayrıntılar", "ck_ok": "Tamam", "ck_label": "Çerez bildirimi", "rights": "Tüm hakları saklıdır.", "music": "Müzik", "music_on": "Müziği aç", "music_off": "Müziği kapat", "credit": "Müzikteki enstrüman sesleri: FluidR3 GM (Frank Wen, CC BY 3.0). Unity, Unity Technologies'in ve bağlı şirketlerinin ticari markasıdır.",
        "close": "Kapat", "prev": "Önceki", "next": "Sonraki",
    },
    "en": {
        "lang": "en", "path": "en/", "base": "../",
        "other_lang": "TR", "other_href": "../", "other_name": "Türkçe",
        "title": "Legacy of the Land: 3D farming and village-building game | Tasami",
        "desc": "Legacy of the Land: build a farm, a village and factories on your grandfather's land by Lake Hazar in this 3D single-player life sim. Out now on Google Play.",
        "locale": "en_US", "other_locale": "tr_TR",
        "og_alt": "Legacy of the Land game logo",
        "nav": ["Game", "Unity", "Story", "Features", "Screenshots", "Download", "Studio"],
        "menu": "Menu", "foot_site": "Site", "foot_legal": "Legal", "foot_contact": "Contact", "other_lang_code": "tr",
        "kicker": "Reborn in Unity",
        "game": "Legacy of the Land",
        "tagline": "Arrive empty-handed on the land your grandfather left you. Build your farm, grow your village, run your factories and leave your own legacy on the shores of Lake Hazar.",
        "cta_test": "Get it on Google Play",
        "cta_watch": "Watch the trailer",
        "scroll": "Explore",
        "presents": "presents", "skip": "Skip", "yt_btn": "Watch on YouTube", "upd_k": "Live from the game", "upd_h": "Latest updates", "upd_v": "Version", "slogan": "From Soil to Industry",
        "trailer": "legacy-of-the-land-trailer.mp4?v=1214",
        "marquee": ["Fields", "Barns", "Dairy", "Sheep &amp; goats", "Factories", "Harbour", "Holding", "Fishing", "Co-op", "Solar power"],
        "play_tr": "Play trailer",
        "stats": [(str(GAME["quests"]), "story quests"), (str(GAME["chapters"]), "chapters"), (str(GAME["languages"]), "languages"), ("400+", "living villagers")],
        "story_k": "Story",
        "story_h": "A village reborn",
        "story": [
            "You are the grandchild of the late Grandpa Hasan. With a bag and a few coins, you arrive in Sivrice, at the farm that has been waiting for you for years.",
            "First you gather wood, braid rope and buy your first chickens. Then come fields, barns, pastures and a village fountain. As the village grows come a dairy and a co-op, then factories, trucks and export ships.",
            "Along the way you can buy back Grandpa's stone mansion in Çamlıbel and find his keepsakes and letters in its memory room. In the end you build your own holding company and pass Grandpa Hasan's legacy on to the village through a foundation.",
        ],
        "ch_k": "6 chapters", "ch_h": "From empty hands to a holding",
        "chapter": "Chapter",
        "chapters": [
            ("Empty Hands", "Wood, rope, baskets and your first chickens. Repair grandpa's house and learn to get by."),
            ("Taking Root", "Barns, fields, your first workers, tourists and a diving centre on the lake."),
            ("The Village's Hope", "The Northlands open up: milk and a dairy, a co-op, the bank and a price war with Demirkol."),
            ("Factory Smoke", "Flour, feed and sugar factories, a textile workshop and contracts with wholesalers."),
            ("Roads and Harbours", "A market war with Demirkol Inc. fought with trucks and export ships: Elazığ, Malatya, Diyarbakır, the Istanbul Food Fair and your own brand."),
            ("Legacy", "Take over Demirkol Inc.: gather shares from villagers, bid in a sealed tender, run the board, and finally read Hasan Dede's last letter."),
        ],
        "u_k": "New engine · Unity", "u_h": "Legacy of the Land, reborn in Unity",
        "u_sub": "The same story, the same village, a whole new world. We rebuilt the game from the ground up in the Unity engine: real light and shadow, lifelike characters, buildings you can walk into and graphics that adapt to your phone.",
        "u_before": "Old version", "u_after": "Unity version", "u_drag": "Drag to see the difference",
        "u_feats": [
            ("sun", "Real light and shadow", "The sun crosses the sky, shadows stretch and shrink, and the village lamps light up at dusk."),
            ("run", "Lifelike characters", "Motion-captured animation for walking, running, chopping wood and swinging a pickaxe."),
            ("door", "Buildings you can enter", "Your house, grandpa's mansion, the café, bank, hospital, factories and places of worship: walk through the door and look around."),
            ("wave", "Flowing water", "The stream runs down the hillside into the lake, and you hear it as you get close."),
            ("snow", "Weather and seasons", "Rain, snow and fog; in winter the fields turn white and the lake freezes over."),
            ("chip", "Tuned to your phone", "The game recognises your phone and sets the graphics to match: stunning on high-end devices, smooth on entry-level ones."),
            ("tractor", "Real physics", "Drive your tractor, car or horse across roads, fields and hillsides with a real sense of weight."),
            ("sync", "In-game updates", "Small improvements and fixes arrive when you open the game, without a store update."),
        ],
        "feat_k": "Features", "feat_h": "A living world",
        "feats": [
            ("A farm from scratch", "Sow wheat, barley, corn, sunflowers, sugar beet or cotton; water and harvest, and plant saplings in your own olive grove. Grow your farm step by step with barns, a coop, a greenhouse, irrigation and solar panels, and place your house, fields and barns wherever you like. Fit your tractor with a plough, seeder or harvester header, and open your own farm shop for villagers and tourists. Store your crops in the barn and sell in the right season: prices drop at harvest and rise in winter, while milk and fish spoil fast. As the farm grows, post a job ad, read the CVs, negotiate a salary and hire a steward to handle the daily chores.", ["Fields & greenhouse", "Free placement", "Solar"]),
            ("Livestock", "A cow barn, a sheepfold and a goat pen; lambs, kids and Elif the vet. Make yoghurt, ayran, cheese, kashar and butter at your dairy, and collect jars of honey from your beehives.", ["Cows · sheep · goats", "Dairy", "Vet"]),
            ("A living village", "Hundreds of villagers going about their day: tea house, place of worship, guesthouse, tourists. Depending on your region, the village has a mosque, a church or a synagogue. Everyone has a job: they head home in the evening and back to work in the morning.", ["400+ villagers", "Mosque · church · synagogue", "Village projects"]),
            ("From factory to harbour", "Build flour, feed, sugar and oil factories in an industrial zone away from the village, walk inside to watch raw materials ride the conveyor into products and run an extra shift by hand; machines wear out, so schedule maintenance to prevent breakdowns. Sign wholesale contracts, haul goods by truck and export from the port of Mersin. Turn manure from the barn and pens into electricity at the biogas plant and raise its yield in the lab. Take the bus, or your own car from the dealership, to Elazığ and run errands at the bank, the town hall and the café. Once your holding is up, build a mountain villa with a pool on the slopes of Mastar Mountain, overlooking the lake.", ["Factories", "Logistics", "Exports"]),
            ("Lake and nature", "Fish Lake Hazar: big fish fight harder but sell for more, and with luck you might hook a sturgeon over 100 kg. Explore the waterfall on the northern slope, the western forests beyond Mastar Mountain and the southern plain; whistle for your horse, dive to the sunken city on the lake bed, light a campfire anywhere, play through the weather of the region you live in, forage mushrooms and be ready for hard winters (snow buries the fields, the lake freezes, village roads close), floods that spill from the lake into the village, the wolves, and the foxes and eagles after your chickens.", ["Fishing", "Waterfall", "Seasons"]),
            ("Your village, your pace", "The game is single-player and plays offline. No account needed, no ads. Your save stays only on your own phone and no game data is sent to us. When you are online, the game only downloads small updates.", ["Single-player", "Offline", "No account · no ads"]),
        ],
        "gal_k": "Screenshots", "gal_h": "Scenes from the game", "gal_sub": "All captured in the Unity version of the game.",
        "tr_k": "Official trailer", "tr_h": "Watch Legacy of the Land", "tr_note": "Captured in-game",
        "keywords": "farming game, village building game, simulation, single-player, offline, Android, Unity",
        "t_k": "Download",
        "t_and_h": "Google Play · Android",
        "t_and_p": "Download Legacy of the Land from the Google Play Store.", "t_get": "Get it on Google Play", "t_ios_h": "App Store · iOS", "t_ios_p": "We're working on the iPhone and iPad version.", "t_soon": "Coming soon",
        "old_h": "Playing the old version?",
        "old": ["Before you delete the old game, tap <b>Move to the new game</b> in the main menu and get your save code.", "Paste the code into Notes or send it to yourself on WhatsApp. Copying alone is not enough.", "In the new game open <b>Saves › Bring my web save</b>, paste the code and carry on where you left off."],
        "old_note": "Accounts, chat and rankings are closed in the old version. If your save is in your old account, use “My save is in my old account” on the same screen to get your code.",
        "about_k": "Studio", "about_h": "About Tasami",
        "about_org": "A game design, game development and mobile app studio founded by two chemical engineers.",
        "about": [
            "Tasami is an independent studio that designs and develops games and builds mobile and web apps. It was founded by two chemical engineers.",
            "First we measure, test and improve, then we build the system. That is why the economy, production chains and world in our games fit together. We develop our games with Unity.",
            "Our name comes from our founders' names: Taha and Sami.",
        ],
        "services": ["Game design & development", "Unity", "Mobile apps", "Web apps"],
        "contact_h": "Get in touch",
        "contact": "Feedback on the game, a partnership offer or an app idea? Write to us and we'll get back to you.",
        "mail": "Send an email",
        "privacy": "Privacy policy", "terms": "Terms of use", "delete": "Account deletion", "home_label": "Home", "updated_l": "Last updated",
        "ck_text": "This site uses no advertising or tracking cookies. We count visits without cookies; small settings like your music choice stay in your browser.", "ck_more": "Details", "ck_ok": "OK", "ck_label": "Cookie notice", "rights": "All rights reserved.", "music": "Music", "music_on": "Play music", "music_off": "Mute music", "credit": "Instrument samples in the music: FluidR3 GM (Frank Wen, CC BY 3.0). Unity is a trademark of Unity Technologies or its affiliates.",
        "close": "Close", "prev": "Previous", "next": "Next",
    },
}

def cookie(t):
    return (f'<div class="cookie" role="region" aria-label="{t["ck_label"]}" hidden><p>{t["ck_text"]} '
            f'<a href="/{pages.PRIVACY[t["lang"]][0]}#cerezler">{t["ck_more"]}</a></p>'
            f'<button class="btn primary ck-ok" type="button">{t["ck_ok"]}</button></div>')


NAV_IDS = ["oyun", "unity", "hikaye", "ozellikler", "goruntuler", "indir", "studyo"]


def img(b, name, alt, cls="", eager=False, big=False):
    src = f"{b}assets/img/oyun/{name}{'' if big else '-k'}.webp"
    srcset = f"{b}assets/img/oyun/{name}-k.webp 960w, {b}assets/img/oyun/{name}.webp 1920w"
    lazy = "" if eager else ' loading="lazy" decoding="async"'
    return (f'<img src="{src}" srcset="{srcset}" sizes="(max-width: 900px) 100vw, 60vw" '
            f'alt="{alt}" width="1920" height="1080"{lazy}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>')


def render(t):
    b = t["base"]
    en = t["lang"] == "en"
    scene = lambda n: t["game"] + ": " + SCENE[n][1 if en else 0]
    stats = "".join(
        f'<div class="stat reveal"><strong data-count="{n}">{n}</strong><span>{l}</span></div>' for n, l in t["stats"])
    story = "".join(f"<p>{p}</p>" for p in t["story"])
    chapters = "".join(
        f'<li class="ch reveal" id="ch-{i+1}" style="--i:{i}"><figure>{img(b, CHAPTER_IMG[i], scene(CHAPTER_IMG[i]))}</figure>'
        f'<div class="ch-body"><span class="ch-n">{t["chapter"]} {i+1}</span><h3>{h}</h3><p>{d}</p></div></li>'
        for i, (h, d) in enumerate(t["chapters"]))
    jmap = (f'<div class="jmap reveal" data-pins="{";".join(f"{x},{y}" for x, y in JMAP_PINS)}">'
            f'<div class="jm-board"><svg class="jm-svg" viewBox="0 0 1600 900" aria-hidden="true">'
            f'<defs><radialGradient id="jm-g"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="jm-v" r=".75"><stop offset=".55" stop-opacity="0"/><stop offset="1" stop-opacity=".6"/></radialGradient><filter id="jm-gray"><feColorMatrix type="saturate" values="0"/></filter><mask id="jm-m"><g class="jm-blooms"></g></mask></defs>'
            f'<image href="{b}assets/img/oyun/genel.webp" width="1600" height="900" filter="url(#jm-gray)" opacity=".8"/>'
            f'<image href="{b}assets/img/oyun/genel.webp" width="1600" height="900" mask="url(#jm-m)"/>'
            f'<rect width="1600" height="900" fill="url(#jm-v)" class="jm-vig"/>'
            f'<path class="jm-route-sh"/><path class="jm-route"/><g class="jm-rings"></g><g class="jm-pins"></g></svg></div>'
            f'<svg class="jm-links" viewBox="0 0 1600 900" preserveAspectRatio="none" aria-hidden="true"></svg>'
            + "".join(f'<a class="jm-card" href="#ch-{i+1}" style="left:{cx}%;top:{cy}%" data-i="{i}"><span class="jm-in">'
                      f'<img src="{b}assets/img/oyun/{JMAP_THUMB[i]}-k.webp" alt="" loading="lazy" decoding="async" width="960" height="540">'
                      f'<span class="jm-cap"><b>{i+1}</b>{h}</span></span></a>'
                      for i, ((cx, cy), (h, _)) in enumerate(zip(JMAP_CARDS, t["chapters"])))
            + '</div>')
    feats = "".join(
        f'<article class="feat{" flip" if i % 2 else ""}"><figure class="feat-img reveal">{img(b, FEATURE_IMG[i], scene(FEATURE_IMG[i]))}</figure>'
        f'<div class="feat-txt reveal"><span class="feat-n">0{i+1}</span><h3>{h}</h3><p>{d}</p>'
        f'<ul class="tags">{"".join(f"<li>{x}</li>" for x in tags)}</ul></div></article>'
        for i, (h, d, tags) in enumerate(t["feats"]))
    gallery = "".join(
        f'<figure class="g-item reveal{" wide" if i == 0 else ""}" style="--i:{i % 4}"><a href="{b}assets/img/oyun/{n}.webp" data-cap="{(ce if en else ct)}">'
        f'{img(b, n, t["game"] + ": " + (ce if en else ct))}</a><figcaption>{ce if en else ct}</figcaption></figure>'
        for i, (n, ct, ce) in enumerate(GALLERY))
    about = "".join(f"<p>{p}</p>" for p in t["about"])
    mon = (["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"] if not en else
           ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    def day(d):
        y, m, g = d.split("-"); return f"{int(g)} {mon[int(m) - 1]} {y}"
    # oyundaki gibi: sürümü (pv) olan büyük güncellemeler sürümle, küçük düzeltmeler yalnız tarihle
    def ver(c):
        return f'<b>{t["upd_v"]} {c["pv"]}</b>' if "pv" in c else ""
    updates = "".join(
        f'<li class="upd reveal" style="--i:{i}"><div class="upd-m">{ver(c)}'
        f'<time datetime="{c["d"]}">{day(c["d"])}</time></div><p>{html.escape(c["en"] if en else c["tr"])}</p></li>'
        for i, c in enumerate(GAME["changes"]))
    services = "".join(f"<li>{s}</li>" for s in t["services"])
    u_feats = "".join(
        f'<li class="u-card reveal" style="--i:{i % 4}"><svg viewBox="0 0 24 24" aria-hidden="true">{U_ICONS[ic]}</svg>'
        f'<h3>{h}</h3><p>{d}</p></li>' for i, (ic, h, d) in enumerate(t["u_feats"]))
    u_cmp = (f'<div class="cmp reveal" style="--x:50%">'
             f'<img class="cmp-a" src="{b}assets/img/oyun/{UNITY_AFTER}.webp" alt="{t["game"]}: {t["u_after"]}" width="1920" height="1080" loading="lazy" decoding="async">'
             f'<div class="cmp-b"><img src="{b}assets/img/oyun/{UNITY_BEFORE}.webp" alt="{t["game"]}: {t["u_before"]}" width="1920" height="1080" loading="lazy" decoding="async"></div>'
             f'<span class="cmp-l l">{t["u_before"]}</span><span class="cmp-l r">{t["u_after"]}</span>'
             f'<i class="cmp-h" aria-hidden="true"><b></b></i>'
             f'<input class="cmp-r" type="range" min="0" max="100" value="50" aria-label="{t["u_drag"]}"></div>')
    mq = "".join(f"<span>{w}</span><i>✦</i>" for w in t["marquee"])
    marquee = f'<div class="mq-row"><div class="mq-in">{mq}{mq}</div></div><div class="mq-row rev"><div class="mq-in">{mq}{mq}</div></div>'
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(NAV_IDS, t["nav"]))
    org = {"@type": "Organization", "@id": SITE + "#tasami", "name": "Tasami"}
    ld = json.dumps([
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Tasami", "url": SITE + t["path"],
         "inLanguage": t["lang"], "publisher": org},
        {"@context": "https://schema.org", **org, "url": SITE, "logo": SITE + "assets/img/tasami-logo.png", "email": CONTACT,
         "description": t["about_org"], "knowsAbout": ["Game design", "Game development", "Unity", "Mobile apps", "Web apps"]},
        {"@context": "https://schema.org", "@type": "VideoGame", "name": t["game"],
         "alternateName": "Legacy of the Land" if t["lang"] == "tr" else "Toprağın Mirası", "url": SITE + t["path"],
         "description": t["desc"], "genre": ["Simulation", "Farming"], "gamePlatform": ["Android"], "operatingSystem": "Android", "installUrl": STORE_URL,
         "playMode": "SinglePlayer", "author": org, "publisher": org,
         "inLanguage": ["tr", "en", "de", "fr", "es", "ru", "ku"], "keywords": t["keywords"],
         "image": SITE + "assets/img/oyun/baslik-og.jpg", "screenshot": [SITE + f"assets/img/oyun/{n}.webp" for n, _, _ in GALLERY[:6]],
         "trailer": {"@type": "VideoObject", "name": t["game"] + " | " + t["tr_k"], "description": t["tagline"],
                     "embedUrl": "https://www.youtube.com/embed/" + YOUTUBE_ID, "url": YOUTUBE,
                     "thumbnailUrl": f"https://i.ytimg.com/vi/{YOUTUBE_ID}/hqdefault.jpg", "uploadDate": "2026-10-27T12:00:00+03:00"}},
    ], ensure_ascii=False)
    vals = dict(t, **STATUS[t["lang"]][UNITY_LIVE], b=b, yt=YOUTUBE, stats=stats, updates=updates, story=story, chapters=chapters, jmap=jmap, feats=feats, gallery=gallery, about=about,
                services=services, u_feats=u_feats, u_cmp=u_cmp, nav=nav, foot_nav=nav, marquee=marquee, ld=ld, mail_to=CONTACT,
                privacy_url="/" + pages.PRIVACY[t["lang"]][0], terms_url="/" + pages.TERMS[t["lang"]][0],
                old="".join(f"<li>{x}</li>" for x in t["old"]), store=STORE_URL, delete_url=PLAY_URL + "hesap-sil.html",
                icons=ICONS, analytics=ANALYTICS, cookie=cookie(t),
                canonical=SITE + t["path"],
                hero_img=img(b, "u-gunbatimi", "", eager=True, big=True),
                story_img=img(b, "u-karakter", scene("u-karakter")))
    out = TEMPLATE
    for k, v in vals.items():
        if isinstance(v, str):
            out = out.replace("{{" + k + "}}", v)
    assert "{{" not in out, out[out.find("{{"):out.find("{{") + 40]
    return out


PAGE = (ROOT / "src" / "page.html").read_text(encoding="utf-8")


def fill(tpl, vals):
    for k, v in vals.items():
        tpl = tpl.replace("{{" + k + "}}", v)
    assert "{{" not in tpl, tpl[tpl.find("{{"):tpl.find("{{") + 40]
    return tpl


def foot_links(t):
    L = t["lang"]
    return " · ".join([
        f'<a href="/{pages.PRIVACY[L][0]}">{t["privacy"]}</a>',
        f'<a href="/{pages.TERMS[L][0]}">{t["terms"]}</a>',
        f'<a href="{PLAY_URL}hesap-sil.html">{t["delete"]}</a>',
        f'<a href="mailto:{CONTACT}">{CONTACT}</a>'])


def subpage(group, L, index=True, heading=True):
    """group: pages.PRIVACY / TERMS; L: 'tr' | 'en'"""
    t = T[L]
    path, title, desc, body = group[L]
    other = "en" if L == "tr" else "tr"
    home = "/" + t["path"]
    links = [f'<link rel="canonical" href="{SITE}{path}">']
    if index:
        links += [f'<link rel="alternate" hreflang="{h}" href="{SITE}{group[h][0]}">' for h in ("tr", "en")]
        links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{group["tr"][0]}">')
    vals = dict(
        lang=L, title=title, desc=desc, robots="index,follow" if index else "noindex,follow",
        head_links="\n".join(links), locale=t["locale"], og_alt=t["og_alt"], icons=ICONS, analytics=ANALYTICS,
        home=home, home_label=t["home_label"], menu=t["menu"],
        lang_link=f'<a class="lang" href="/{group[other][0]}" hreflang="{other}" title="{t["other_name"]}">{t["other_lang"]}</a>',
        doc_cls="" if heading else " center",
        heading=f'<p class="kicker">Tasami</p><h1>{title.split(" | ")[0]}</h1>' if heading else "",
        body=body.format(mail=CONTACT, home=home, game_privacy=PLAY_URL + "gizlilik.html",
                         privacy="/" + pages.PRIVACY[L][0], terms="/" + pages.TERMS[L][0]),
        updated=f'<p class="doc-upd">{t["updated_l"]}: {(pages.UPDATED_TERMS if group is pages.TERMS else pages.UPDATED)[L]}</p>' if heading else "",
        slogan=t["slogan"], rights=t["rights"], foot_links=foot_links(t), cookie=cookie(t))
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fill(PAGE, vals), encoding="utf-8")
    print("yazıldı:", out.relative_to(ROOT))


for t in T.values():
    p = ROOT / t["path"] / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(render(t), encoding="utf-8")
    print("yazıldı:", p.relative_to(ROOT))

for L in ("tr", "en"):
    subpage(pages.PRIVACY, L)
    subpage(pages.TERMS, L)

# GitHub Pages her bilinmeyen adreste kökteki 404.html'i gösterir (iki dilli)
t = T["tr"]
(ROOT / "404.html").write_text(fill(PAGE, dict(
    lang="tr", title="Sayfa bulunamadı · Page not found | Tasami", desc="Aradığın sayfa bulunamadı.", robots="noindex",
    head_links="", locale="tr_TR", og_alt=t["og_alt"], icons=ICONS, analytics=ANALYTICS, home="/", home_label="Ana sayfa",
    menu=t["menu"], lang_link='<a class="lang" href="/en/" hreflang="en" title="English">EN</a>', doc_cls=" center",
    heading="", body=pages.NOT_FOUND, updated="", slogan=t["slogan"], rights=t["rights"], foot_links=foot_links(t),
    cookie=cookie(t))), encoding="utf-8")
print("yazıldı: 404.html")

# arama motorları: robots.txt + iki dilli sitemap (lastmod = son oyun güncellemesi)
alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{q}"/>'
               for h, q in (("tr", ""), ("en", "en/"), ("x-default", "")))
urls = "".join(f"\n  <url>\n    <loc>{SITE}{t['path']}</loc>\n    <lastmod>{GAME['changes'][0]['d']}</lastmod>{alts}\n  </url>"
               for t in T.values())
for g in (pages.PRIVACY, pages.TERMS):
    galts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{g[q][0]}"/>'
                    for h, q in (("tr", "tr"), ("en", "en"), ("x-default", "tr")))
    urls += "".join(f"\n  <url>\n    <loc>{SITE}{g[L][0]}</loc>{galts}\n  </url>" for L in ("tr", "en"))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
    + urls + "\n</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
print("yazıldı: sitemap.xml, robots.txt")
