#!/usr/bin/env python3
# Ali Tuna Sönmez portföy sitesi: sayfa üretici
import pathlib
OUT = pathlib.Path(__file__).parent
CV = "Ali_Tuna_Sonmez_CV.pdf"
LI = "https://www.linkedin.com/in/ali-tuna-s%C3%B6nmez-674895188"
GH = "https://github.com/tunasonmezz"
IC_GH = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0c2.3-1.5 3.3-1.2 3.3-1.2.6 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .3"/></svg>'
IC_LI = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>'
IC_MAIL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M3 5.5h18v13H3z"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="m3.5 6 8.5 7 8.5-7"/></svg>'
IC_CV = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6 2.8h8.5L19 7.3v13.9H6z"/><path fill="none" stroke="currentColor" stroke-width="1.8" d="M14 3v5h5M9 12.5h7M9 16h7"/></svg>'

MAIL = "tuna@tunasonmez.com"
NAV = [("projeler", "projeler.html", "01", "Projeler"), ("deneyim", "deneyim.html", "02", "Deneyim"), ("hakkinda", "hakkinda.html", "03", "Hakkında"), ("ozgecmis", "ozgecmis.html", "04", "Özgeçmiş")]

def page(fname, title, desc, current, body):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}><i>{n}</i>{t}</a>' for k, h, n, t in NAV)
    html = f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ali Tuna Sönmez">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://tunasonmez.com/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Schibsted+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#ffffff">
<link rel="stylesheet" href="assets/site.css?v=20261208">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="index.html">tuna<span>.</span>sönmez</a>
  <nav class="nav" aria-label="Sayfalar">{nav}</nav>
  <div class="top-actions"><a class="icon-link" href="{GH}" target="_blank" rel="noopener" aria-label="GitHub" title="GitHub">{IC_GH}</a><a class="icon-link" href="{LI}" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn">{IC_LI}</a><a class="btn" href="iletisim.html">İletişime geç</a></div>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
  <div><a class="logo" href="index.html">tuna<span>.</span>sönmez</a><p style="margin-top:8px">İş analitiği ve raporlama · Bursa / İstanbul</p></div>
  <nav aria-label="Alt menü"><a href="projeler.html">Projeler</a><a href="deneyim.html">Deneyim</a><a href="hakkinda.html">Hakkında</a></nav>
  <nav class="foot-icons" aria-label="Bağlantılar"><a href="mailto:{MAIL}">{IC_MAIL}E-posta</a><a href="{LI}" target="_blank" rel="noopener">{IC_LI}LinkedIn</a><a href="{GH}" target="_blank" rel="noopener">{IC_GH}GitHub</a><a href="ozgecmis.html">{IC_CV}Özgeçmiş</a></nav>
  <div class="fine"><span>© 2026 Ali Tuna Sönmez</span><span>Proje görsellerinde örnek veri kullanılmıştır.</span></div>
