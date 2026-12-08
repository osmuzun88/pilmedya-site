# pilmedya.com

Statik site. `main` dalına her push, GitHub Actions ile Hostinger'a (public_html) FTP üzerinden otomatik yüklenir; sadece değişen dosyalar gider.

- Sayfalar: index, isler, hizmetler, web-tasarim, hakkimizda, iletisim, kvkk, 404 (.html, temiz URL .htaccess ile)
- `v/` videolar, `wd/` web vitrini kareleri, `veri.js` iş/site listesi, `ortak.css` / `ortak.js` ortak stil ve etkileşim
- `.htaccess`: https + www yönlendirmesi, eski WordPress URL'lerinin 301'leri, güvenlik başlıkları, önbellek
- `_kaynak/`: ilk sürümü üreten build.py / pages.py (referans, yayına gitmez)

Yayından sonra Hostinger CDN önbelleği eski sayfayı gösterirse: hPanel → Performans → CDN → Önbelleği temizle.
