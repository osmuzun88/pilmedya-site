#!/usr/bin/env python3
"""Proje sayfaları üretici: is/<slug>/ görselleri + proje/<slug>.html + marka.html + fotograf.html
Kaynak görseller: /tmp/out/<slug>/NN.webp (PC arşivi), /tmp/case/<p>/*.webp (PilClinics vaka sayfaları).
Uzak (pilclinics.com) görseller ve videolar doğrudan bağlanır."""
import os, re, json, shutil, html
from PIL import Image
R = os.path.expanduser('~/repo')
OUT = '/tmp/out'; CASE = '/tmp/case'
PC = 'https://www.pilclinics.com/proje/'
V = '12'
HOT = {"img/yahya-guven/logo_d.png":[942,501],"img/yahya-guven/logo_l.png":[942,501],"img/yahya-guven/logo_k.png":[942,501],"img/yahya-guven/g-amblem.webp":[1600,2400],"img/yahya-guven/g-tabela.webp":[1600,2400],"img/yahya-guven/g-resepsiyon.webp":[2400,1578],"img/yahya-guven/360/mockup-kanal.webp":[3232,2256],"img/yahya-guven/360/mockup-mikroskop.webp":[3232,2256],"img/yahya-guven/360/mockup-zirkon.webp":[3232,2256],"img/yahya-guven/360/mockup-yorumlar.webp":[3232,2256],"img/yahya-guven/360/mockup-ikili.webp":[3677,2782],"img/yahya-guven/360/foto-01.webp":[1698,2400],"img/yahya-guven/360/foto-02.webp":[2400,1643],"img/yahya-guven/360/foto-03.webp":[2400,1600],"img/yahya-guven/360/foto-04.webp":[1600,2400],"img/yahya-guven/360/foto-05.webp":[1600,2400],"img/yahya-guven/360/foto-06.webp":[1600,2400],"img/yahya-guven/360/foto-07.webp":[2400,1600],"img/yahya-guven/360/foto-09.webp":[1600,2400],"img/yahya-guven/360/foto-10.webp":[1600,2400],"img/yahya-guven/v_yg6_1.webp":[1080,1920],"img/yahya-guven/v_yg6_2.webp":[1080,1920],"img/yahya-guven/v_yg6_3.webp":[1080,1920],"img/yahya-guven/v_yg6_4.webp":[1080,1920],"img/yahya-guven/v_yg6_5.webp":[1080,1920],"img/yahya-guven/v_yg6_7.webp":[1080,1920],"img/yahya-guven/v_yg6_8.webp":[1080,1920],"img/yahya-guven/v_yg6_11.webp":[1080,1920],"img/dent374/logo.png":[340,453],"img/dent374/ai_tabela.webp":[1800,1195],"img/dent374/ai_resepsiyon.webp":[1792,2240],"img/dent374/ai_kirtasiye.webp":[1800,1195],"img/dent374/ai_uniforma.webp":[1792,2240],"img/dent374/d3p_16_01_14.webp":[1600,898],"img/dent374/d3p_16_01_29.webp":[1600,895],"img/dent374/d3p_15_59_13.webp":[1600,892],"img/dent374/d3p_16_01_46.webp":[1600,879],"img/dent374/d3p_DSCF1768.webp":[1600,1066],"img/dent374/d3p_DSCF1674-2.webp":[1600,1066],"img/dent374/d3p_DSCF1853.webp":[1600,1066],"img/dent374/d3p_DSCF1745.webp":[1600,1066],"img/dent374/d3d_7937.webp":[1600,901],"img/dent374/d3d_7912.webp":[1600,901],"img/dent374/d3d_7907.webp":[1600,901],"img/dent374/d3d_7922.webp":[1600,901]}
VD = {"yg_film":[720,1280],"yg_tur":[720,1280],"yg360-web":[1280,720],"yg-sosyal-1":[720,1280],"yg-sosyal-2":[720,1280],"yg-sosyal-3":[720,1280],"d3_drone":[1280,720],"d3_film":[1280,720],"nk_film_hd":[1080,1920],"nk_reel_hd":[1080,1920],"nk_kurulum":[720,1280],"oz_k2":[1920,1310],"oz_k3":[1920,1194],"oz_open2":[1920,1080],"oz_open3":[1920,1080],"oz_r1":[1080,1920],"oz_reel":[720,1280],"oz_r2":[1080,1920],"bc_film":[720,1280],"bc_yolculuk":[720,1280],"bc_bespoke":[720,1280],"bcs_r1":[400,712],"bcs_r2":[400,712],"bcs_r3":[400,712],"bcs_r4":[400,712],"bcs_r5":[400,712],"bc_teaser":[720,1280],"bc_mono":[720,1280],"bc_web":[720,1280],"bc_web2":[720,1280]}

# ---------- görsel yardımcıları ----------
def outimgs(slug, idx=None, dest=None):
    """PC arşivinden gelen NN.webp'leri repo/is/<dest>/ altına kopyala"""
    dest = dest or slug
    src = f'{OUT}/{slug}'
    fs = sorted(f for f in os.listdir(src) if f.endswith('.webp'))
    if idx is not None: fs = [fs[i] for i in idx if i < len(fs)]
    os.makedirs(f'{R}/is/{dest}/t', exist_ok=True)
    res = []
    for f in fs:
        n = f if dest == slug else f'{slug[:3]}{f}'
        shutil.copy(f'{src}/{f}', f'{R}/is/{dest}/{n}')
        shutil.copy(f'{src}/t/{f}', f'{R}/is/{dest}/t/{n}')
        w, h = Image.open(f'{src}/{f}').size
        res.append(dict(src=f'/is/{dest}/{n}', th=f'/is/{dest}/t/{n}', w=w, h=h))
    return res