</div></footer>
<script src="assets/site.js?v=20261208"></script>
</body>
</html>
'''
    (OUT / fname).write_text(html, encoding="utf-8")

def frame(url, inner, cls=""):
    return f'<div class="frame"><div class="bar"><i></i><i></i><i></i><span>{url}</span></div><div class="shot {cls}">{inner}</div></div>'

FIN_IMG = '<img src="assets/01-haftalik-finans.png" alt="Haftalık finansal durum ekranı, örnek veri" loading="lazy">'
SAHA_IMG = '<img src="assets/m-03-sayim.jpg" alt="SOS Saha sayım ekranı, örnek veri" loading="lazy">'
def phones(items, cls=""):
    return '<div class="phones ' + cls + '">' + "".join(f'<figure><img src="assets/{f}" alt="{c}, örnek veri" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in items) + '</div>'

PRIM_INNER = '''<small>HEDEF FORMÜLÜ</small><p>Hedef = geçen yıl × (1 + büyüme beklentisi + işletme hedefi) × takvim</p>
<div class="meter">Grup 1 <span><i style="width:61%"></i></span> %61 → %102</div>
<div class="meter">Grup 2 <span><i style="width:52%"></i></span> %52 → %88</div>'''

PROJECTS = [
    dict(key="finans", href="finans.html", n="01", year="2025", status="Her gün kullanımda", name="Finans ve Raporlama Paneli",
         sub="Dört şubenin kasası, gideri ve haftalık raporu tek yerde",
         body="Şube Excel dosyalarını ve Mikro ERP verisini her gün otomatik içe aktaran (ETL) şirket içi web paneli. Günlük kasa mutabakatı, gelir-gider, personel hakedişi, kredi, kart ve senet takibini topluyor; haftalık finansal durum raporunu ve şube karşılaştırmalarını kendiliğinden üretiyor.",
         tags=["ETL", "Kasa mutabakatı", "ASP.NET Core 8", "MySQL", "Hangfire", "Mikro ERP API"],
         stats=[("4", "şube"), ("8+", "modül"), ("Haftalık", "otomatik rapor")],
         media=frame("finans-paneli / haftalık", FIN_IMG), demo="demo.html"),
    dict(key="prim", href="prim.html", n="02", year="Şirket içi", status="Aktif", name="Hedef ve Prim Modeli",
         sub="Satış personeli için veriye dayalı hedef ve prim",
         body="Her şube ve ürün alt grubu için hedefi geçen yılın aynı döneminden, büyüme beklentilerinden ve takvim etkisinden türeten; ağırlıklı puanla primi hesaplayan ve ay içinde “bu hızla ay sonunda nerede oluruz” sorusunu cevaplayan model.",
         tags=["KPI", "Hedef projeksiyonu", "Ağırlıklı puan", "Excel"],
         stats=[("10–12", "satış personeli"), ("%30", "prim tavanı"), ("Ay içi", "projeksiyon")],
         media=frame("hedef-ve-prim-modeli", PRIM_INNER, "formula"), demo=None),
    dict(key="saha", href="saha.html", n="03", year="2024", status="Ürüne dönüştü", name="SOS Saha",
         sub="Satışı durdurmadan stok sayımı, Mikro ERP'ye doğrulamalı aktarım",
         body="Mikro ERP kullanan mağazalar için Android sayım uygulaması, mağazada çalışan Windows sunucu servisi ve yönetim paneli. Kendi işletmemiz için sayım aracı olarak başladı; çevrimdışı çalışma, otomatik yedekleme ve kurulum paketiyle başka işletmelere kurulabilir bir ürüne dönüştü.",
         tags=["Android · Kotlin", "Jetpack Compose", ".NET Windows servisi", "Mikro ERP API", "Yapay zekâ destekli geliştirme"],
         stats=[("~1.300", "satırlık canlı sayım"), ("Çevrimdışı", "çalışma")],
         media=frame("sos-saha / sayım", SAHA_IMG, "phone"), demo="saha-demo.html"),
]

# ---------- ana sayfa ----------
cards = "".join(f'''<a class="card" href="{p["href"]}">{p["media"]}
<div class="card-meta"><h3>{p["name"]}</h3><span class="year">{p["year"]}</span></div>
<p>{p["sub"]}</p><span class="tagline">{p["status"]}</span></a>''' for p in PROJECTS)

home = f'''<section class="hero"><div class="wrap">
  <div>
    <div class="status"><b></b>İş analitiği ve raporlama rollerine açığım</div>
    <h1>Ham ve dağınık veriyi iş kararlarına yön veren <span class="acc">raporlara</span> dönüştürüyorum.</h1>
    <p class="lede">Dört yıldır çok şubeli bir perakende işletmesinin raporlama, ön muhasebe ve stok süreçlerini yönetiyorum. Excel ile başlayan bu yapıyı; <em>günlük kullanılan bir finans paneline</em>, veriye dayalı bir prim modeline ve Mikro ERP ile entegre bir saha uygulamasına dönüştürdüm. Şimdi ise kurumsal bir ekipte ERP, CRM ve operasyon sistemlerinden gelen verileri ETL süreçleriyle işleyip <em>KPI raporlarına ve yönetim panellerine</em> dönüştürerek değer katmak istiyorum.</p>
    <div class="cta"><a class="btn solid" href="projeler.html">Projeleri gör →</a><a class="btn" href="ozgecmis.html">Özgeçmiş →</a></div>
  </div>
  <aside class="report" aria-label="Örnek haftalık rapor">
    <div class="report-head"><span><b>rapor</b> --hafta 49 --tüm-şubeler</span><span>örnek veri</span></div>
    <div class="report-main">
      <small>Haftalık ciro</small>
      <div class="big"><strong id="ciro">1.146.726 TL</strong><span class="chg">+%2,0</span></div>
      <svg class="spark" id="spark" viewBox="0 0 300 64" preserveAspectRatio="none" aria-hidden="true"></svg>
    </div>
    <ul class="rows mono" id="rows">
      <li><span>Fiş sayısı</span><span><b class="v">4.244</b> <i class="up">+%5,1</i></span></li>
      <li><span>Fiş ortalaması</span><span><b class="v">270 TL</b> <i class="down">−%2,9</i></span></li>
      <li><span>En çok büyüyen</span><span><b>Şube D</b> <i class="up">+%2,1</i></span></li>
      <li><span>Kasa farkı</span><span class="warn">1 şube · −250 TL</span></li>
    </ul>
    <div class="report-foot mono" id="rfoot">› bulgu: artış fiş adedinden geliyor, sepet küçüldü</div>
  </aside>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><div><div class="eyebrow">Seçili projeler</div><h2>Her gün kullanılan işler.</h2></div><a class="link" href="projeler.html">Tüm projeler ↗</a></div>
  <div class="cards">{cards}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="eyebrow">Ne yapıyorum</div>
  <ul class="do">
    <li><h3><i>01</i>Raporlama ve KPI</h3><p>Haftalık ve çeyrek dönem yönetim raporları, YoY karşılaştırma, ürün grubu performansı, hedef ve prim modelleri. Rapor önce cevabı, sonra ayrıntıyı gösterir.</p></li>
    <li><h3><i>02</i>ETL ve veri entegrasyonu</h3><p>Mikro ERP'den API ile veri çekmek, şube Excel dosyalarını otomatik içe aktarmak, mükerrer kaydı ve tutarsızlığı kaynağında yakalamak.</p></li>
    <li><h3><i>03</i>Süreç otomasyonu</h3><p>Elle yapılan işi kurala bağlamak: Excel VBA ve Power Query'den web paneline, oradan sahada çalışan uygulamaya kadar.</p></li>
  </ul>
</div></section>

<section class="section"><div class="wrap now">
  <div><div class="eyebrow">Şu an</div><h2>SOS Saha'yı geliştiriyorum, YBS okuyorum.</h2>
  <p>Anadolu Üniversitesi'nde Yönetim Bilişim Sistemleri okurken SOS Saha'yı ilk işletmelere kurulabilir hale getiriyorum.</p></div>
  <a class="link" href="deneyim.html">Tüm deneyim ↗</a>
</div></section>

<section class="closing"><div class="wrap">
  <h2>Verinizden bir cevap mı arıyorsunuz?</h2>
  <p>İş analitiği ve raporlama rollerine açığım. En hızlı yol e-posta.</p>
  <div class="cta"><a class="btn solid" href="iletisim.html">İletişime geç</a><a class="btn" href="ozgecmis.html">Özgeçmiş →</a></div>
</div></section>

