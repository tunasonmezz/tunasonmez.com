# tunasonmez.com

<p><img src="https://img.shields.io/badge/TR-T%C3%BCrk%C3%A7e-0b7a52?style=for-the-badge" alt="Türkçe"> <a href="README.en.md"><img src="https://img.shields.io/badge/EN-English-d9dcd6?style=for-the-badge&labelColor=8a9097" alt="English"></a></p>

Kişisel portföy sitemin kaynak kodu: **[tunasonmez.com](https://tunasonmez.com)**

- Saf HTML, CSS ve JavaScript; çerçeve yok.
- Sayfalar tek bir Python betiğiyle (`build.py`) ortak şablondan üretiliyor: `python3 build.py`
- Hafif animasyonlar (`assets/site.js`): kelime kelime beliren başlık, sayaçlar, kaydırınca beliren bloklar, çizilerek gelen grafik. "Hareketi azalt" tercihine saygılı.
- Mobil uyumlu; iPhone Safari ve Android Chrome'da test edildi.
- `saha-demo.html`: SOS Saha arayüz demosu. Finans Paneli demosu (`panel-demo/`) panelden üretilmiş statik çıktı olduğu için bu depoya eklenmedi.
- IIS üzerinde barındırılıyor; `web.config` HTTP → HTTPS yönlendirmesini yapıyor.

> Özgeçmiş PDF'i bu depoda yer almıyor.