def caseimgs(p, names, dest):
    os.makedirs(f'{R}/is/{dest}/t', exist_ok=True)
    res = []
    for n in names:
        f = f'{CASE}/{p}/{n}.webp'
        if not os.path.exists(f): print('YOK', f); continue
        im = Image.open(f); w, h = im.size
        shutil.copy(f, f'{R}/is/{dest}/{n}.webp')
        t = im.convert('RGB'); t.thumbnail((640, 640 if w >= h else 1100)); t.save(f'{R}/is/{dest}/t/{n}.webp', quality=72, method=5)
        res.append(dict(src=f'/is/{dest}/{n}.webp', th=f'/is/{dest}/t/{n}.webp', w=w, h=h))
    return res

def hot(names):
    return [dict(src=PC + n, th=PC + n, w=HOT[n][0], h=HOT[n][1]) for n in names]

def pv(names, caps):  # pilclinics videoları
    return [dict(v=PC + f'vid/{n}.mp4', poster=PC + f'vid/{n}.jpg', w=VD[n][0], h=VD[n][1], cap=c) for n, c in zip(names, caps)]

def yt(i, cap): return dict(yt=i, cap=cap)

# ---------- projeler ----------
P = []
def proj(**k): P.append(k); return k

kl = outimgs('kentlaw')
kv = []
os.makedirs(f'{R}/is/kentlaw/v', exist_ok=True)
for i, c in zip([1, 2, 3, 5, 6], ['Paralegal tanıtımı', 'Green Card piyangosu · Rusça', 'Vatandaşlık başvurusu · İspanyolca', 'Çalışma izni · Rusça', 'Müvekkil hikâyesi · Rusça']):
    for e in ('mp4', 'jpg'): shutil.copy(f'{OUT}/kentlaw/v/k{i}.{e}', f'{R}/is/kentlaw/v/k{i}.{e}')
    kv.append(dict(v=f'/is/kentlaw/v/k{i}.mp4', poster=f'/is/kentlaw/v/k{i}.jpg', w=540, h=960, cap=c))

mb = outimgs('mobeva'); mbs = outimgs('mobeva-urun-cekimi', dest='mobeva')
nkp = caseimgs('nekadent', ['logo_d','logo_l','logo_k','ai_tabela','ai_kartvizit','ai_kirtasiye','ai_kapi','ai_resepsiyon','ai_uniforma'], 'nekadent')
nkw = caseimgs('nekadent', ['w_c_hero','w_c_hizmet','w_c_kadro','w_c_randevu','w_s_implant','w_s_gulus','w_s_orto','w_s_beyaz','w_s_kanal','w_s_lamina','w_s_cocuk','w_s_protez'], 'nekadent')
nkf = caseimgs('nekadent', ['nk_g24','nk_g10','nk_lup','nk_g18','nk_tedavi_genis','nk_g23','nk_pencere','nk_tarama','nk_g25','nk_tedavi','f6953','f6989','fs2','fs6','fs10','fs16','fs22','fs30','fs38','fs46'], 'nekadent')
nkf2 = outimgs('nekadent-cekim', list(range(0, 53, 3)), dest='nekadent')
ozk = caseimgs('ozdem', ['logo_d','logo_l','logo_k','ld08','ld09','m_kartvizit','m_antetli','m_zarf','m_bloknot','m_brosur','m_katalog1','m_katalog2','m_katalog4','m_canta_krem','m_canta_siyah','m_emboss2','m_uniforma_b','m_uniforma_s','m_asili_tabela','m_tabela_ahsap','m_cam','m_isik_duvar','m_resepsiyon2','m_salon_sign'], 'ozdem')
ozf = caseimgs('ozdem', ['lounge','f3697','f3710','f3708','f3720','f3725','f3727','f3762','f3772','f3784','f3806'], 'ozdem')
bck = caseimgs('buket', ['amblem_d','kart_tasarim','ai_kart1','ai_kart2','ai_emboss','ai_kirtasiye','ai_duvar','ai_onluk'], 'buket')
bcf = caseimgs('buket', ['fs3','fs8','fs14','fs27','fs33','fs40','fs47'], 'buket')

proj(slug='mobeva', ad='Mobeva', sektor='Bahçe mobilyası üreticisi', tur=['marka','foto','web','video'],
     kapsam=['Logo','Kurumsal kimlik','Katalog','Ambalaj','Kurulum kılavuzu','Fabrika çekimi','Ürün çekimi','Sosyal medya','Tanıtım filmi','Web sitesi'],
     lead='Bir mobilya markasının dokunulan her yüzeyi bizden çıktı. Logo, katalog, koli, kurulum kılavuzu, fabrika ve stüdyo çekimi, tanıtım filmleri, sosyal medya ve web sitesi. Aynı marka, her yerde aynı ses.',
     site='https://mobeva.com.tr', shot='/ss/mobeva.webp', kapak=mb[1],
     bolum=[('Logo ve kimlik', 'Yeşil zemin, keskin bir amblem ve her ölçüde okunan bir logotip.', [mb[i] for i in [0,1,2,53]]),
            ('Katalog', 'Koleksiyonu sayfa sayfa anlatan ürün kataloğu.', mb[4:11]),
            ('Ambalaj', 'Fabrikadan çıkan her koli markayı taşıyor.', mb[11:15]),
            ('Kurulum kılavuzu', 'Teknik çizimlerle, müşterinin tek başına kurabileceği kılavuzlar.', mb[15:23]),
            ('Fabrika çekimi', 'Ürünün nasıl yapıldığını gösteren siyah beyaz belgesel kareler.', mb[36:53]),
            ('Ürün çekimi', 'Stüdyoda ışığı kurulmuş, e-ticarete ve kataloğa hazır kareler.', mbs + [mb[54]]),
            ('Sosyal medya', 'Kampanya, koleksiyon ve ürün tanıtım tasarımları.', mb[23:32]),
            ('Web sitesi', 'Koleksiyonu kategori kategori sunan kurumsal site.', [mb[i] for i in [3,32,33,34,35]])],
     video=[yt('VKL1gvzkchg', 'Kurulum filmi'), yt('JoI2Tx4mLE0', 'Koleksiyon filmi')])