<script>
{{
  const pts=[1017,1039,1057,1075,1093,1111,1125,1147];
  const s=document.getElementById('spark');
  if(s){{const mn=Math.min(...pts)-20,mx=Math.max(...pts)+10,W=300,H=64;
    const xy=pts.map((v,i)=>[i*(W/(pts.length-1)),H-4-(v-mn)/(mx-mn)*(H-10)]);
    const d=xy.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' ');
    const last=xy[xy.length-1];
    s.innerHTML='<path d="'+d+' L300 64 L0 64 Z" fill="#e4f3ec"/><path id="sl" d="'+d+'" fill="none" stroke="#0b7a52" stroke-width="2.2" vector-effect="non-scaling-stroke"/><circle cx="'+last[0]+'" cy="'+last[1]+'" r="3.5" fill="#0b7a52"/>';}}
  const rows=[...document.querySelectorAll('#rows li')],foot=document.getElementById('rfoot');
  const still=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!still&&rows.length){{
    rows.forEach(r=>{{r.style.opacity=0;r.style.transform='translateY(4px)';r.style.transition='opacity .35s ease, transform .35s ease';}});
    foot.textContent='› hesaplanıyor';
    let i=0;const t=setInterval(()=>{{
      if(i<rows.length){{rows[i].style.opacity=1;rows[i].style.transform='none';i++;foot.textContent='› hesaplanıyor'+'.'.repeat(i%4);}}
      else{{clearInterval(t);foot.innerHTML='› bulgu: artış fiş adedinden geliyor, sepet küçüldü <span style="display:inline-block;width:7px;height:12px;background:#0b7a52;vertical-align:-1px;animation:blink 1s steps(1) infinite"></span>';}}
    }},520);
    const st=document.createElement('style');st.textContent='@keyframes blink{{50%{{opacity:0}}}}';document.head.appendChild(st);
  }}
}}
</script>'''
page("index.html", "Ali Tuna Sönmez · İş Analitiği ve Raporlama",
     "İş analitiği ve raporlama portföyü: finans paneli, hedef ve prim modeli, SOS Saha. Canlı demolar ve vaka anlatımları.", None, home)

# ---------- projeler ----------
rows = ""
for p in PROJECTS:
    tags = "".join(f"<li>{t}</li>" for t in p["tags"])
    stats = "".join(f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in p["stats"])
    demo = f'<a class="alt" href="{p["demo"]}">Demoyu aç ↗</a>' if p["demo"] else ""
    rows += f'''<article class="prow">
  <a class="pmedia card" href="{p["href"]}">{p["media"]}</a>
  <div>
    <div class="pnum"><span>{p["n"]}</span><span>{p["year"]}</span><b>● {p["status"]}</b></div>
    <h2>{p["name"]}</h2><p class="sub">{p["sub"]}</p>
    <p class="body">{p["body"]}</p>
    <ul class="tags">{tags}</ul>
    <div class="stats">{stats}</div>
    <div class="plinks"><a href="{p["href"]}">Vakayı oku →</a>{demo}</div>
  </div>
</article>'''
plist = f'''<section class="page-head"><div class="wrap">
  <div class="eyebrow">Projeler</div>
  <h1>Kendi işletmemizin sorunlarından çıkan, her gün kullanılan işler.</h1>
  <p>Excel'le başlayan raporlama işi; bir finans paneline, veriye dayalı bir prim modeline ve bir saha ürününe dönüştü. Her projenin vakası, hangi sorundan çıktığını ve nasıl kurulduğunu anlatıyor.</p>
</div></section>
<section><div class="wrap plist">{rows}</div></section>
<section class="section"><div class="wrap">
  <div class="eyebrow">Başlangıç</div>
  <div class="do"><li style="list-style:none"><h3><i>2022</i>Stok transfer otomasyonu</h3><p>Şubeler arası mal transferleri elle yazılan irsaliyelerle takip ediliyordu. Excel VBA ile, OneDrive üzerinden şubelerin ortak kullandığı bir transfer ve irsaliye aracı yaptım. İşletmede kurduğum ilk otomasyondu; sonraki her şey buradan büyüdü.</p></li></div>
</div></section>'''
page("projeler.html", "Projeler · Ali Tuna Sönmez", "Finans paneli, hedef ve prim modeli, SOS Saha.", "projeler", plist)

# ---------- vaka sayfaları ----------
def case(fname, p, intro, story, highlights, results, tools, nxt):
    demo = f'<a class="btn solid" href="{p["demo"]}">Demoyu aç ↗</a>' if p["demo"] else ""
    stats = "".join(f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in p["stats"])
    hl = "".join(f"<li>{h}</li>" for h in highlights)
    rs = "".join(f"<li>{h}</li>" for h in results)
    tg = "".join(f"<li>{t}</li>" for t in tools)
    body = f'''<section class="page-head" style="padding-bottom:28px"><div class="wrap">
  <a class="back" href="projeler.html">← Tüm projeler</a>
  <div class="case-meta"><span>{p["year"]}</span><span>{p["sub"]}</span><b>● {p["status"]}</b></div>
  <h1>{p["name"]}</h1>
  <p>{intro}</p>
  <div class="stats">{stats}</div>
  <div class="cta">{demo}<a class="btn" href="iletisim.html">Bu proje hakkında konuşalım</a></div>
</div></section>
<div class="wrap case-hero-img">{p.get("hero") or p["media"].replace('class="shot ', 'class="shot big-shot ')}</div>
<div class="wrap case-grid">
  <article class="story">{story}</article>
  <aside class="side">
    <div><h4>Öne çıkanlar</h4><ul class="hl">{hl}</ul></div>
    <div class="result"><h4>Sonuç</h4><ul class="hl">{rs}</ul></div>
    <div><h4>Kullandıklarım</h4><ul class="tags" style="margin-top:0">{tg}</ul></div>
  </aside>
</div>
<div class="wrap"><p class="note">Ekran görüntülerinde örnek veri kullanılmıştır.</p>
<a class="next" href="{nxt[0]}"><span>Sonraki proje</span><strong>{nxt[1]} →</strong></a></div>'''
    page(fname, f'{p["name"]} · Ali Tuna Sönmez', p["sub"], "projeler", body)

F, P, S = PROJECTS
S["hero"] = phones([("m-03-sayim.jpg", "Bölge seçip okut"), ("m-04-sayim-ozeti.jpg", "Fark özeti"), ("m-05-fiyat-stok.jpg", "Fiyat ve stok sorgusu")], "three")
case("finans.html", F,
 "Dört şubenin günlük kasasını doğrulayan, gelir-gider ve personel hakedişlerini tutan, haftalık finansal durum raporunu kendiliğinden üreten şirket içi web paneli. Analizden yayına kadar tek başıma geliştirdim.",
 '''<h2>Başlangıç noktası</h2>
