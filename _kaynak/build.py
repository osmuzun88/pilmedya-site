import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TEL='0555 026 03 11';TELH='tel:+905550260311'
def wa(msg):
    from urllib.parse import quote
    return 'https://wa.me/905550260311?text='+quote(msg)
ADR='Astra Konutları, Paşaköy Mah. 2261. Sk. B/19, 14200 Bolu Merkez'
MAP='https://www.google.com/maps/search/?api=1&query=Pilmedya+Dijital+Reklam+Ajans%C4%B1+Bolu'
NAV=[('isler.html','İşler'),('hizmetler.html','Hizmetler'),('web-tasarim.html','Web tasarım'),('hakkimizda.html','Hakkımızda'),('iletisim.html','İletişim')]
FONTS='<link rel="preload" href="fonts/bsd-latin-832b15.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/inter-latin-567244.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="fonts.css">'
SITE='https://pilmedya.com/'
SCHEMA='''<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","@id":"https://pilmedya.com/#ajans","name":"Pil Medya","alternateName":"Pilmedya Dijital Reklam Ajansı","url":"https://pilmedya.com/","logo":"https://pilmedya.com/icon-512.png","image":"https://pilmedya.com/og.jpg","description":"Bolu merkezli dijital reklam ajansı: reklam filmi, Reels, sosyal medya yönetimi, drone, ürün fotoğrafı, kurumsal kimlik ve web tasarım.","telephone":"+905550260311","email":"hello@pilmedya.com","address":{"@type":"PostalAddress","streetAddress":"Astra Konutları, Paşaköy Mah. 2261. Sk. B/19","addressLocality":"Merkez","addressRegion":"Bolu","postalCode":"14200","addressCountry":"TR"},"areaServed":"TR","sameAs":["https://www.instagram.com/pilmedya/","https://www.youtube.com/@pilmedya","https://www.linkedin.com/company/pilmedia/","https://www.facebook.com/pilmedya.digitalagency/"]}</script>'''

def head(title,desc,full=True,fn='index.html'):
    url=SITE+('' if fn=='index.html' else fn.replace('.html',''))
    meta=f'''<title>{title}</title>
<link rel="artifact-thumbnail" href="og.jpg">
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0c0a14">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Pil Medya">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="favicon.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS}
<link rel="stylesheet" href="ortak.css">
'''+(SCHEMA if fn=='index.html' else '')+'\n'
    if full:
        return '<!doctype html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+meta+'</head>\n<body>\n'
    return '<meta charset="utf-8">\n'+meta+'<script>document.documentElement.lang="tr"</script>\n'

def header(cur,wamsg):
    links=''.join(f'<a href="{u}"{" aria-current=page" if u==cur else ""}>{t}</a>' for u,t in NAV)
    mlinks=''.join(f'<a href="{u}"{" aria-current=page" if u==cur else ""}>{t}</a>' for u,t in [('index.html','Ana sayfa')]+NAV)
    return f'''<div class="cur" id="cur" aria-hidden="true"><span>İzle</span></div>
<header class="top g" id="hdr">
  <a class="brand" href="index.html" aria-label="Pil Medya ana sayfa"><img src="logo.webp" alt="Pil Medya" width="247" height="215"></a>
  <nav class="main" aria-label="Ana menü">{links}<a class="btn p wa" href="{wa(wamsg)}">WhatsApp</a><button class="btn mbtn" id="mopen" aria-expanded="false" aria-controls="menu">Menü</button></nav>
</header>
<div class="menu g" id="menu" aria-hidden="true"><button class="btn x" id="mclose">Kapat</button>{mlinks}<small>{TEL} · Bolu</small></div>
'''

def contact(wamsg,title='Sıradaki<br>kayıt <span>senin.</span>'):
    return f'''<section class="contact g" id="iletisim">
  <h2 class="d">{title}</h2>
  <div class="acts" style="margin-top:36px">
    <span class="mag"><a class="btn p" href="{wa(wamsg)}">WhatsApp'tan yaz</a></span>
    <span class="mag"><a class="btn" href="{TELH}">Ara: {TEL}</a></span>
  </div>
  <div class="cgrid">
    <div><h4>Ofis</h4><p>{ADR}</p><p style="margin-top:10px"><a href="{MAP}">Haritada aç</a></p></div>
    <div><h4>Telefon</h4><p><a href="{TELH}">{TEL}</a></p></div>
    <div><h4>E-posta</h4><p><a href="mailto:hello@pilmedya.com">hello@pilmedya.com</a></p></div>
  </div>
</section>
'''

def footer(wamsg):
    links=''.join(f'<a href="{u}">{t}</a>' for u,t in NAV)
    return f'''<footer class="g"><img src="logo.webp" alt="Pil Medya" width="247" height="215"><nav aria-label="Alt menü">{links}<a href="https://www.instagram.com/pilmedya/">Instagram</a><a href="https://www.youtube.com/@pilmedya">YouTube</a><a href="https://www.linkedin.com/company/pilmedia/">LinkedIn</a><a href="https://www.facebook.com/pilmedya.digitalagency/">Facebook</a></nav><div>© 2026 Pil Medya · <a href="kvkk.html">KVKK ve çerezler</a></div></footer>
<div class="bar"><a class="btn" href="{TELH}">Ara</a><a class="btn p" href="{wa(wamsg)}">WhatsApp</a></div>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Video"><button class="btn x" id="lbx">Kapat</button><button class="btn nv pv" id="lbp" aria-label="Önceki">←</button><video id="lbv" muted loop playsinline></video><button class="btn nv nx" id="lbn" aria-label="Sonraki">→</button><div class="t" id="lbt"></div><a class="btn p ig" href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener">Daha fazlası Instagram'da</a></div>
<script src="veri.js"></script>
<script src="ortak.js"></script>
'''

def page(fn,cur,title,desc,wamsg,body,css='',js='',full=True,contact_title=None):
    out=head(title,desc,full,fn)
    if css: out+=f'<style>\n{css}\n</style>\n'
    out+=header(cur,wamsg)+'<main>\n'+body+(contact(wamsg,contact_title) if contact_title else contact(wamsg))+'</main>\n'+footer(wamsg)
    if js: out+=f'<script>\n{{\n{js}\n}}\n</script>\n'
    if full: out+='</body>\n</html>\n'
    open(fn,'w').write(out)

IGB='''<section class="igb" aria-label="Instagram"><div class="in g"><div><h2 class="d">Yüzlercesi<br>Instagram'da.</h2><p>Sitede seçtiklerimiz var. Her hafta yeni çekim, tamamı @pilmedya hesabında.</p></div><span class="mag"><a class="btn" href="https://www.instagram.com/pilmedya/" target="_blank" rel="noopener">@pilmedya'yı aç</a></span></div><div class="igs" id="igs" aria-hidden="true"></div></section>
'''
import pages
pages.build(globals())

# 404: alt klasörlerde de çalışsın, indekslenmesin
_p=open('404.html',encoding='utf-8').read()
_p=_p.replace('<link rel="canonical" href="https://pilmedya.com/404">','<base href="/"><meta name="robots" content="noindex">')
open('404.html','w',encoding='utf-8').write(_p)