proj(slug='yahya-guven', ad='Uzm. Dt. Yahya Güven', sektor='Kanal tedavisi uzmanı · İstanbul', tur=['marka','foto','web','video','reklam'],
     kapsam=['Logo','Kurumsal kimlik','Tabela','Web sitesi','Hekim çekimi','Sosyal medya videoları','Google Ads'],
     lead='Bir kanal tedavisi uzmanının markasını sıfırdan kurduk. Amblem ve tabela, satır satır kodlanmış site, mikroskop başında hekim çekimi, sosyal medya videoları ve randevu getiren Google Ads.',
     site='https://yahyaguven.com', shot='/wd/yahya/s.webp', kapak=hot(['img/yahya-guven/360/foto-02.webp'])[0],
     bolum=[('Logo ve kimlik', 'İki kanal eğesi çaprazlanıyor, aralarında bir azı dişi beliriyor. Lacivert zemin, altın amblem.', hot(['img/yahya-guven/logo_d.png','img/yahya-guven/logo_l.png','img/yahya-guven/logo_k.png','img/yahya-guven/g-amblem.webp','img/yahya-guven/g-tabela.webp','img/yahya-guven/g-resepsiyon.webp'])),
            ('Hekim çekimi', 'Hekimi kendi kliniğinde, kendi mikroskobunun başında çektik. Her kare tek tek rötuşlandı.', hot(['img/yahya-guven/360/foto-0%d.webp' % i for i in [1,2,3,4,5,6,7,9]] + ['img/yahya-guven/360/foto-10.webp'])),
            ('Mekân çekimi', 'Teslim günü kliniğin her köşesi.', hot(['img/yahya-guven/v_yg6_%d.webp' % i for i in [1,2,3,4,5,7,8,11]])),
            ('Web sitesi', 'Her tedavinin kendi sayfası var. Reklam hangi tedaviyi vaat ediyorsa hasta o sayfaya iniyor.', hot(['img/yahya-guven/360/mockup-ikili.webp','img/yahya-guven/360/mockup-kanal.webp','img/yahya-guven/360/mockup-mikroskop.webp','img/yahya-guven/360/mockup-zirkon.webp','img/yahya-guven/360/mockup-yorumlar.webp']))],
     video=pv(['yg_film','yg_tur','yg-sosyal-1','yg-sosyal-2','yg-sosyal-3','yg360-web'], ['Klinik filmi','Klinik turu','Hekim anlatıyor','Klinik tanıtımı','Kapıdan koltuğa','Site tanıtımı']),
     ads=[('kanal tedavisi','/kanal-tedavisi'),('kanal yenileme','/kanal-tedavisi-yenileme'),('kırık alet','/kirik-alet-cikarma'),('mikroskopla kanal','/mikroskop-altinda-kanal-tedavisi'),('lezyonlu diş','/lezyonlu-disler'),('zirkon kron','/zirkon-kron')])

proj(slug='nekadent', ad='Nekadent', sektor='Ağız ve diş sağlığı polikliniği · Ankara', tur=['marka','foto','web','video'],
     kapsam=['Logo','Kurumsal kimlik','Web sitesi','Klinik çekimi','Video','Google profili'],
     lead='Yeni açılan bir polikliniğin bütün dijital kimliğini sıfırdan kurduk: logo, kurumsal kimlik, web sitesi, klinik çekimleri ve Google profili. Kartvizitten Google Haritalar\'a kadar her temas noktası aynı dili konuşuyor.',
     site='https://nekadent.com', kapak=nkp[3],
     bolum=[('Logo ve kimlik', 'İki hamlede çizilmiş bir azı dişi, bronz ve espresso paleti, klasik serif logotip.', nkp),
            ('Web sitesi', 'Hizmet sayfaları, hekim kadrosu ve tek dokunuşla randevu.', nkw),
            ('Klinik çekimi', 'Hekimler, tedavi anları ve klinik mekânı. Sitede, reklamda ve sosyal medyada kullanılan kareler.', nkf + nkf2)],
     video=pv(['nk_film_hd','nk_reel_hd','nk_kurulum'], ['Klinik filmi','Reels','Kuruluş hikâyesi']))

proj(slug='kentlaw', ad='Kent Law Partners', sektor='Göçmenlik hukuku bürosu · Chicago, ABD', tur=['marka','foto','web','video','sosyal'],
     kapsam=['Logo','Kurumsal kimlik','Afiş ve billboard','Fuar standı','Avukat portreleri','Sosyal medya yönetimi','Video prodüksiyon','Web sitesi'],
     lead='Chicago\'da bir göçmenlik hukuku bürosu. Logosundan fuar standına, avukat portrelerinden Rusça, İspanyolca ve İngilizce yayınlanan yüzlerce sosyal medya videosuna kadar markanın bütün yüzünü biz yönetiyoruz.',
     site='https://kentlawpartners.com', shot='/wd/kentlaw/s.webp', kapak=kl[3],
     bolum=[('Logo', 'K ve L harfleri tüy kalemle birleşiyor: hukuk, imza ve güven tek işarette.', kl[0:8]),
            ('Kurumsal kimlik', 'Kartvizit, antetli kâğıt, dosya, e-posta imzası.', kl[8:19]),
            ('Afiş, billboard ve fuar', 'Chicago sokaklarında, otobüs duraklarında ve fuarda aynı mesaj: nereden gelirsen gel, yanındayız.', kl[19:33]),
            ('Avukat portreleri', 'Ofiste, pencere önünde ve stüdyoda çekilen portreler.', kl[33:41]),
            ('Video çekimi', 'Ofis içi kurgu sahneleri ve müvekkil görüşmeleri.', kl[41:48]),
            ('Sosyal medya', 'Rusça ve İspanyolca konuşan topluluklar için her hafta yeni içerik.', kl[48:56])],
     video=kv)