<p>Her şube günün sonunda kasasını ayrı bir Excel dosyasına giriyordu. Kasa farkını bulmak için dosyaları tek tek açmak, beklenen nakdi elle hesaplamak gerekiyordu; bir fark çoğu zaman günler sonra fark ediliyordu. Giderler, personel ödemeleri, krediler ve kart borçları da farklı tablolardaydı. “Bu hafta işletme ne durumda?” sorusunun cevabı her hafta yeniden, elle hazırlanıyordu.</p>
<h2>Ne kurdum</h2>
<h3><i>01</i>Veriyi tek yerde toplamak (ETL)</h3>
<p>Şube dosyaları her gün otomatik içe aktarılıyor; satış ve stok verisi Mikro ERP'den API ile çekiliyor. Aynı günün iki kez aktarılmasını engelleyen kurallar var, bir kayıt yalnızca bir kez sayılıyor. Döviz kurları her gün TCMB'den alınıyor.</p>
<h3><i>02</i>Günlük kasa mutabakatı</h3>
<p>Panel her şube için beklenen kasayı hesaplıyor (gelirler − nakit çıkışlar) ve sayılan kasayla karşılaştırıyor. Fark ekranda hemen görünüyor ve açıklamasıyla birlikte kayda geçiyor. Böylece fark aynı gün, sorumlusu belliyken konuşuluyor.</p>
<figure>''' + frame("finans-paneli / kasa", '<img src="assets/02-gunluk-kasa.png" alt="Günlük kasa mutabakatı ekranı, örnek veri" loading="lazy">') + '''<figcaption>Günlük kasa mutabakatı · örnek veri</figcaption></figure>
<h3><i>03</i>Gelir, gider ve personel</h3>
<p>Giderler kategori ağacıyla tutuluyor; bir gider birden fazla kategoriye ya da şubeye bölünebiliyor. Birden çok şubede çalışan personelin maaşı çalıştığı şubelere otomatik dağıtılıyor; böylece şube kârlılığı gerçeğe yakın çıkıyor. Hakediş, avans ve prim aynı yerde.</p>
<h3><i>04</i>Finansman takibi</h3>
<p>Krediler ve taksit planları, kart limitleri ve ekstreleri, senet vadeleri, demirbaşlar.</p>
<h3><i>05</i>Raporlar</h3>
<p>Haftalık finansal durum raporu otomatik hazırlanıyor: stok, demirbaş ve alacaklardan toplam varlık; cari borç, kredi, kart ve senetlerden toplam borç; borç/varlık oranı. Yanında ciro, fiş sayısı, fiş ortalaması, şube kırılımı ve gider özeti. Şube karşılaştırma ekranı aynı haftayı dört şube için yan yana koyuyor.</p>
<figure>''' + frame("finans-paneli / şube-karşılaştırma", '<img src="assets/03-sube-karsilastirma.png" alt="Haftalık şube karşılaştırması, örnek veri" loading="lazy">') + '''<figcaption>Haftalık şube karşılaştırması · örnek veri</figcaption></figure>
<figure>''' + frame("finans-paneli / ana-gösterge", '<img src="assets/06-ana-gosterge.png" alt="Ana gösterge paneli, örnek veri" loading="lazy">') + '''<figcaption>Ana gösterge paneli · örnek veri</figcaption></figure>
<h2>Nasıl çalışıyor</h2>
<ol class="flow"><li>Şube Excel dosyaları + Mikro ERP API</li><li>Otomatik içe aktarma ve doğrulama</li><li>Veritabanı (MySQL)</li><li>Günlük kasa · haftalık rapor · şube karşılaştırma</li></ol>
<h2>Verdiğim kararlar</h2>
<h3><i>01</i>Excel'i kaldırmadım, kaynak yaptım</h3><p>Şubeler alışık oldukları dosyayla çalışmaya devam ediyor; panel o dosyayı okuyor. Kimsenin alışkanlığını değiştirmeden veri tek yerde toplandı.</p>
<h3><i>02</i>Kural koda, istisna açıklamaya</h3><p>Kasa farkı formülü sabit; fark çıktığında açıklaması da kayda bağlanıyor. Rakam ve sebep birlikte kayda geçiyor.</p>
<h3><i>03</i>İnternete açmadan uzaktan erişim</h3><p>Panel yalnızca yetkili kullanıcılara açık. Kod değişiklikleri otomatik derlenip dağıtılıyor.</p>
<h2>Başlangıç: stok transfer otomasyonu (2022)</h2>
<p>Bu panelden önce, şubeler arası transferler için Excel VBA ve OneDrive ile ortak bir transfer ve irsaliye aracı kurmuştum. İşletmedeki ilk otomasyondu; panel bu yolun devamı.</p>''',
 ["Şube dosyaları ve Mikro ERP'den günlük otomatik veri alımı", "Mükerrer kaydı engelleyen veri bütünlüğü kuralları", "Maaşın çalışılan şubelere otomatik dağıtımı", "Haftalık finansal durum raporu: varlık, borç, B/V oranı, ciro, gider"],
 ["Haftalık rapor artık elle hazırlanmıyor, panelden hazır alınıyor.", "Kasa farkları aynı gün konuşuluyor.", "Şube bazında gelir, gider ve kârlılık tek ekranda.", "2025'ten beri her gün kullanılıyor."],
 ["ASP.NET Core 8", "Entity Framework Core", "MySQL / MariaDB", "Hangfire", "EPPlus · ClosedXML", "Mikro ERP API", "TCMB EVDS", "GitHub Actions"],
 ("prim.html", "Hedef ve Prim Modeli"))

case("prim.html", P,
 "Satış personelini ürün grubu bazında, adil ve ölçülebilir hedeflerle ödüllendiren; ay içinde “bu hızla ay sonunda nerede oluruz” sorusunu cevaplayan prim modeli.",
 '''<h2>Başlangıç noktası</h2>
