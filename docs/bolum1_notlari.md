# Bölüm 1 – Araştırma Konusu ve Amacı: Notlar

Bu dosya rapor metni değildir. Paragraflar bu notlardan kendi cümlelerimle yazılacak.
Hedef uzunluk: en az 1 sayfa (format PDF'i 3.2).
Uyarı: Gerçek bir ölçüm veya anket yapmadığım için bu bölümde YÜZDE / SAYI uydurmayacağım.
Sayısal bir bilgi gerekiyorsa literatürden atıfla verilir (ör. Sungur ve ark., 2020).

## 1.1 Problemin tanımı (kim, hangi sorun, şu an nasıl çözülüyor)

- Kim: Sınav hazırlayan öğretmenler, öğretim elemanları, kurs eğitmenleri.
- Sorun:
  - Sorular çoğu zaman dağınık Word dosyalarında, eski sınav kâğıtlarında tutuluyor. Ders, konu ve zorluğa göre aramak zor.
  - Her sınavda sorular elle seçiliyor, kopyala-yapıştır ile kâğıda diziliyor. Bu zaman alıyor.
  - Elle seçimde aynı soru aynı sınava yanlışlıkla iki kez girebiliyor.
  - Kolay, orta ve zor soruların dengesi göz kararı kuruluyor.
  - Cevap anahtarı ayrıca hazırlanıyor. Soru sonradan değiştirilirse eski sınavın anahtarıyla tutarsızlık çıkabiliyor.
- Mevcut çözümler:
  - Elle hazırlama (Word): ücretsiz ama yavaş ve hataya açık.
  - Moodle, TCExam gibi büyük sistemler: güçlü ama sunucu kurulumu ve yönetimi gerektiriyor (bkz. K5, K6).
  - Kurumlara özel sistemler: ticari veritabanı veya özel donanım gerekiyor (bkz. K3, K4).
- Literatür bağlantısı: Sınav hazırlamanın öğretim elemanları için zaman alan bir iş olduğu K3 ve K4'te de vurgulanıyor.

## 1.2 Önemi (sorun çözülürse ne kazanılır)

- Soruların tek bir yerde, ders/konu/zorluk bilgisiyle saklanması ve tekrar kullanılabilmesi.
- Sınav hazırlama süresinin kısalması (Not: ölçmediğim için sayı vermeyeceğim. Final testlerinde ölçebilirim.)
- Aynı sorunun aynı sınavda tekrar etmemesinin sistemce garanti edilmesi.
- Zorluk dağılımının kullanıcının belirlediği sayılara göre kurulması.
- Cevap anahtarının otomatik ve sınavla tutarlı üretilmesi. Eski sınavların, sorular sonradan düzenlense bile değişmemesi.
- Ücretsiz, açık kaynak araçlarla ve tek bilgisayarda çalışması, yani kurulum ve lisans maliyeti olmaması.

## 1.3 Amaç (tek cümle + 3–5 alt hedef)

- Ana amaç (taslak fikir, kendi cümlemle yazılacak): Soruları ders, konu ve zorluğa göre saklayan ve belirlenen ölçütlere göre tekrarsız rastgele sınav ile cevap anahtarı üreten, yerel bilgisayarda çalışan web tabanlı bir uygulama geliştirmek.
- Alt hedefler:
  1. Çoktan seçmeli soruların eklenebildiği, listelenebildiği, düzenlenebildiği ve silinebildiği bir soru bankası oluşturmak.
  2. Soruları ders, konu ve zorluk seviyesine göre sınıflandırmak.
  3. Toplam soru sayısı ve zorluk dağılımına göre, aynı soruyu tekrar etmeden rastgele sınav oluşturmak. Yeterli soru yoksa kullanıcıyı açıkça uyarmak.
  4. Sınav önizlemesi ve cevap anahtarı üretmek.
  5. Oluşturulan sınavların içeriğini, bankadaki sorular sonradan değişse bile korumak.

## 1.4 Kapsam

- Ara raporda yapılacaklar (ilk sürüm): ana sayfa; ders ve konu ekleme; soru ekleme, listeleme, düzenleme ve silme; zorluk seviyesi (kolay/orta/zor); A–E şıklı çoktan seçmeli soru; rastgele sınav oluşturma; yetersiz soru uyarısı; sınav önizleme; cevap anahtarı.
- Final için planlananlar: gelişmiş filtreleme, sınav geçmişi sayfası, PDF çıktısı, ayrı cevap anahtarı çıktısı, istatistikler, gerekirse kullanıcı yönetimi, test ve iyileştirmeler.
- Bilinçli olarak dışarıda bırakılanlar:
  - Öğrencilerin çevrim içi sınava girmesi ve otomatik puanlama (bu bir sınav HAZIRLAMA aracı).
  - Açık uçlu, eşleştirme gibi diğer soru tipleri.
  - Görsel/resimli sorular.
  - İnternet üzerinden çok kullanıcılı yayın (sunucuya kurulum).
  - Mobil uygulama.
  - Madde analizi gibi istatistiksel ölçme yöntemleri.