proj(slug='ozdem-dental', ad='Özdem Dental', sektor='Ağız ve diş sağlığı polikliniği · Tekirdağ', tur=['marka','foto','web','video'],
     kapsam=['Logo','Kurumsal kimlik','Basılı malzeme','Web sitesi','Klinik çekimi','Video'],
     lead='İki harften bir marka kurduk. Ö ve D tek bir ışıklı forma dönüştü; kartvizitten çantaya, katalogdan web sitesine kadar her yerde aynı sükûnetle tekrar ediyor.',
     site='https://ozdemdental.com', shot='/wd/ozdem/s.webp', kapak=ozk[21],
     bolum=[('Monogram ve kimlik', 'Ö\'nün noktası ışık, O ile D birbirine yaslanıyor. Siyah, altın ve fildişi.', ozk),
            ('Klinik çekimi', 'Hekimler, ekip ve mekân.', ozf)],
     video=pv(['oz_open2','oz_open3','oz_k2','oz_k3','oz_r1','oz_reel','oz_r2'], ['Açılış filmi','Açılış','Klinik tanıtımı','Klinik tanıtımı','Reels','Reels','Reels']))

proj(slug='buket-cikolar', ad='Dt. Buket Çikolar', sektor='Diş hekimi · İstanbul', tur=['marka','web','video'],
     kapsam=['Logo','Kartvizit','Web sitesi','Tanıtım filmi','Reels'],
     lead='Yirmi yıllık bir hekimin kişisel markası. Kalemi kâğıttan kaldırmadan çizilen bir diş, son kıvrımında B oluyor. Sonra film ve Reels ile markayı hareketlendirdik.',
     site='https://buketcikolar.com', shot='/wd/buket/s.webp', kapak=bck[1],
     bolum=[('Monogram ve kimlik', 'Krem, şampanya ve taupe. Bir imza kadar kişisel, bir monogram kadar kalıcı.', bck),
            ('Film kareleri', 'Tanıtım filminden kareler.', bcf)],
     video=pv(['bc_film','bc_yolculuk','bc_bespoke','bc_teaser','bc_mono','bcs_r1','bcs_r2','bcs_r3','bcs_r4','bcs_r5','bc_web','bc_web2'], ['Tanıtım filmi','Hastanın yolculuğu','Bespoke','Teaser','Monogram animasyonu','Reels','Reels','Reels','Reels','Reels','Site tanıtımı','Site tanıtımı']))

d3w = outimgs('dent374')
proj(slug='dent374', ad='Dent374', sektor='Ağız ve diş sağlığı polikliniği · Bolu, Gerede, Düzce', tur=['marka','foto','web','video'],
     kapsam=['Logo','Kurumsal kimlik','Tanıtım filmi','Drone','Fotoğraf','Web sitesi'],
     lead='Tek hekimli bir muayenehane olarak başladı, bugün üç şehirde şubesi var. Markayı büyümenin her adımında yanında olarak kurduk: logo, film, drone, çekim ve şubeleri tek çatıda anlatan site.',
     site='https://dent374.com', shot='/ss/dent374.webp', kapak=hot(['img/dent374/d3p_DSCF1768.webp'])[0],
     bolum=[('Logo ve kimlik', 'Diş silüetinin içine 374 yerleşiyor; mavi dalgalar Abant\'ın göl yüzeyine gönderme.', hot(['img/dent374/logo.png','img/dent374/ai_tabela.webp','img/dent374/ai_resepsiyon.webp','img/dent374/ai_kirtasiye.webp','img/dent374/ai_uniforma.webp'])),
            ('Fotoğraf', 'Sinematik renk düzenli klinik çekimi ve şube açılışı.', hot(['img/dent374/d3p_16_01_14.webp','img/dent374/d3p_16_01_29.webp','img/dent374/d3p_15_59_13.webp','img/dent374/d3p_16_01_46.webp','img/dent374/d3p_DSCF1768.webp','img/dent374/d3p_DSCF1674-2.webp','img/dent374/d3p_DSCF1853.webp','img/dent374/d3p_DSCF1745.webp','img/dent374/d3d_7937.webp','img/dent374/d3d_7912.webp','img/dent374/d3d_7907.webp','img/dent374/d3d_7922.webp'])),
            ('Web sitesi', 'Her şubenin kendi hekim kadrosu, WhatsApp hattı ve Instagram\'ı.', d3w)],
     video=pv(['d3_film','d3_drone'], ['Tanıtım filmi','Drone']) + [yt('5qQaJaP203o', 'Tanıtım filmi · YouTube')])

sip = outimgs('sip2026')
proj(slug='sip2026', ad='SİP 2026', sektor='Spor yaralanmalarını önleme sempozyumu · İstanbul', tur=['marka','web','sosyal'],
     kapsam=['Etkinlik kimliği','Afiş','Web sitesi','Konuşmacı kartları','Sosyal medya'],
     lead='Uluslararası bir sağlık sempozyumunun görsel kimliği, afişi, iki dilli web sitesi ve sosyal medya duyuruları. Konuşmacıdan programa her şey tek sitede.',
     site='https://sip2026.com.tr', kapak=sip[0],
     bolum=[('Afiş ve kimlik', 'Hareket halindeki sporcular, tek bir kompozisyonda.', sip[0:2]),
            ('Konuşmacılar', 'Tüm konuşmacılar için aynı ışıkta, aynı dilde portre kartları.', sip[2:4]),
            ('Web sitesi ve sosyal medya', 'Site lansmanı ve duyuru tasarımları.', sip[4:])])