<p>Satış personelinin primi elle ve sezgiyle belirleniyordu. Hangi ürün grubunun öncelikli olduğu, hedefin neden o rakam olduğu çalışanlara net değildi. Adil bulunmayan bir hedef motivasyonu düşürür; çok kolay bir hedef ise maliyettir.</p>
<h2>Ne kurdum</h2>
<h3><i>01</i>Hedefi veriden türetmek</h3>
<p>Her şube ve her ürün alt grubu için aynı formülü kullandım:</p>
<div class="formula-box">Hedef = geçen yılın aynı dönemi × (1 + tedarikçinin büyüme beklentisi + işletmenin büyüme hedefi) × takvim düzeltmesi</div>
<p>Geçen yılın aynı dönemini taban almak mevsimselliği kendiliğinden hesaba katıyor. Takvim düzeltmesi, tarihi yıldan yıla kayan ve satışı belirgin etkileyen dönemleri hedefe yansıtıyor.</p>
<h3><i>02</i>Ağırlıklı puan</h3>
<p>Her alt grubun gerçekleşmesi farklı ağırlıkla puana dönüşüyor; işletmenin öncelik verdiği gruplar daha çok puan getiriyor. Prim = toplam puan × puan değeri, üst sınırı maaşın %30'u.</p>
<h3><i>03</i>Ay içi projeksiyon</h3>
<p>Satış verisi girildikçe gerçekleşme oranı ve ay sonu projeksiyonu kendiliğinden güncelleniyor. Örneğin ayın 18'inde %61'de olan bir grubun bu hızla ay sonunu %102 ile kapatacağı görülüyor; geride kalan grup erken fark ediliyor.</p>
<h3><i>04</i>Müzakere</h3>
<p>Hedefler çalışanlarla paylaşıldı, gerekçesi anlatıldı ve birlikte konuşuldu; dönem içinde koşullar değiştiğinde revize edildi.</p>
<h2>Nasıl çalışıyor</h2>
<ol class="flow three"><li>Girdiler: geçmiş yıl verisi, büyüme beklentisi, takvim etkisi</li><li>Şube hedefi: ekiple mutabakat ve hedef projeksiyonu</li><li>Prim hakedişi: satış performansına göre otomatik hesaplama</li></ol>
<h2>Verdiğim karar</h2>
<p>Hedefleri ürün grubu bazında ölçülebilir kıldım. Model, prim tartışmasını “neden bu kadar?” sorusundan “hangi grupta gerideyiz?” sorusuna taşıdı.</p>''',
 ["Geçmiş yıl tabanlı, mevsimselliği hesaba katan hedef", "Ürün grubuna göre ağırlıklı puan", "Maaşın %30'u ile sınırlı prim", "Ay içi gerçekleşme ve ay sonu projeksiyonu"],
 ["Prim ve hedef hesapları elle yapılmaktan çıktı.", "Her çalışan hedefinin nereden geldiğini ve ay içinde nerede durduğunu görebiliyor.", "KPI tasarımı, ağırlıklandırma ve tahmin aynı modelde."],
 ["Excel", "Power Query", "VBA", "KPI tasarımı", "Satış projeksiyonu"],
 ("saha.html", "SOS Saha"))

case("saha.html", S,
 "Mikro ERP kullanan mağazalarda satışı durdurmadan stok sayımı yapmayı ve sonucu ERP'ye doğrulayarak aktarmayı sağlayan saha uygulaması. 2024'te kendi işletmemiz için başladı, 2026'da ürüne dönüştü.",
 '''<h2>Başlangıç noktası</h2>
<p>Stok sayımı için mağazanın kapanması, sayımın kâğıda ya da Excel'e yazılması, sonra ERP'ye elle girilmesi gerekiyordu. Sayım sürerken yapılan satışlar sonucu bozuyordu; elle aktarımda hata kaçınılmazdı.</p>
<h2>Ne kurdum</h2>
<h3><i>01</i>Android sayım uygulaması</h3>
<p>Operatör listeden adını seçip PIN'iyle giriyor, sayıma katılıyor ve ürünleri barkodla okutuyor. Aynı sayıma birden çok telefon katılabiliyor; aynı ürün birden çok yerde sayılırsa adetler toplanıyor. Ekranlar operatörün yetkisine göre açılıyor.</p>
''' + phones([("m-01-kim-calisiyor.jpg", "Kim çalışıyor?"), ("m-02-pin.jpg", "PIN"), ("m-06-sayimlar.jpg", "Açık sayımlar"), ("m-04-aktarim-onayi.jpg", "Aktarım onayı")], "four") + '''
<h3><i>02</i>Bağlantı kesilse de sayım sürer</h3>
<p>İnternet ya da ağ kesildiğinde okutma devam ediyor. Kayıtlar telefonda bekliyor, kaybolmuyor; bağlantı gelince bir kez gönderiliyor. Sayım açma, kapatma ve aktarım ise sunucu gerektiriyor.</p>
<h3><i>03</i>Mağazadaki sunucu ve yönetim paneli</h3>
<p>Mağaza bilgisayarında çalışan SOS Sunucu cihazları, operatörleri, yetkileri, sayımları ve yedekleri yönetiyor. Telefon sunucuya panelden üretilen tek kullanımlık QR koduyla eşleşiyor. Yönetici her okutmayı bölgesi, cihazı ve operatörüyle görebiliyor; fark raporunu Excel olarak alabiliyor.</p>
<figure>''' + frame("sos-sunucu / sayım-detayı", '<img src="assets/p-03-sayim-detayi.jpg" alt="SOS Sunucu sayım detayı ekranı, örnek veri" loading="lazy">') + '''<figcaption>Yönetim paneli · sayım detayı · örnek veri</figcaption></figure>
<figure>''' + frame("sos-sunucu / operatörler", '<img src="assets/p-04-operatorler.jpg" alt="SOS Sunucu operatörler ve yetkiler ekranı, örnek veri" loading="lazy">') + '''<figcaption>Operatörler ve yetkiler · örnek veri</figcaption></figure>
<h3><i>04</i>Satış sürerken sayım</h3>
<p>Normal sayımın yanında dinamik sayım var: mağaza açıkken, satışı durdurmadan sayım yapılabiliyor ve sonuç yine doğru çıkıyor.</p>
<h3><i>05</i>Onaylı kapanış ve ERP'ye aktarım</h3>
<p>Kapanışta sayılan, fazla ve eksik ürünlerin özeti çıkıyor. Aktarım geri alınamadığı için 2 saniye basılı tutarak onaylanıyor; büyük farklarda sunucu ek onay istiyor. Sonuç Mikro ERP'ye API üzerinden aktarılıyor ve her satır ERP'deki kayıtla doğrulanıyor.</p>
<h2>Nasıl çalışıyor</h2>
<ol class="flow"><li>Android cihaz: sayım</li><li>Mağaza sunucusu: eşitleme, yedek</li><li>Doğrulama</li><li>Mikro ERP: API ile aktarım</li></ol>
<h2>Nasıl geliştirdim</h2>
<p>Uygulamayı yapay zekâ kodlama ajanlarıyla geliştirdim. İşi rollere böldüm (Android, sunucu, test), her sürüm için kabul kontrol listesi yazdım ve her sürümü gerçek cihazda deneyip kayda geçirdim. Kod yazmanın yanında ürün yönetimini de üstlendim: neyin ne zaman ve hangi koşulla “bitti” sayılacağına karar verdim.</p>''',
 ["Satış sürerken sayım", "Bağlantısız çalışma, kayıt kaybı yok", "Operatör + PIN ve yetkiye göre ekranlar", "QR ile cihaz eşleştirme", "Onay katmanlı, doğrulamalı ERP aktarımı"],
 ["Satışı süren bir mağazada yaklaşık 1.300 satırlık canlı sayım yapıldı ve Mikro ERP'ye doğrulanarak aktarıldı.", "Başka işletmelere kurulabilir hale geldi."],
 ["Kotlin", "Jetpack Compose", "Room", "WorkManager", "CameraX + ML Kit", ".NET Windows servisi", "SQLite", "Mikro ERP API", "Yapay zekâ kodlama ajanları"],
 ("finans.html", "Finans ve Raporlama Paneli"))

# ---------- deneyim ----------
exp = f'''<section class="page-head"><div class="wrap">
  <div class="eyebrow">Deneyim</div>
  <h1>Çok şubeli perakendede raporlama, ön muhasebe ve stok.</h1>
  <p>Dört yıldır bir perakende işletmesine dışarıdan raporlama, ön muhasebe ve stok yönetimi hizmeti veriyorum; bu işin içinden çıkan sorunlar için araçlar geliştiriyorum.</p>
