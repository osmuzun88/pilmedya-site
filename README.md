# pilmedya.com

Statik site. Cloudflare Pages bu repoya bağlı: `main` dalına her push 1 dakikada canlıya çıkar (build yok, çıktı klasörü kök).

- Sayfalar: index, isler, hizmetler, web-tasarim, hakkimizda, iletisim, kvkk, 404 (.html, temiz URL .htaccess ile)
- `v/` videolar, `wd/` web vitrini kareleri, `veri.js` iş/site listesi, `ortak.css` / `ortak.js` ortak stil ve etkileşim
- `_redirects` eski WordPress adreslerinin 301 yönlendirmeleri, `_headers` güvenlik ve önbellek başlıkları (Cloudflare Pages). `.htaccess` eski Hostinger için, Pages kullanmaz.
- `_kaynak/`: ilk sürümü üreten build.py / pages.py (referans, yayına gitmez)



Son yayın tetikleme: 2026-12-08
