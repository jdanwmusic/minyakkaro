# Ganti DOMAIN setelah beli domain, lalu jalankan: python3 build.py
DOMAIN="https://DOMAINKAMU.com"
WA="https://wa.me/6287748514337?text=Halo%20Kak%20Junaidi%2C%20saya%20mau%20pesan%20Minyak%20Karo"
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;700&family=Young+Serif&display=swap" rel="stylesheet">'
def head(t,d,path,css):
    return f'<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{DOMAIN}{path}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:locale" content="id_ID">{FONTS}<link rel="stylesheet" href="{css}"></head><body>'
def top(p):
    return f'<header><div class="wrap"><a class="logo" href="{p}">Minyak Karo by JW</a><nav><a href="{p}#produk">Produk</a><a href="{p}#bahan">Bahan</a><a href="{p}blog/">Artikel</a></nav></div></header>'
def foot(p):
    return f'<footer><div class="wrap">Minyak Karo Premium Herbal Oil by JW. Racikan herbal tradisional Karo. Pemesanan lewat <a href="{WA}">WhatsApp 0877 4851 4337</a>. Produk ini bukan obat; hasil dapat berbeda pada tiap orang.</div></footer></body></html>'

posts=[
("manfaat-minyak-karo","Manfaat Minyak Karo untuk Relaksasi dan Menyegarkan Tubuh","Apa saja manfaat minyak karo? Ini penjelasan sederhana tentang minyak oles herbal tradisional Karo untuk pijat dan relaksasi.",
"""<p>Minyak karo adalah minyak oles tradisional dari Tanah Karo, Sumatera Utara. Dasarnya minyak kelapa yang dicampur rempah-rempah, lalu dipakai untuk pijat dan aromaterapi di rumah.</p>
<h2>Membantu relaksasi</h2><p>Aroma hangat dari serai, pandan, jahe, dan cengkeh membuat suasana pijat jadi lebih tenang. Banyak orang memakainya setelah seharian beraktivitas atau sebelum tidur.</p>
<h2>Menyegarkan tubuh</h2><p>Pijatan ringan dengan minyak hangat membuat badan terasa lebih segar dan nyaman, terutama di bagian punggung, bahu, dan kaki.</p>
<h2>Kenapa pakai minyak kelapa?</h2><p>Minyak kelapa dipakai turun-temurun sebagai pembawa rempah. Teksturnya licin sehingga enak untuk dipijatkan, dan aroma rempah menempel dengan baik.</p>
<p>Bahan-bahan lengkapnya bisa dilihat di <a href="/blog/bahan-minyak-karo/">artikel bahan minyak karo</a>, dan caranya ada di <a href="/blog/cara-pakai-minyak-karo/">cara pakai minyak karo</a>.</p>"""),
("cara-pakai-minyak-karo","Cara Pakai Minyak Karo yang Benar untuk Pijat","Panduan singkat cara memakai minyak karo: kapan dipakai, berapa banyak, dan hal yang perlu diperhatikan sebelum dioles.",
"""<p>Minyak karo dipakai di luar tubuh saja (dioles). Jangan diminum.</p>
<h2>Langkah memakai</h2><ol><li>Kocok botol pelan-pelan agar rempah dan minyak tercampur.</li><li>Tuang secukupnya ke telapak tangan, lalu hangatkan dengan menggosok kedua tangan.</li><li>Oleskan ke bagian tubuh yang ingin dipijat, seperti punggung, bahu, atau kaki.</li><li>Pijat pelan dengan gerakan melingkar selama beberapa menit.</li></ol>
<h2>Waktu yang enak</h2><p>Setelah mandi air hangat atau menjelang tidur, saat tubuh sedang santai.</p>
<div class="note"><strong>Perhatian:</strong> coba dulu di sedikit kulit (lengan bagian dalam) untuk memastikan tidak ada reaksi. Jauhkan dari mata dan luka terbuka. Untuk bayi, anak, ibu hamil, atau yang punya kondisi kesehatan tertentu, tanyakan ke dokter sebelum memakai.</div>
<p>Ingin tahu manfaatnya? Baca <a href="/blog/manfaat-minyak-karo/">manfaat minyak karo</a>.</p>"""),
("bahan-minyak-karo","Bahan-Bahan Minyak Karo: Minyak Kelapa dan Rempah Pilihan","Daftar bahan Minyak Karo Premium Herbal Oil by JW: minyak kelapa, jahe, serai, pandan, kayu manis, cengkeh, dan rempah lainnya.",
"""<p>Minyak Karo by JW dibuat dari minyak kelapa yang diracik dengan rempah, daun, dan akar. Inilah bahan-bahannya.</p>
<h2>Basis</h2><p>Minyak kelapa.</p>
<h2>Rimpang dan akar</h2><p>Jahe merah, jahe biasa, jahe emprit, kunyit putih, akar wangi, dan akar angin.</p>
<h2>Daun dan buah</h2><p>Serai wangi, pandan wangi, daun sirih, lemon, buah pinang, dan jeruk purut.</p>
<h2>Rempah</h2><p>Pala, cengkeh, kayu manis, bunga lawang, lada hitam, kapulaga, dan kayu secang.</p>
<p>Perpaduan ini menghasilkan aroma hangat yang menenangkan. Lihat juga <a href="/blog/manfaat-minyak-karo/">manfaat minyak karo</a>.</p>"""),
]
import json
open("index.html","w").write(head("Minyak Karo Premium Herbal Oil by JW | Racikan Herbal Tradisional Karo","Minyak karo herbal buatan sendiri dari minyak kelapa dan rempah alami. Membantu relaksasi dan menyegarkan tubuh. Tersedia 100 ml (biasa dan spray) dan 400 ml.","/","css/style.css")
+'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Product","name":"Minyak Karo Premium Herbal Oil by JW","description":"Minyak oles herbal tradisional Karo dari minyak kelapa dan rempah alami.","brand":{"@type":"Brand","name":"JW"},"image":DOMAIN+"/images/hero.webp"})+'</script>'
+top("/")+f'''<main><div class="hero"><div class="wrap"><div><h1>Minyak Karo, racikan herbal dari Tanah Karo</h1><p>Minyak kelapa yang dicampur jahe, serai, pandan, dan rempah pilihan. Aromanya hangat dan menenangkan, membantu relaksasi dan menyegarkan tubuh.</p><a class="btn" href="{WA}">Pesan lewat WhatsApp</a></div><div class="ph"><img src="/images/hero.webp" alt="Botol Minyak Karo Premium Herbal Oil by JW" width="640" height="800" onerror="this.remove()"></div></div></div>
<section id="produk"><div class="wrap"><h2>Pilih ukuran dan varian</h2><div class="grid"><div class="prod"><div class="ph"><img src="/images/produk-100ml.webp" alt="Minyak Karo 100 ml tutup flip" width="500" height="500" loading="lazy" onerror="this.remove()"></div><h3>100 ml</h3><p>Tutup flip-top biasa. Pas untuk dibawa bepergian atau dicoba pertama kali.</p><a href="{WA}&amp;varian=100ml">Pesan 100 ml</a></div><div class="prod"><div class="ph"><img src="/images/produk-100ml-spray.webp" alt="Minyak Karo 100 ml spray" width="500" height="500" loading="lazy" onerror="this.remove()"></div><h3>100 ml Spray</h3><p>Pakai semprotan, praktis untuk area yang luas atau yang sulit dijangkau.</p><a href="{WA}&amp;varian=100ml-spray">Pesan 100 ml Spray</a></div><div class="prod"><div class="ph"><img src="/images/produk-400ml.webp" alt="Minyak Karo 400 ml botol pump" width="500" height="500" loading="lazy" onerror="this.remove()"></div><h3>400 ml</h3><p>Botol pump ukuran hemat untuk keluarga atau pemakaian rutin.</p><a href="{WA}&amp;varian=400ml">Pesan 400 ml</a></div></div></div></section>
<section id="bahan" class="alt"><div class="wrap"><h2>Dibuat dari bahan alami</h2><p>Basisnya minyak kelapa, lalu diracik dengan:</p><ul class="tags"><li>Jahe merah</li><li>Jahe emprit</li><li>Kunyit putih</li><li>Serai wangi</li><li>Pandan wangi</li><li>Daun sirih</li><li>Lemon</li><li>Buah pinang</li><li>Pala</li><li>Cengkeh</li><li>Kayu manis</li><li>Bunga lawang</li><li>Lada hitam</li><li>Kapulaga</li><li>Kayu secang</li><li>Akar wangi</li></ul><p><a href="/blog/bahan-minyak-karo/">Baca penjelasan bahannya</a></p></div></section>
<section><div class="wrap"><h2>Artikel tentang minyak karo</h2><div class="posts">'''+"".join(f'<a href="/blog/{s}/"><strong>{t}</strong><span>{d}</span></a>' for s,t,d,_ in posts)+f'''</div></div></section>
<section class="cta"><div class="wrap"><h2>Mau pesan atau tanya dulu?</h2><p>Chat langsung dengan Junaidi lewat WhatsApp.</p><a class="btn" href="{WA}">Chat WhatsApp</a></div></section></main>'''+foot("/"))
import os
os.makedirs("blog",exist_ok=True)
open("blog/index.html","w").write(head("Artikel Minyak Karo | Minyak Karo by JW","Kumpulan artikel tentang manfaat, cara pakai, dan bahan minyak karo.","/blog/","/css/style.css")+top("/")+'<main><section><div class="wrap"><h1>Artikel</h1><div class="posts">'+"".join(f'<a href="/blog/{s}/"><strong>{t}</strong><span>{d}</span></a>' for s,t,d,_ in posts)+'</div></div></section></main>'+foot("/"))
for s,t,d,b in posts:
    os.makedirs(f"blog/{s}",exist_ok=True)
    open(f"blog/{s}/index.html","w").write(head(t+" | Minyak Karo by JW",d,f"/blog/{s}/","/css/style.css")+top("/")+f'<main><article class="wrap"><h1>{t}</h1>{b}<p><a class="btn" href="{WA}">Pesan Minyak Karo</a></p></article></main>'+foot("/"))
open("404.html","w").write(head("Halaman tidak ditemukan","Halaman tidak ditemukan.","/404.html","/css/style.css")+top("/")+'<main class="wrap"><section><h1>Halaman tidak ditemukan</h1><p><a href="/">Kembali ke beranda</a></p></section></main>'+foot("/"))
urls=["/","/blog/"]+[f"/blog/{s}/" for s,*_ in posts]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{DOMAIN}{u}</loc></url>" for u in urls)+"</urlset>")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