proj(slug='pilclinics-egitim', ad='PilClinics Eğitim', sektor='Diş hekimlerine online eğitim platformu', tur=['web'],
     kapsam=['Web sitesi','Eğitim satışı','Video ders altyapısı'],
     lead='Diş hekimlerine klinik kurmayı ve yönetmeyi öğreten, eğitim satan bir platform. Modül modül anlatım, video dersler ve satın alma akışı tek sitede.',
     site='https://egitim.pilclinics.com', shot='/wd/egitim/s.webp', kapak=dict(src='/wd/egitim/p.webp', th='/wd/egitim/p.webp', w=720, h=450),
     bolum=[])

ad = outimgs('adagan')
proj(slug='adagan', ad='Adagan Kahve ve Çikolata', sektor='Kafe ve restoran', tur=['foto','web'],
     kapsam=['Mekân çekimi','Ürün ve yemek çekimi','Web sitesi'],
     lead='Kahveden tatlıya, mekândan masaya. Menünün ve sosyal medyanın bütün karelerini çektik, sonra hepsini sitesine taşıdık.',
     site='https://adagankafecikolata.com', shot='/ss/adagankafecikolata.webp', kapak=ad[0],
     bolum=[('Fotoğraf çekimi', 'Ürün, yemek ve mekân.', ad)])

ms = outimgs('mutfak-sofya')
proj(slug='mutfak-sofya', ad='Mutfak Sofya', sektor='Restoran', tur=['foto','web'],
     kapsam=['Mekân çekimi','Yemek çekimi','Web sitesi'],
     lead='Salonun ışığından tabağın buharına. Mekân ve yemek çekimini yaptık, menüyle birlikte web sitesini kurduk.',
     site='https://mutfaksofya.com', kapak=ms[0],
     bolum=[('Fotoğraf çekimi', 'Mekân, yemek ve servis.', ms)])

def simple(src, slug, ad, sektor, tur, kapsam, lead, baslik, alt, site=None, shot=None, kapak=0, video=None):
    im = outimgs(src, dest=slug) if src == slug else outimgs2(src, slug)
    return proj(slug=slug, ad=ad, sektor=sektor, tur=tur, kapsam=kapsam, lead=lead, site=site, shot=shot, kapak=im[kapak],
                bolum=[(baslik, alt, im)], video=video or [])

def outimgs2(src, dest):
    s = f'{OUT}/{src}'; fs = sorted(f for f in os.listdir(s) if f.endswith('.webp'))
    os.makedirs(f'{R}/is/{dest}/t', exist_ok=True); res = []
    for f in fs:
        shutil.copy(f'{s}/{f}', f'{R}/is/{dest}/{f}'); shutil.copy(f'{s}/t/{f}', f'{R}/is/{dest}/t/{f}')
        w, h = Image.open(f'{s}/{f}').size
        res.append(dict(src=f'/is/{dest}/{f}', th=f'/is/{dest}/t/{f}', w=w, h=h))
    return res

