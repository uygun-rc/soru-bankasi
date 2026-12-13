# Bölüm 3.1 – Gereksinimler ve 3.2 – Teknoloji Seçimi: Notlar

Gereksinim tabloları rapora tablo olarak girebilir (Tablo X, Tablo Y). Açıklama cümleleri kendi cümlelerimle yazılacak.

## İşlevsel gereksinimler (İG)

| Kod | Gereksinim | İlk sürüm |
|---|---|---|
| İG-01 | Kullanıcı ders ekleyebilmeli ve dersleri listeleyebilmeli. | Evet |
| İG-02 | Kullanıcı bir derse bağlı konu ekleyebilmeli. | Evet |
| İG-03 | Kullanıcı soru ekleyebilmeli: ders/konu, zorluk (kolay/orta/zor), soru metni, A–E şıkları (en az 2 dolu), tam olarak 1 doğru şık. | Evet |
| İG-04 | Sistem eksik veya hatalı soru girişini (boş metin, doğru şık yok veya birden fazla) kaydetmeden önce uyarmalı. | Evet |
| İG-05 | Kullanıcı soruları listeleyebilmeli ve ders/konu/zorluğa göre filtreleyebilmeli. | Evet (basit filtre) |
| İG-06 | Kullanıcı bir soruyu düzenleyebilmeli. | Evet |
| İG-07 | Kullanıcı bir soruyu onay vererek silebilmeli. | Evet |
| İG-08 | Kullanıcı sınav başlığı, ders ve isteğe bağlı konular seçip kolay/orta/zor soru sayılarını girebilmeli. Toplam otomatik hesaplanmalı. | Evet |
| İG-09 | Sistem her zorluk seviyesinden istenen sayıda soruyu rastgele seçmeli. Aynı soru aynı sınavda birden fazla yer almamalı. | Evet |
| İG-10 | Uygun soru sayısı yetersizse sistem sınavı oluşturmamalı. Hangi seviyede kaç soru istendiğini ve kaç tane bulunduğunu gösteren bir uyarı vermeli. | Evet |
| İG-11 | Sistem oluşturulan sınavı soru ve şıklarıyla önizleme olarak göstermeli. | Evet |
| İG-12 | Sistem sınavın cevap anahtarını (soru no – doğru şık) göstermeli. | Evet |
| İG-13 | Oluşturulan sınavın içeriği, bankadaki sorular sonradan düzenlense veya silinse bile değişmemeli. | Evet |
| İG-14 | Ana sayfada bankadaki toplam soru sayısı ve zorluk dağılımı görünmeli. | Evet |
| İG-15 | Geçmiş sınavları listeleme. | Final |
| İG-16 | Sınav ve cevap anahtarının PDF çıktısı. | Final |
| İG-17 | İstatistikler. | Final |

## İşlevsel olmayan gereksinimler (İOG)

| Kod | Tür | Gereksinim |
|---|---|---|
| İOG-01 | Kullanılabilirlik | Arayüz tamamen Türkçe ve sade olmalı. Hata mesajları kullanıcının anlayacağı dilde olmalı. |
| İOG-02 | Taşınabilirlik | Güncel masaüstü tarayıcılarda (Chrome, Edge, Firefox) çalışmalı. |
| İOG-03 | Kurulum | Yalnızca Python ve requirements.txt'teki paketlerle, internet bağlantısı olmadan yerel bilgisayarda çalışmalı. |
| İOG-04 | Veri kalıcılığı | Veriler SQLite dosyasında kalıcı saklanmalı. Uygulama kapatılıp açıldığında kaybolmamalı. |
| İOG-05 | Veri bütünlüğü | Yabancı anahtar, CHECK ve UNIQUE kısıtları veritabanı düzeyinde uygulanmalı. |
| İOG-06 | Maliyet | Yalnızca ücretsiz ve açık kaynak yazılımlar kullanılmalı. |
| İOG-07 | Bakım kolaylığı | Kod modüllere ayrılmalı (route'lar, veritabanı erişimi, sınav algoritması) ve sürüm kontrolüyle (Git/GitHub) yönetilmeli. |
| İOG-08 | Performans | Sınav oluşturma kullanıcıya anlık görünmeli. (Ölçüm finalde yapılacak, şimdi sayı yazılmayacak.) |
| İOG-09 | Güvenlik (sınırlı) | İlk sürüm tek kullanıcılı ve yerel. SQL sorgularında parametreli sorgu kullanılarak SQL enjeksiyonu önlenmeli. Kimlik doğrulama finalde değerlendirilecek. |

## Use Case diyagramı için

- Aktör: Öğretmen (Kullanıcı). İlk sürümde tek aktör var.
- Kullanım senaryoları: Ders ekle, Konu ekle, Soru ekle, Soruları listele/filtrele, Soru düzenle, Soru sil, Sınav oluştur, Sınavı önizle, Cevap anahtarını görüntüle.
- İlişkiler:
  - "Sınav oluştur" <<include>> "Soru yeterliliğini kontrol et"
  - "Soru ekle" <<include>> "Girişi doğrula"
  - "Sınav oluştur" sonrasında "Sınavı önizle" ve "Cevap anahtarını görüntüle".

## 3.2 Teknoloji seçimi – gerekçe noktaları

- Python + Flask:
  - Tek dil, tek sunucu. Sayfalar sunucuda Jinja2 şablonlarıyla üretiliyor.
  - Flask belirli bir proje yapısı dayatmıyor, küçük projeye uygun (Pallets, t.y.).
- SQLite:
  - Sunucu gerektirmeyen, tek dosyada çalışan veritabanı. Python'un standart kütüphanesinde sqlite3 modülü var.
  - Yabancı anahtarlar varsayılan olarak kapalı, her bağlantıda PRAGMA foreign_keys = ON ile açılıyor (SQLite, t.y.).
- ORM yerine düz SQL: Sorgular raporda ve kodda birebir aynı. Açıklanabilirlik için.
- random.sample: Tekrarsız örnekleme yapıyor, istenen sayı fazlaysa hata veriyor (Python Software Foundation, t.y.).
- HTML/CSS/JavaScript: Arayüz ve küçük etkileşimler (toplamın otomatik hesaplanması, silme onayı).
- Git + GitHub: Sürüm kontrolü ve geliştirme sürecinin kanıtı.
- Değerlendirilen alternatifler:
  - React + Vite: iki ayrı proje ve API gerekir, süre için ağır.
  - PHP + XAMPP: uygun ama ek sunucu paketi kurulumu gerekir.
  - Django: güçlü ama hazır yapısı fazla, açıklaması zor.