</div></section>
<section><div class="wrap timeline">
  <div class="job"><div class="when"><b>Şub. 2022 – Halen</b>Bursa<br>Serbest</div>
    <div><h2>Raporlama ve Operasyon Analizi <span>· SOS Market Gıda Tic. Ltd. Şti.</span></h2>
    <p>4–5 şubeli perakende işletmesine dışarıdan raporlama, ön muhasebe ve stok yönetimi hizmeti.</p>
    <ul class="hl">
      <li><b>Finansal raporlama ve otomasyon:</b> Günlük kasa mutabakatı, masraf takibi ve Mikro ERP'den otomatik veri çekimi için web tabanlı finans ve raporlama paneli geliştirmek; düzenli raporları otomatikleştirmek.</li>
      <li><b>Satış ve performans raporlaması:</b> Haftalık satış performans raporlarını otomatikleştirmek; gelir-gider kırılımı, YoY karşılaştırma ve ürün grubu bazında yüzde değişim içeren çeyrek dönem yönetim raporları hazırlamak.</li>
      <li><b>KPI ve prim modeli:</b> Geçmiş yıl verisi, büyüme beklentileri ve takvim etkilerine dayalı şube hedefleri ile satış personeli prim modeli kurgulamak; hedefleri ekiple müzakere ederek uygulamak.</li>
      <li><b>Stok ve transfer yönetimi:</b> Excel VBA ve OneDrive ile şubeler arası transfer irsaliyesi sistemi kurmak.</li>
    </ul></div></div>
  <div class="job"><div class="when"><b>2024 – Halen</b>Kendi projesi</div>
    <div><h2>Ürün Geliştirici <span>· SOS Saha</span></h2>
    <p>Mikro ERP kullanan perakendeciler için saha uygulaması. 2024'te işletme içi sayım aracı olarak başladı, 2026'da ürüne dönüştü.</p>
    <ul class="hl">
      <li>Satış sürerken stok sayımı yapılabilen Android uygulaması, Windows sunucu servisi ve yönetim panelini uçtan uca geliştirmek.</li>
      <li>Satışın sürdüğü gerçek bir mağazada yaklaşık 1.300 satırlık canlı sayım yapmak ve sonuçları Mikro ERP'ye API üzerinden doğrulayarak aktarmak.</li>
      <li>Geliştirmeyi görev tanımı, kod incelemesi ve test adımlarıyla yönetilen yapay zekâ kodlama ajanlarıyla yürütmek.</li>
    </ul></div></div>
</div></section>
<section><div class="wrap two">
  <div><div class="eyebrow">Eğitim</div>
    <div class="item"><h3>Yönetim Bilişim Sistemleri</h3><p>Anadolu Üniversitesi Açıköğretim Fakültesi · Lisans, devam ediyor · Eyl. 2025 – Halen</p></div>
    <div class="item"><h3>Dijital Oyun Tasarımı</h3><p>Bahçeşehir Üniversitesi · %100 İngilizce program · Eyl. 2016 – Tem. 2022</p></div></div>
  <div><div class="eyebrow">Dil ve araçlar</div>
    <div class="item"><h3>İngilizce</h3><p>İleri seviye (B2–C1)</p></div>
    <div class="item"><h3>Araçlar</h3><p>SQL · Excel (Pivot, Power Query, VBA) · Mikro ERP · ETL · ASP.NET Core · Android</p></div>
    <div class="item"><h3>Özgeçmiş</h3><p><a href="ozgecmis.html" style="color:var(--acc);font-weight:600">Özgeçmişi aç →</a></p></div></div>