simple('beygida','beygida','Bey Gıda','Gıda üreticisi',['marka','web'],['Logo','Web sitesi'],'B ve G harflerinden doğan bir logo, ardından markanın kurumsal web sitesi.','Logo','İç içe geçen iki harf ve tek kırmızı nokta.',site='https://beygidakurumsal.com')
simple('nevabahce','nevabahce','Nevabahçe','Fide ve çiçek üreticisi',['marka'],['Logo','Kurumsal kimlik','Ambalaj','Raf sistemi','Araç giydirme'],'Yapraktan doğan bir N. Logo, saksı ambalajı, raf sistemi ve araç giydirme.','Logo, ambalaj ve araç','Bitki yaprağı ile N harfi tek formda.')
simple('aktasplant','aktas-plant','Aktaş Plant','Bitki üreticisi',['marka'],['Ambalaj','Kartvizit','Katalog'],'Orkide kutusundan katalog sayfasına, rafta fark edilen bir ambalaj dili.','Ambalaj, kartvizit ve katalog','Ürün kutuları, kartvizit ve katalog sayfaları.')
simple('alkilic-emek','alkilic-emek','Alkılıç Emek İnşaat','İnşaat firması',['marka','web'],['Logo','Kurumsal kimlik','Web sitesi'],'Sarı ve lacivertle güven veren bir inşaat markası: logo, baret ve kurumsal web sitesi.','Logo, kimlik ve web','Şantiyeden web sitesine aynı renkler.')
simple('kasabalife','kasabalife','Kasaba Life','Konaklama ve yaşam markası',['marka'],['Logo','Kurumsal kimlik','Ambalaj'],'El yazısı bir logo, çatı formunda bir amblem; yastıktan çantaya sıcak bir kimlik.','Logo ve kimlik','Ahşap, keten ve kahve tonları.')
simple('mahirogullari','mahirogullari','Prof. Dr. Mahir Mahiroğulları','Ortopedi uzmanı',['marka','web'],['Logo','Kurumsal kimlik','Tabela','Web sitesi'],'Bir ortopedi profesörünün kişisel markası: monogram, tabela, basılı set ve web sitesi.','Logo, kimlik ve web','Kırmızı ve beyazla net, akılda kalan bir monogram.',site='https://mahirogullari.com',shot='/ss/mahirogullari.webp')
simple('serap-kayhan','serap-kayhan','Uzm. Dr. Serap Kayhan','Hekim',['marka','web'],['Logo','Kurumsal kimlik','Web sitesi'],'Pudra tonlarında zarif bir kişisel marka ve web sitesi.','Kimlik ve web','Kartvizitten ekrana yumuşak ve sakin.')
simple('bahcemizburada','bahcemizburada','bahcemizburada.com','Bitki e-ticaret',['marka','web'],['Logo','Kurumsal kimlik','Tipografi','E-ticaret sitesi'],'Online bitki satan bir markanın logosu, renk ve tipografi sistemi ve e-ticaret sitesi.','Logo, kimlik ve e-ticaret','İki b harfi bir yaprağa dönüşüyor.')
simple('dokuzen','dokuzen','Dokuzen','Yapı ve mimarlık',['marka'],['Logo','Kurumsal kimlik','Tabela'],'Çatı çizgisinden doğan bir logo, tabela ve billboard uygulamaları.','Logo ve uygulamalar','Lacivert ve beyazla sade bir yapı markası.')
simple('fide-dunyasi','fide-dunyasi','Fide Dünyası','Fide üreticisi',['marka'],['Logo','Kurumsal kimlik','Davetiye'],'Filizlenen bir tohumdan logo; kartvizit, davetiye ve tipografi sistemi.','Logo ve kimlik','Koyu yeşil ve canlı limon yeşili.')
simple('art2art','art2art','Art2Art','Sanat ve tasarım',['marka'],['Logo','Kartvizit','Renk sistemi'],'Hareketli bir figürden doğan logo ve renk varyasyonları.','Logo ve kartvizit','Kırmızı, mor ve mavi tonlarında bir sistem.')
simple('modelsan','modelsan','Modelsan','Bahçe mobilyası üreticisi',['marka','web','video'],['Katalog','Web sitesi','Tanıtım filmi'],'Koleksiyon katalogları, kurumsal site ve fabrika tanıtım filmi.','Katalog ve web','Sayfa sayfa koleksiyon.',site='https://modelsan.com',shot='/ss/modelsan.webp',video=[yt('ho6IkBahlJ8','Tanıtım filmi')])
simple('nanortopedi','nanortopedi','Nanortopedi','Ortopedi kliniği',['marka','web'],['Logo','Web sitesi'],'Hareket eden bir figürden logo ve hastayı randevuya götüren web sitesi.','Logo ve web','Lacivert ve turkuaz.',site='https://nanortopedi.com',shot='/ss/nanortopedi.webp')
simple('esanadolu','esanadolu','Esanadolu','Yangın güvenliği',['web','video'],['Web sitesi','Tanıtım filmi'],'Yangın söndürme sistemleri üreten bir firmanın kurumsal sitesi ve tanıtım filmi.','Web sitesi','Masaüstü ve mobilde kurumsal site.',video=[yt('ZRb8vVc91E8','Tanıtım filmi')])
simple('dokumoda','doku-moda','Doku Moda','Moda markası',['marka','web'],['Logo','Ambalaj','E-ticaret sitesi'],'Kadın giyim markası için logo, alışveriş çantası ve e-ticaret sitesi.','Kimlik ve e-ticaret','Koleksiyon sayfaları ve ambalaj.')
simple('smartflexies','smartflexies','Smart Flexies','Yapı ürünleri',['marka','web'],['Logo','Tabela','Web sitesi'],'Yeşil bir amblem, tabela ve ürünleri anlatan web sitesi.','Logo ve web','Masaüstü ve mobil.')
simple('nardos','nardos','Nardos','Kurumsal',['web'],['Web sitesi'],'Kurumsal web sitesi tasarımı.','Web sitesi','Masaüstü ve tablet.')
simple('pil-medya','pil-medya','Pil Medya','Kendi markamız',['marka'],['Logo','Kurumsal kimlik','Tipografi','Tabela'],'Bir pil ve bir kamera: enerji ve görüntü. Kendi kimliğimizi de kendimiz kurduk.','Logo ve kimlik','Mor, fıstık yeşili ve siyah.')

LOGOLAR = []
os.makedirs(f'{R}/is/logolar/t', exist_ok=True)
for src, ad_ in [('luzift','Lüzift'),('olivetopia','Olivetopia'),('modelpark','Modelpark')]:
    for f in sorted(x for x in os.listdir(f'{OUT}/{src}') if x.endswith('.webp')):
        shutil.copy(f'{OUT}/{src}/{f}', f'{R}/is/logolar/{src}-{f}'); shutil.copy(f'{OUT}/{src}/t/{f}', f'{R}/is/logolar/t/{src}-{f}')
        w, h = Image.open(f'{OUT}/{src}/{f}').size
        LOGOLAR.append(dict(src=f'/is/logolar/{src}-{f}', th=f'/is/logolar/t/{src}-{f}', w=w, h=h, ad=ad_))

# ---------- şablon ----------
E = html.escape
T = open(f'{R}/isler.html', encoding='utf-8').read()
HEAD = T[:T.index('</head>')]
HDR = T[T.index('<div class="cur"'):T.index('<main>')]
FTR = T[T.index('</main>') + 7:T.index('<div class="lb"')]
CONTACT = T[T.index('<section class="contact g"'):T.index('</main>')]
def absurl(x):
    return re.sub(r'(href|src)="(?!https?:|/|#|mailto:|tel:)([^"]+)"', r'\1="/\2"', x)
def page(path, title, desc, body, sek=None, canon=None, og='/og.jpg'):
    canon = canon or 'https://pilmedya.com/' + path.replace('.html', '')
    h = HEAD
    h = re.sub(r'<title>.*?</title>', f'<title>{E(title)}</title>', h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + E(desc), h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + E(desc), h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(title), h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + canon, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + canon, h)
    h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + ('https://pilmedya.com' + og if og.startswith('/') else og), h)
    h = h.replace('ortak.css?v=11', 'ortak.css?v=' + V).replace('fonts.css?v=11', 'fonts.css?v=' + V)
    h += f'<link rel="stylesheet" href="/proje.css?v={V}">\n</head>\n<body>\n'
    out = absurl(h) + absurl(HDR) + '<main>\n' + body + '\n' + CONTACT.replace('kayıt <span>senin.</span>', 'marka <span>senin.</span>') + '</main>\n' + absurl(FTR)
    out += f'<script src="/veri.js?v={V}"></script>\n<script src="/ortak.js?v={V}"></script>\n<script src="/proje.js?v={V}"></script>\n</body>\n</html>\n'
    os.makedirs(os.path.dirname(f'{R}/{path}') or R, exist_ok=True)
    open(f'{R}/{path}', 'w', encoding='utf-8').write(out)

