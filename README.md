# Küresel Video Oyunu Satış Trendleri Analizi (vgsales.csv)

Bu proje, 16.000'den fazla video oyununun satış verilerini içeren `vgsales.csv` dosyasını analiz ederek küresel oyun pazarındaki trendleri anlamayı amaçlamaktadır.

Analiz, `vgsales_analysis.py` script'i içerisinde Python, Pandas, Matplotlib ve Seaborn kütüphaneleri kullanılarak yapılmıştır.

## 📈 Analiz Bulguları ve Görseller

Projede aşağıdaki temel sorulara yanıt aranmıştır:

### 1. Hangi Oyun Platformu Tarihsel Olarak En Çok Satışı Yapmış?

Analiz, "PlayStation" ailesi (PS, PS2, PS3, PS4, PSP vb.) ve "Nintendo" ailesinin (Wii, DS, GB, NES vb.) pazarı neredeyse eşit bir şekilde domine ettiğini göstermektedir. Bu iki dev, toplam satışların yaklaşık %80'ini oluşturmaktadır.

![Platform Satış Dağılımı](platform_sales_piechart.png)

### 2. Hangi Oyun Türleri En Popüler?

"Action" (Aksiyon), "Sports" (Spor) ve "Shooter" (Nişancı) türleri, pazarın en popüler ve en çok satan türleridir. "Role-Playing" (RPG) dördüncü sırada yer alırken, "Strategy" (Strateji) daha niş bir kategoridedir.

![Türlere Göre Satış Dağılımı](genre_sales_piechart.png)

### 3. Kuzey Amerika (NA) ile Avrupa (EU) Satışları Arasında Güçlü Bir İlişki Var mı?

**Evet, güçlü bir ilişki var.**

İki bölge arasındaki Pearson korelasyon katsayısı **~0.77** olarak hesaplanmıştır. Bu, bir oyunun Kuzey Amerika'da popüler olmasının, Avrupa'da da popüler olma eğiliminde olduğunu (ve tersini) gösteren güçlü bir pozitif ilişkidir.

Aşağıdaki ısı haritası, `NA_Sales` ve `EU_Sales` arasındaki (0.77) güçlü ilişkiyi diğer bölgelerle kıyaslamalı olarak göstermektedir.

![Bölgesel Satış Korelasyon Isı Haritası](sales_correlation_heatmap.png)

Aşağıdaki dağılım grafiği, 2000 oyundan oluşan bir örneklemde bu güçlü pozitif ilişkiyi (sol alttan sağ üste doğru net trend) görsel olarak doğrulamaktadır.

![NA vs EU Satışları Dağılım Grafiği](na_eu_scatterplot.png)

## 🛠️ Kullanılan Teknolojiler

* Python
* Pandas (Veri temizleme, gruplama ve manipülasyon)
* Matplotlib & Seaborn (Veri görselleştirme: Pasta grafikler, ısı haritası, dağılım grafiği)