</div></section>'''
page("deneyim.html", "Deneyim · Ali Tuna Sönmez", "Raporlama ve operasyon analizi, SOS Saha, eğitim.", "deneyim", exp)

# ---------- hakkında ----------
about = f'''<section class="page-head" style="padding-bottom:28px"><div class="wrap"><div class="eyebrow">Hakkında</div></div></section>
<div class="wrap about">
  <div>
    <div class="photo"><img src="assets/tuna.jpg" alt="Ali Tuna Sönmez" width="900" height="900"></div>
    <dl class="facts">
      <div><dt>Konum</dt><dd>Bursa / İstanbul</dd></div>
      <div><dt>Şu an</dt><dd>Raporlama ve operasyon analizi (serbest), SOS Saha</dd></div>
      <div><dt>Okuyor</dt><dd>Yönetim Bilişim Sistemleri, Anadolu Üniversitesi</dd></div>
      <div><dt>Odak</dt><dd>İş analitiği, raporlama, ETL</dd></div>
    </dl>
  </div>
  <div>
    <h1>Raporu güzel göstermek değil, doğru soruya cevap vermesini sağlamak istiyorum.</h1>
    <div class="story">
      <p>Raporlamaya bir perakende işletmesinin içinde başladım. Çok şubeli bir işletmede kasa mutabakatını, şubeler arası transferi ve ay sonunda “bu ay nasıl geçti?” sorusunun cevabını ben takip ediyordum. Verinin dağınık olduğu yerde <em>her kararın biraz tahmine kaldığını</em> orada gördüm.</p>
      <p>İlk çözümlerim Excel'di: VBA ile şubeler arası transfer aracı, otomatikleşen haftalık satış raporları, geçmiş yıl verisinden türetilen bir hedef ve prim modeli. Excel yetmediğinde, veriyi şubelerden ve Mikro ERP'den her gün kendiliğinden toplayan bir finans paneli kurdum. Bugün işletmede her gün kullanılıyor.</p>
      <p>Aynı yolun devamında SOS Saha'yı geliştirdim: satış sürerken stok sayımı yapıp sonucu ERP'ye doğrulayarak aktaran bir uygulama. Geliştirmeyi yapay zekâ kodlama ajanlarıyla yürüttüm; görev tanımını, kontrol listesini ve “bitti” kararını ben verdim.</p>
      <p>Şimdi bu birikimi kurumsal ölçekte, <em>iş analitiği ve raporlama</em> ekibinde büyütmek istiyorum. Kendi çabamla geldiğim yerin üzerine deneyimli insanlardan öğreneceklerimi eklemek, en çok merak ettiğim şey.</p>
    </div>
  </div>
</div>
<section class="section"><div class="wrap">
  <div class="eyebrow">Kullandığım araçlar</div>
  <div class="toolset">
    <div><h4>Analiz ve raporlama</h4><ul class="tags"><li>SQL</li><li>Excel</li><li>Pivot</li><li>Power Query</li><li>KPI tasarımı</li><li>YoY analiz</li></ul></div>
    <div><h4>Veri ve entegrasyon</h4><ul class="tags"><li>ETL</li><li>Mikro ERP</li><li>Mikro ERP API</li><li>MySQL</li><li>TCMB EVDS</li></ul></div>
    <div><h4>Otomasyon</h4><ul class="tags"><li>VBA</li><li>Hangfire</li><li>GitHub Actions</li><li>OneDrive</li></ul></div>
    <div><h4>Uygulama</h4><ul class="tags"><li>ASP.NET Core</li><li>Android</li><li>Yapay zekâ kodlama ajanları</li></ul></div>
  </div>
</div></section>'''
page("hakkinda.html", "Hakkında · Ali Tuna Sönmez", "Ali Tuna Sönmez hakkında.", "hakkinda", about)

# ---------- iletişim ----------
contact = f'''<section class="page-head"><div class="wrap">
  <div class="eyebrow">İletişim</div>
  <h1>Bir rapor, bir rol ya da bir soru için yazın.</h1>
</div></section>
<div class="wrap contact">
  <div>
    <p style="color:#3a3f45;font-size:1.08rem">İş analitiği ve raporlama rollerine açığım. En hızlı yol e-posta.</p>
    <a class="mail" href="mailto:{MAIL}">{IC_MAIL}{MAIL}</a>
  </div>
  <ul class="clist">
    <li><span>E-posta</span><a class="il" href="mailto:{MAIL}">{IC_MAIL}{MAIL}</a></li>
    <li><span>LinkedIn</span><a class="il" href="{LI}" target="_blank" rel="noopener">{IC_LI}Ali Tuna Sönmez ↗</a></li>
    <li><span>GitHub</span><a class="il" href="{GH}" target="_blank" rel="noopener">{IC_GH}tunasonmezz ↗</a></li>
    <li><span>Özgeçmiş</span><a class="il" href="ozgecmis.html">{IC_CV}Özgeçmişi aç →</a></li>
    <li><span>Konum</span><b style="font-weight:600">Bursa / İstanbul</b></li>
  </ul>