SEK = [('/isler','Video','video'),('/web-tasarim','Web siteleri','web'),('/marka','Marka & grafik','marka'),('/fotograf','Fotoğraf','foto')]
def sek(cur):
    return '<nav class="sek" aria-label="Çalışma türü">' + ''.join(f'<a href="{u}"' + (' aria-current=page' if k == cur else '') + f'>{t}</a>' for u, t, k in SEK) + '</nav>'

def fig(it, alt, cls='gi'):
    return f'<figure class="{cls}"><button type="button" data-full="{it["src"]}" aria-label="Büyüt: {E(alt)}"><img src="{it["th"]}" alt="{E(alt)}" width="{it["w"]}" height="{it["h"]}" loading="lazy" decoding="async"></button></figure>'

def vcard(v, ad_):
    if 'yt' in v:
        return f'<button class="pv h yt" type="button" data-id="{v["yt"]}" aria-label="{E(v["cap"])} oynat"><span class="vf"><img src="https://i.ytimg.com/vi/{v["yt"]}/hqdefault.jpg" alt="{E(ad_)} · {E(v["cap"])}" loading="lazy"><i aria-hidden="true"></i></span><b>{E(v["cap"])}</b></button>'
    o = 'h' if v['w'] > v['h'] else 'v'
    return f'<button class="pv {o}" type="button" data-th="{v["v"]}" data-poster="{v["poster"]}" aria-label="{E(v["cap"])} izle"><span class="vf"><img src="{v["poster"]}" alt="{E(ad_)} · {E(v["cap"])}" loading="lazy"><i aria-hidden="true"></i></span><b>{E(v["cap"])}</b></button>'

def card(p, big=False):
    k = p['kapak']
    return (f'<a class="pc{" big" if big else ""}" href="/proje/{p["slug"]}"><span class="pf"><img src="{k["th"]}" alt="{E(p["ad"])}" loading="lazy" decoding="async"></span>'
            f'<small>{E(p["sektor"])}</small><b>{E(p["ad"])}</b><em>{E(" · ".join(p["kapsam"][:4]))}</em></a>')

ORDER = [p['slug'] for p in P]
for i, p in enumerate(P):
    nx = P[(i + 1) % len(P)]
    b = [f'<div class="phero g pj"><p class="crumb"><a href="/">Ana sayfa</a> / <a href="/isler">Çalışmalar</a> / <a href="/marka">Marka & grafik</a></p>',
         f'<p class="eye">{E(p["sektor"])}</p><h1 class="d">{E(p["ad"])}</h1><p class="lead">{E(p["lead"])}</p>',
         '<ul class="tags">' + ''.join(f'<li>{E(x)}</li>' for x in p['kapsam']) + '</ul>',
         '<div class="acts">' + (f'<a class="btn p" href="{p["site"]}" target="_blank" rel="noopener">Siteyi aç ↗</a>' if p.get('site') else '') +
         '<a class="btn" href="https://wa.me/905550260311?text=' + 'Merhaba%2C%20' + re.sub(r'[^A-Za-z0-9]', lambda m: '%%%02X' % ord(m.group()) if ord(m.group()) < 128 else ''.join('%%%02X' % c for c in m.group().encode()), p['ad']) + '%20gibi%20bir%20i%C5%9F%20i%C3%A7in%20yaz%C4%B1yorum.">Benzerini istiyorum</a></div></div>']
    k = p['kapak']
    b.append(f'<figure class="pkapak g"><img src="{k["src"]}" alt="{E(p["ad"])}" width="{k["w"]}" height="{k["h"]}" fetchpriority="high"></figure>')
    n = 0
    for t, alt, items in p['bolum']:
        if not items: continue
        n += 1
        b.append(f'<section class="g pb"><div class="ph"><span class="no">{n:02d}</span><h2 class="d">{E(t)}</h2><p>{E(alt)}</p></div><div class="gal{" az" if len(items) < 4 else ""}">' + ''.join(fig(it, f'{p["ad"]} · {t}') for it in items) + '</div></section>')
    if p.get('shot'):
        n += 1
        dom = re.sub(r'^https?://', '', p.get('site') or '')
        b.append(f'<section class="g pb"><div class="ph"><span class="no">{n:02d}</span><h2 class="d">Canlı site</h2><p>Üstüne gel ya da kaydır: sayfa baştan sona akar.</p></div>'
                 f'<div class="brw"><div class="bb"><i></i><i></i><i></i><span>{E(dom)}</span></div><div class="scr"><img src="{p["shot"]}" alt="{E(dom)} ekran görüntüsü" loading="lazy"></div></div>'
                 + (f'<p class="more"><a class="btn p" href="{p["site"]}" target="_blank" rel="noopener">{E(dom)} ↗</a></p>' if p.get('site') else '') + '</section>')
    if p.get('ads'):
        n += 1
        b.append(f'<section class="g pb"><div class="ph"><span class="no">{n:02d}</span><h2 class="d">Google Ads</h2><p>Hesabı sıfırdan, elle kurduk. Amaç tıklama değil randevu: her reklam, vaat ettiği tedavinin sayfasına iniyor.</p></div><ul class="ads">'
                 + ''.join(f'<li><span>“{E(q)}”</span><i aria-hidden="true">→</i><b>{E(u)}</b></li>' for q, u in p['ads']) + '</ul></section>')
    if p.get('video'):
        n += 1
        b.append(f'<section class="g pb"><div class="ph"><span class="no">{n:02d}</span><h2 class="d">Video</h2><p>Sesi açarak izleyin.</p></div><div class="vg">' + ''.join(vcard(v, p['ad']) for v in p['video']) + '</div></section>')
    b.append(f'<a class="nextp g" href="/proje/{nx["slug"]}"><small>Sıradaki proje</small><b>{E(nx["ad"])} <span>→</span></b></a>')
    page(f'proje/{p["slug"]}.html', f'{p["ad"]} · Pil Medya', f'{p["ad"]}: {", ".join(p["kapsam"])}. {p["lead"]}'[:300], '\n'.join(b), og=k['src'] if k['src'].startswith('/') else k['src'])

