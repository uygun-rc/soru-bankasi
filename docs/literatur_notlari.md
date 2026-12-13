# Literatür Taraması – Kaynak Notları

Hazırlanma: 13.12.2026. Her kaynağın bağlantısı açılıp içeriği okunarak doğrulandı.
Bu dosya rapor metni DEĞİLDİR. Rapordaki paragraflar bu notlardan, kendi cümlelerimle yazılacak (format PDF'i, bölüm 3.1 ve 5).

Rapor yapısı (format PDF'i 3.2): her kaynak için ayrı paragraf -> kim, ne zaman, ne yapmış, hangi yöntem, sonuç, eksik.
Bölüm sonunda karşılaştırma tablosu + projemin bu eksiklerle ilişkisi paragrafı.

---

## K1. Tül ve Tuncer (2017) – Genetik algoritma ile test sayfası oluşturma

- Kim / nerede: Ufuk Tül, Adem Tuncer – Yalova Üniversitesi. Gazi Üniv. Fen Bilimleri Dergisi Part C, 5(4), 27–34.
- Bağlantı: https://dergipark.org.tr/tr/download/article-file/387010
- Ne yapmış: Soru bankasından, kullanıcının belirlediği ölçütlere uyan bir test sayfası seçmeyi bir optimizasyon problemi olarak ele almış ve genetik algoritmayla çözmüş. Web tabanlı bir arayüz de geliştirilmiş.
- Yöntem:
  - Her soruda zorluk, puan, bilgi puanı, seçilme sıklığı, cevaplama süresi gibi öznitelikler var.
  - Bir birey = bir test sayfası, bir gen = bir soru.
  - Bölüm bazlı çaprazlama ve mutasyonda aynı sorunun tekrar girmemesi kontrol ediliyor.
  - 2.455 soruluk bir veri seti kullanılmış.
- Sonuç: Geliştirilmiş algoritma, standart genetik algoritmaya göre daha düşük (daha iyi) uygunluk değerleri vermiş.
- Eksik:
  - Soru ekleme/düzenleme/silme (soru bankası yönetimi) ve sınav geçmişi ele alınmamış.
  - Kullanıcının ağırlıkları kendisinin seçmesi gerekiyor.
  - Gerçek kullanıcı testi yok.
- Projemle ilişkisi: Ben optimizasyon yerine zorluk seviyesine göre ayrı ayrı rastgele seçim yapıyorum. Daha basit ve açıklanabilir. Ama "tekrar eden soru olmamalı" kısıtı her iki çalışmada da ortak.

## K2. Naik, Sule, Jadhav ve Pandey (2014) – Rastgeleleştirme algoritmasıyla otomatik sınav kâğıdı

- Kim / nerede: International Journal of Engineering and Technical Research (IJETR), 2(12), Aralık 2014.
- Bağlantı: https://www.academia.edu/10336965/Automatic_Question_Paper_Generation_System_using_Randomization_Algorithm
- Ne yapmış: Kullanıcının ders, soru tipi ve zorluk belirleyerek otomatik sınav kâğıdı ürettiği bir sistem önermiş.
  Modüller: kullanıcı yönetimi, ders seçimi, zorluk belirleme, soru girişi, soru yönetimi, kâğıt oluşturma, kâğıt yönetimi.
- Yöntem: "Shuffling" (karıştırma) algoritması. N elemanlı bir dizi oluşturuluyor, üretilen her rastgele sayı dizide zaten var mı diye kontrol ediliyor, varsa yeni sayı üretiliyor. Böylece aynı soru iki kez seçilmiyor. Çıktı .doc dosyası.
- Sonuç: Prototipin tekrarsız sınav setleri ürettiği nitel olarak belirtilmiş. Bir kâğıdın yaklaşık 25 saniyede hazırlandığı söyleniyor ama sayısal değerlendirme yok.
- Eksik:
  - Ölçülmüş test sonucu yok.
  - Yetersiz soru durumunda ne olduğu incelediğim metinde anlatılmıyor.
- Projemle ilişkisi: Tekrar engelleme fikri aynı. Ben bunu Python'un random.sample fonksiyonu ve veritabanındaki UNIQUE kısıtıyla iki katmanda yapıyorum. Yetersiz soru durumunda açıklayıcı uyarı veriyorum.

## K3. Yavuz ve Erkan (2020) – Sınav hazırlama ve yönetimi uygulaması

- Kim / nerede: Ömer Çağrı Yavuz (KTÜ), Furkan Erkan. Bilişim Sistemleri ve Yönetim Araştırmaları Dergisi, 2(2), 10–15.
- Bağlantı: https://dergipark.org.tr/en/download/article-file/1462626
- Ne yapmış: Soru bankası oluşturma, sınav paketi ve kitapçık hazırlama, değerlendirme işlerini yapan bir masaüstü sistem.
- Yöntem / teknoloji:
  - C#, Microsoft Access veritabanı, Arduino ile parmak izi girişi.
  - Sorular eklenirken 5 zorluk seviyesinden biri seçiliyor. Aynı şıklar girilirse uyarı veriliyor. Silinen sorular yedek tabloya gidiyor.
  - Sınava soru yerleştirme elle yapılıyor. Kitapçık oluştururken soru ve şık sırası karıştırılıyor. Cevap anahtarı Excel'e aktarılabiliyor.
  - Web kamerasıyla optik okuma özelliği var.
- Sonuç: Ekleme, düzenleme, silme ve kitapçık oluşturma başarılı. Çok görselli sorularda yerleştirme sorunu yaşanmış.
- Eksik:
  - Soru seçimi otomatik değil.
  - Özel donanıma bağımlı.
  - Kullanıcı testi ve sayısal sonuç yok.
- Projemle ilişkisi: Benim sistemimde soru seçimi zorluk dağılımına göre otomatik. Donanım gerektirmiyor, tarayıcıdan çalışıyor.

## K4. Sungur ve ark. (2020) – Düzce Üniversitesi Tıp Fakültesi sınav bilişim sistemi

- Kim / nerede: Mehmet Ali Sungur, Mehmet Gamsızkan, Nuri Cenk Coşkun, Zerrin Gamsızkan, Sarfinaz Ataoğlu. Düzce Üniversitesi Bilim ve Teknoloji Dergisi, 8, 146–159. DOI: 10.29130/dubited.547172
- Bağlantı: https://dergipark.org.tr/en/download/article-file/941120
- Ne yapmış: Fakülte için kurum içinde bir sınav bilişim sistemi geliştirmiş ve öğretim üyelerinin memnuniyetini ölçmüş.
- Yöntem / teknoloji:
  - Visual Studio 2015, SQL Server 2008, tarayıcıdan erişim.
  - Soru bankası, sorunun hangi sınavda kullanıldığının kaydı, kitapçıklarda soru ve şıkların otomatik karıştırılması, otomatik cevap anahtarı, madde analizi.
  - Değerlendirme: Uygulama öncesi ve sonrası anket. 62 öğretim üyesi, yaklaşık 3 ay kullanım.
- Sonuç: Öğretim üyelerinin %77,4–%100'ü sistemin katkılarından memnun. En düşük puan, şekillerin çözünürlük kaybı olmadan yerleştirilmesi maddesinde.
- Eksik:
  - Tek kurum.
  - Yalnızca öz bildirime dayalı memnuniyet. Zaman kazancı nesnel olarak ölçülmemiş.
  - Ticari veritabanı lisansı gerektiren büyük bir altyapı.
- Projemle ilişkisi: "Sorunun hangi sınavda kullanıldığını kaydetme" fikri benim sinav_sorulari tablomla örtüşüyor. Benim sistemim ücretsiz ve açık kaynak araçlarla, tek bilgisayarda çalışıyor.

## K5. Moodle – Rastgele soru ve soru sürümleme (mevcut sistem)

- Kaynaklar (MoodleDocs, resmi dokümantasyon):
  - "Random question type" (Moodle 5.2): https://docs.moodle.org/502/en/Random_question_type
  - "Question banks" (Moodle 5.3): https://docs.moodle.org/503/en/mod/quiz/question
- Ne yapıyor:
  - Moodle'da "rastgele soru" ayrı bir soru tipi değil. Belirlenen bir kategoriden rastgele bir soru seçip sınava ekleme yöntemi. Böylece her öğrenci farklı sorular alabiliyor.
  - Rastgele sorular, filtreye uyan ve durumu "Ready" (hazır) olan en son sürümden seçiliyor.
  - Soru bankasında yapılan değişiklikler, sorunun kullanıldığı her yere yansıyor. Ancak öğretmen sınavda sorunun belirli bir sürümünü sabitlerse ("Always latest" yerine sürüm n), bankadaki değişiklikler o sınava yansımıyor.
- Güçlü yön: Olgun, yaygın kullanılan, sürüm takibi olan bir sistem.
- Eksik (benim projem açısından):
  - Tam bir öğrenme yönetim sistemi. Kurulumu ve yönetimi bir sunucu ve yönetici gerektiriyor.
  - Yalnızca kâğıt sınav hazırlamak isteyen bir öğretmen için ağır.
- Projemle ilişkisi: Moodle'ın sürüm sabitleme özelliği, benim "soru düzenlenince eski sınav değişmesin" sorunumun aynısını çözüyor. Ben sürümleme yerine, sınav oluşturulduğu anda sorunun kopyasını (anlık kopya / snapshot) saklıyorum. Daha basit ve aynı tutarlılığı sağlıyor.

## K6. TCExam (açık kaynak sınav yazılımı)

- Kim: Nicola Asuni, Tecnick.com LTD. GNU AGPL-3.0 lisanslı.
- Bağlantı: https://github.com/tecnickcom/tcexam
- Ne yapıyor:
  - Okullar, üniversiteler ve şirketler için bilgisayar tabanlı değerlendirme (CBA) sistemi. Ekranda veya kâğıt üzerinde sınav oluşturma, dağıtma ve yönetme.
  - Farklı kullanıcılar için soruları ve cevapları rastgele seçip sıralayarak benzersiz testler üretiyor.
  - Sonuçlar, raporlar ve optik okuma kâğıtları için PDF üretiyor.
- Teknoloji: PHP 8.2+, Apache; MySQL/MariaDB, PostgreSQL veya Oracle.
- Eksik (benim projem açısından): Kapsamlı ama kurulumu bir web sunucusu ve veritabanı sunucusu gerektiriyor. Küçük ölçekli tek kullanıcı için karmaşık.
- Projemle ilişkisi: Rastgele seçim fikri ortak. PDF çıktısı benim final aşamasına bıraktığım bir özellik.

---

## Teknik kaynaklar (3.2 Teknoloji seçimi bölümünde atıf için)

- Python random modülü: random.sample, popülasyondan TEKRARSIZ (yerine koymadan) k elemanlı liste döndürüyor. İstenen sayı popülasyondan büyükse ValueError veriyor. Modül güvenlik amaçlı kullanılmamalı (sınav seçimi için sorun değil).
  https://docs.python.org/3/library/random.html
- SQLite yabancı anahtar desteği: Yabancı anahtar kısıtları varsayılan olarak kapalı. Her bağlantıda PRAGMA foreign_keys = ON ile açılmalı. ON DELETE CASCADE (bağlı satırları da sil), SET NULL (bağlantıyı boşalt), RESTRICT (silmeyi engelle).
  https://www.sqlite.org/foreignkeys.html
- Flask resmi dokümantasyonu (3.1.x): Resmi eğitimde Flaskr adlı bir blog uygulaması geliştiriliyor. Flask belirli bir proje yapısı dayatmayan esnek bir çatı.
  https://flask.palletsprojects.com/en/stable/tutorial/

---

## Karşılaştırma tablosu (Tablo X) – iskelet

| Kaynak | Yöntem / teknoloji | Güçlü yön | Eksik |
|---|---|---|---|
| Tül ve Tuncer (2017) | Genetik algoritma, web arayüzü | Çok ölçütlü, optimize edilmiş seçim | Soru bankası yönetimi yok, ağırlık seçimi kullanıcıya kalmış |
| Naik ve ark. (2014) | Karıştırma (shuffling) algoritması | Tekrarsız soru seçimi, zorluk belirleme | Ölçülmüş sonuç yok, yetersiz soru durumu anlatılmıyor |
| Yavuz ve Erkan (2020) | C#, MS Access, Arduino | Kitapçık, cevap anahtarı, yedekli silme | Soru seçimi elle, donanıma bağımlı |
| Sungur ve ark. (2020) | .NET, SQL Server, web | Kurumda kullanılmış, kullanıcı memnuniyeti ölçülmüş | Tek kurum, öz bildirim, ağır altyapı |
| Moodle (MoodleDocs) | PHP, LMS, kategori + sürümleme | Olgun, sürüm sabitleme ile tutarlılık | Tam LMS, sunucu ve yönetim gerektirir |
| TCExam | PHP, MySQL/PostgreSQL | Açık kaynak, rastgele benzersiz test, PDF | Sunucu kurulumu gerektirir, küçük kullanım için karmaşık |

## "Projemin bu eksiklerle ilişkisi" paragrafı için noktalar

- İncelenen sistemlerin çoğu kurum ölçeğinde. Sunucu, ticari veritabanı veya özel donanım gerektiriyor. Benim projem tek bilgisayarda, ücretsiz araçlarla çalışıyor.
- Optimizasyon tabanlı çalışmalar (K1) etkili ama karmaşık. Ben zorluk seviyesine göre ayrı rastgele seçim kullanıyorum.
- Tekrar engelleme ortak bir gereksinim (K1, K2, K6). Bende iki katmanlı: algoritma + veritabanı kısıtı.
- Yetersiz soru durumunda kullanıcıya açıklayıcı uyarı, incelediğim kaynaklarda öne çıkan bir özellik değil.
- Geçmiş sınavın, soru sonradan düzenlense bile değişmemesi Moodle'da sürüm sabitleme ile çözülmüş. Ben anlık kopya (snapshot) yöntemini seçtim.