</div>'''
page("iletisim.html", "İletişim · Ali Tuna Sönmez", "Ali Tuna Sönmez ile iletişim.", None, contact)

# ---------- özgeçmiş ----------
def items(lst): return "".join(f"<li>{x}</li>" for x in lst)
cvb = f"""<section class="page-head" style="padding-bottom:20px"><div class="wrap cv-head">
  <div>
    <div class="eyebrow">Özgeçmiş</div>
    <h1>Ali Tuna Sönmez</h1>
    <p class="cv-role">İş Analitiği ve Raporlama · Finansal Raporlama ve Stok Yönetimi · ERP Veri Entegrasyonu</p>
    <ul class="cv-contact"><li>Bursa / İstanbul</li><li><a class="il" href="mailto:{MAIL}">{IC_MAIL}{MAIL}</a></li><li><a href="index.html">tunasonmez.com</a></li><li><a class="il" href="{LI}" target="_blank" rel="noopener">{IC_LI}LinkedIn</a></li><li><a class="il" href="{GH}" target="_blank" rel="noopener">{IC_GH}GitHub</a></li></ul>
  </div>
  <div class="cta cv-actions"><a class="btn solid" href="{CV}" download>PDF indir ↓</a><a class="btn" href="{CV}" target="_blank" rel="noopener">PDF'i aç ↗</a></div>
</div></section>
<div class="wrap cv">
  <section><h2>Hakkımda</h2><div><p>Perakende sektöründe çok şubeli operasyonların finansal raporlama, stok yönetimi, ön muhasebe ve satış performans analizi süreçlerinde 4 yıllık deneyime sahibim. Kasa mutabakatı, çeyrek dönem yönetim raporları, ürün grubu bazlı performans analizi ve KPI/prim modeli tasarımını uçtan uca yürütüyorum.</p><p>Excel (Pivot, Power Query, VBA), SQL ve Mikro ERP ile manuel süreçleri otomatikleştiriyor; ERP verisini ETL süreçleriyle raporlanabilir hâle getiren web tabanlı paneller ve ERP entegrasyonlu saha uygulamaları geliştiriyorum. Hedefim, veriyi karar alınabilir içgörülere dönüştürme birikimimi kurumsal ölçekte iş analitiği ve raporlama alanında büyütmek.</p></div></section>
  <section><h2>Deneyim</h2><div>
    <div class="cv-item"><div class="cv-line"><h3>Raporlama ve Operasyon Analizi (Serbest)</h3><span>Şub. 2022 – Halen</span></div>
    <p class="cv-org">SOS Market Gıda Tic. Ltd. Şti. · 4–5 şubeli perakende işletmesine dışarıdan raporlama, ön muhasebe ve stok yönetimi hizmeti</p>
    <ul class="hl">{items(["<b>Finansal raporlama ve otomasyon:</b> Şubelerin günlük kasa mutabakatı, masraf takibi ve Mikro ERP'den otomatik veri çekimi için web tabanlı finans ve raporlama paneli geliştirmek; düzenli raporları otomatikleştirmek.","<b>Satış ve performans raporlaması:</b> Haftalık satış performans raporlarını otomatikleştirmek; gelir-gider kırılımı, önceki yıl karşılaştırması (YoY) ve ürün grubu bazında yüzde değişim içeren çeyrek dönem yönetim raporları hazırlamak.","<b>KPI ve prim modeli:</b> Geçmiş yıl verisi, büyüme beklentileri ve takvim etkilerine dayalı şube hedefleri ile satış personeli prim modeli kurgulamak; hedefleri ekiple müzakere ederek uygulamak, hakediş ve hedef projeksiyonunu otomatikleştirmek.","<b>Stok ve transfer yönetimi:</b> Excel VBA ve OneDrive ile şubeler arası transfer irsaliyesi sistemi kurarak veri tutarlılığını artırmak ve manuel iş yükünü azaltmak."])}</ul></div>
    <div class="cv-item"><div class="cv-line"><h3>Ürün Geliştirici</h3><span>2024 – Halen</span></div>
    <p class="cv-org">SOS Saha · Bağımsız ERP entegrasyon projesi · 2024'te işletme içi sayım aracı olarak başladı, 2026'da ürüne dönüştü</p>
    <ul class="hl">{items(["Mikro ERP kullanan perakendeciler için, satış sürerken stok sayımı yapılabilen Android uygulaması, Windows sunucu servisi ve yönetim panelini uçtan uca geliştirmek.","Satışın sürdüğü gerçek bir mağazada yaklaşık 1.300 satırlık canlı sayım yapmak ve sonuçları Mikro ERP'ye API üzerinden doğrulayarak aktarmak.","Çevrimdışı çalışma, otomatik yedekleme ve kurulum paketiyle ürünü saha kullanımına hazırlamak; geliştirmeyi görev tanımı, kod incelemesi ve test adımlarıyla yönetilen yapay zekâ kodlama ajanlarıyla yürütmek."])}</ul></div>
  </div></section>
  <section><h2>Proje</h2><div><div class="cv-item"><div class="cv-line"><h3><a href="finans.html">Finans ve Raporlama Paneli</a></h3><span>2025 · aktif kullanımda</span></div>
    <p>Şube Excel dosyalarından ve Mikro ERP API'sinden veri alarak (ETL) kasa, gider, personel hakedişi, kredi ve senet takibini tek yerde toplayan; haftalık finansal durum raporunu (varlık-borç dengesi, borç/varlık oranı, ciro ve gider) ve şube karşılaştırma raporlarını otomatik üreten şirket içi web uygulaması. ASP.NET Core 8, Entity Framework Core, MySQL, Hangfire; GitHub Actions ile otomatik yayın, yetkili uzaktan erişim.</p></div></div></section>
  <section><h2>Yetkinlikler</h2><div><dl class="facts cv-skills">
    <div><dt>Raporlama ve analiz</dt><dd>KPI ve yönetim raporlaması · Satış ve ürün grubu performans analizi · YoY ve dönemsel karşılaştırma · Hedef ve prim modeli tasarımı · Veri kalitesi ve mutabakat</dd></div>
    <div><dt>Araçlar</dt><dd>SQL · Excel (Pivot, Power Query, VBA) · Mikro ERP · ETL ve veri entegrasyonu</dd></div>
    <div><dt>Uygulama geliştirme</dt><dd>Yapay zekâ destekli .NET (ASP.NET Core) · Android</dd></div>
    <div><dt>Alan</dt><dd>Perakende · Stok ve transfer yönetimi · Ön muhasebe · Saha operasyonları</dd></div>
    <div><dt>Dil</dt><dd>İngilizce, ileri seviye (B2–C1)</dd></div>
  </dl></div></section>
  <section><h2>Eğitim</h2><div>
    <div class="cv-item"><div class="cv-line"><h3>Anadolu Üniversitesi Açıköğretim Fakültesi</h3><span>Eyl. 2025 – Halen</span></div><p class="cv-org">Yönetim Bilişim Sistemleri (Lisans, devam ediyor)</p></div>
    <div class="cv-item"><div class="cv-line"><h3>Bahçeşehir Üniversitesi</h3><span>Eyl. 2016 – Tem. 2022</span></div><p class="cv-org">Dijital Oyun Tasarımı (%100 İngilizce program)</p></div>
  </div></section>
  <div class="cv-bottom"><a class="btn solid" href="{CV}" download>PDF indir ↓</a></div>
</div>"""
page("ozgecmis.html", "Özgeçmiş · Ali Tuna Sönmez", "Ali Tuna Sönmez özgeçmiş.", "ozgecmis", cvb)

print("ok")