FEATS = ['mobeva','yahya-guven','nekadent','kentlaw','ozdem-dental','buket-cikolar','dent374','sip2026']
BY = {p['slug']: p for p in P}
# marka.html
mk = [p for p in P if 'marka' in p['tur'] and p['slug'] not in FEATS]
body = (f'<div class="phero g"><p class="crumb"><a href="/">Ana sayfa</a> / Çalışmalar</p><h1 class="d">Marka <span>& grafik.</span></h1>{sek("marka")}'
        '<p class="lead">Logo, kurumsal kimlik, katalog, ambalaj, tabela ve afiş. Her marka için ayrı bir dil kurduk; projeye girin, baştan sona görün.</p></div>'
        '<section class="g pb"><div class="ph"><h2 class="d">Uçtan uca</h2><p>Logodan siteye, çekimden reklama. Markanın bütün yüzünü kurduğumuz işler.</p></div><div class="pcg">'
        + ''.join(card(BY[s], True) for s in FEATS) + '</div></section>'
        '<section class="g pb"><div class="ph"><h2 class="d">Kimlik ve tasarım</h2><p>Logo, ambalaj, katalog ve kurumsal kimlik projeleri.</p></div><div class="pcg">'
        + ''.join(card(p) for p in mk) + '</div></section>'
        '<section class="g pb"><div class="ph"><h2 class="d">Logo arşivi</h2><p>Daha fazla logo çalışması.</p></div><div class="gal">' + ''.join(fig(it, it['ad'] + ' logo') for it in LOGOLAR) + '</div></section>')
page('marka.html', 'Marka ve grafik tasarım · Pil Medya', 'Logo, kurumsal kimlik, katalog, ambalaj, tabela ve afiş tasarımı. Mobeva, Kent Law Partners, Nekadent, Özdem Dental ve daha fazlası.', body)

# fotograf.html
FOTO = [('mobeva', [36,37,38,40,42,44,48,52,54] , 'mb'), ]
pick = []
def take(slug, sect, idxs):
    p = BY[slug]
    for t, alt, items in p['bolum']:
        if t == sect:
            for i in idxs:
                if i < len(items): pick.append((items[i], p))
take('adagan', 'Fotoğraf çekimi', [0,3,7,10,14,18,22,27,31,36,41,46])
take('mutfak-sofya', 'Fotoğraf çekimi', [0,2,4,6,7,9,12,16,20,25,30,36])
take('nekadent', 'Klinik çekimi', [0,1,2,4,6,8,9,11])
take('yahya-guven', 'Hekim çekimi', [0,1,2,3,4,6,7])
take('mobeva', 'Fabrika çekimi', [0,1,3,6,8,10,14,16])
take('mobeva', 'Ürün çekimi', [0,1,5,7,9])
take('kentlaw', 'Avukat portreleri', [0,3,4,6,7])
take('ozdem-dental', 'Klinik çekimi', [0,2,4,6,8])
take('dent374', 'Fotoğraf', [0,4,6,8,10])
import random; random.seed(7)
# türleri karıştır ama aynı marka yan yana gelmesin
groups = {}
for it, p in pick: groups.setdefault(p['slug'], []).append((it, p))
mixed = []
while any(groups.values()):
    for k in list(groups):
        if groups[k]: mixed.append(groups[k].pop(0))
fp = [BY[s] for s in ['adagan','mutfak-sofya','nekadent','yahya-guven','mobeva','kentlaw','ozdem-dental','dent374']]
body = (f'<div class="phero g"><p class="crumb"><a href="/">Ana sayfa</a> / Çalışmalar</p><h1 class="d">Fotoğ<span>raf.</span></h1>{sek("foto")}'
        '<p class="lead">Restoran, klinik, fabrika ve stüdyo. Işığını kurduğumuz, tek tek rötuşladığımız kareler. Bir kareye dokunun, büyüsün.</p></div>'
        '<section class="g pb"><div class="gal fg">' + ''.join(fig(it, f'{p["ad"]} fotoğraf çekimi').replace('</button>', f'</button><figcaption><a href="/proje/{p["slug"]}">{E(p["ad"])}</a></figcaption>') for it, p in mixed) + '</div></section>'
        '<section class="g pb"><div class="ph"><h2 class="d">Çekim projeleri</h2><p>Her çekimin tamamı proje sayfasında.</p></div><div class="pcg">' + ''.join(card(p) for p in fp) + '</div></section>')
page('fotograf.html', 'Fotoğraf çekimi · Pil Medya', 'Restoran, kafe, klinik, fabrika ve stüdyo fotoğraf çekimi. Mekân, ürün, yemek ve portre.', body)

json.dump([dict(slug=p['slug'], ad=p['ad'], sektor=p['sektor'], kapsam=p['kapsam'], kapak=p['kapak']['th'], tur=p['tur']) for p in P], open('/tmp/projeler.json', 'w'), ensure_ascii=False)
print(len(P), 'proje')
