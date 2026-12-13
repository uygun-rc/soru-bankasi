"""Test verisi yükleyici: 2 ders, 4 konu, 37 çoktan seçmeli soru.

DİKKAT: Veritabanını SIFIRLAR, mevcut tüm sorular ve sınavlar silinir.
Çalıştırma:  python ornek_veri.py
Bu sorular yalnızca sistemin işlevlerini sınamak için hazırlanmış TEST VERİSİDİR.
"""
import random
import sys

from app import app
from db import get_db, init_db

# Her soru: (zorluk, soru metni, [doğru şık, yanlış şık, yanlış şık, ...])
# Doğru şık listede hep ilk sıradadır; yüklenirken şıklar karıştırılır.
VERI = {
    "Veritabanı Yönetim Sistemleri": {
        "SQL Temelleri": [
            ("kolay", "Bir tablodan veri okumak için kullanılan SQL komutu hangisidir?",
             ["SELECT", "INSERT", "UPDATE", "DELETE"]),
            ("kolay", "Bir tabloya yeni satır eklemek için hangi SQL komutu kullanılır?",
             ["INSERT", "ALTER", "CREATE", "GRANT"]),
            ("kolay", "Sorgu sonucunu belirli bir sütuna göre sıralamak için hangi ifade kullanılır?",
             ["ORDER BY", "GROUP BY", "WHERE", "HAVING"]),
            ("kolay", "Tablodaki mevcut satırların değerlerini değiştirmek için hangi komut kullanılır?",
             ["UPDATE", "SELECT", "DROP", "INSERT"]),
            ("orta", "Gruplanmış satırları grup bazında filtrelemek için hangi ifade kullanılır?",
             ["HAVING", "WHERE", "ORDER BY", "LIMIT"]),
            ("orta", "İki tablodan yalnızca birleştirme koşulunu sağlayan satırları döndüren birleştirme türü hangisidir?",
             ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN"]),
            ("orta", "COUNT(*) fonksiyonu ne döndürür?",
             ["Satır sayısını", "Sütundaki değerlerin toplamını", "En büyük değeri", "Ortalama değeri"]),
            ("zor", "SELECT ad FROM ogrenci WHERE puan > (SELECT AVG(puan) FROM ogrenci) sorgusu ne döndürür?",
             ["Puanı ortalamanın üzerinde olan öğrencilerin adlarını", "Tüm öğrencilerin adlarını",
              "Yalnızca en yüksek puanlı öğrencinin adını", "Öğrencilerin ortalama puanını"]),
            ("zor", "Bir sütunda değeri NULL olan satırları bulmak için doğru koşul hangisidir?",
             ["WHERE sutun IS NULL", "WHERE sutun = NULL", "WHERE sutun == NULL", "WHERE NULL(sutun)"]),
            ("zor", "LEFT JOIN için aşağıdakilerden hangisi doğrudur?",
             ["Sol tablonun tüm satırları gelir; eşleşmeyenlerde sağ tablonun sütunları NULL olur",
              "Yalnızca iki tabloda eşleşen satırlar gelir",
              "Sağ tablonun tüm satırları gelir",
              "İki tablonun kartezyen çarpımı döner"]),
        ],
        "Veritabanı Tasarımı": [
            ("kolay", "Bir tablodaki her satırı benzersiz biçimde tanımlayan anahtar hangisidir?",
             ["Birincil anahtar", "Yabancı anahtar", "İndeks", "Varsayılan değer"]),
            ("kolay", "Başka bir tablonun birincil anahtarına başvuran sütuna ne ad verilir?",
             ["Yabancı anahtar", "Birincil anahtar", "Bileşik anahtar", "Görünüm"]),
            ("kolay", "Chen gösterimindeki ER diyagramında varlıklar hangi şekille gösterilir?",
             ["Dikdörtgen", "Elips", "Eşkenar dörtgen", "Daire"]),
            ("orta", "Birinci normal form (1NF) temel olarak neyi gerektirir?",
             ["Her sütunun atomik (bölünemez) değer içermesini", "Geçişli bağımlılık olmamasını",
              "Tablonun tek sütundan oluşmasını", "Her tabloda yabancı anahtar bulunmasını"]),
            ("orta", "Bir öğrencinin birden çok derse, bir dersin de birden çok öğrenciye sahip olabildiği ilişki türü hangisidir?",
             ["Çoka çok", "Bire bir", "Bire çok", "Tekli"]),
            ("orta", "İlişkisel modelde çoka çok ilişki genellikle nasıl uygulanır?",
             ["Ara (bağlantı) tablo ile", "İki tabloyu tek tabloda birleştirerek",
              "Birincil anahtarı silerek", "Yalnızca indeks ekleyerek"]),
            ("zor", "Üçüncü normal form (3NF) hangi bağımlılık türünü ortadan kaldırmayı amaçlar?",
             ["Geçişli bağımlılık", "Kısmi bağımlılık", "Çok değerli bağımlılık", "Birleştirme bağımlılığı"]),
            ("zor", "ON DELETE CASCADE tanımlı bir yabancı anahtarda üst (parent) kayıt silinince ne olur?",
             ["Bağlı alt kayıtlar da silinir", "Silme işlemi engellenir",
              "Alt kayıtlardaki yabancı anahtar NULL olur", "Hiçbir değişiklik olmaz"]),
        ],
    },
    "Bilgisayar Ağları": {
        "OSI ve TCP/IP": [
            ("kolay", "OSI referans modeli kaç katmandan oluşur?", ["7", "4", "5", "9"]),
            ("kolay", "Web sayfalarının aktarımında kullanılan uygulama katmanı protokolü hangisidir?",
             ["HTTP", "FTP", "SMTP", "SNMP"]),
            ("kolay", "Alan adlarını IP adreslerine çeviren sistem hangisidir?", ["DNS", "DHCP", "ARP", "NAT"]),
            ("orta", "TCP ile UDP arasındaki temel fark nedir?",
             ["TCP bağlantı yönelimli ve güvenilir iletim sağlar, UDP bağlantısızdır",
              "UDP, TCP'den daha güvenilir iletim sağlar",
              "TCP ağ katmanında, UDP taşıma katmanında çalışır",
              "UDP yalnızca e-posta iletiminde kullanılır"]),
            ("orta", "Yönlendiriciler (router) OSI modelinin hangi katmanında çalışır?",
             ["Ağ katmanı", "Fiziksel katman", "Veri bağlantı katmanı", "Uygulama katmanı"]),
            ("orta", "HTTPS varsayılan olarak hangi portu kullanır?", ["443", "21", "80", "25"]),
            ("orta", "Anahtarlar (switch) çerçeveleri hangi adrese göre iletir?",
             ["MAC adresi", "IP adresi", "Port numarası", "Alan adı"]),
            ("zor", "TCP bağlantısı kurulurken kullanılan üçlü el sıkışmanın doğru sırası hangisidir?",
             ["SYN, SYN-ACK, ACK", "ACK, SYN, FIN", "SYN, ACK, FIN", "SYN-ACK, SYN, ACK"]),
            ("zor", "Aynı yerel ağdaki bir cihazın IP adresi bilinip MAC adresi bilinmiyorsa hangi protokol kullanılır?",
             ["ARP", "DNS", "DHCP", "ICMP"]),
            ("zor", "TCP'de akış denetimi (flow control) hangi mekanizmayla sağlanır?",
             ["Kayan pencere (sliding window)", "Kontrol toplamı (checksum)", "TTL alanı", "Alt ağ maskesi"]),
        ],
        "IP Adresleme": [
            ("kolay", "Bir IPv4 adresi kaç bitten oluşur?", ["32", "16", "64", "128"]),
            ("kolay", "Bir IPv6 adresi kaç bitten oluşur?", ["128", "32", "64", "256"]),
            ("kolay", "127.0.0.1 adresi neyi ifade eder?",
             ["Geri döngü (localhost) adresini", "Varsayılan ağ geçidini", "Yayın (broadcast) adresini", "DNS sunucusunu"]),
            ("orta", "192.168.1.10 adresi hangi tür adrestir?",
             ["Özel (private) adres", "Genel (public) adres", "Çok noktaya yayın adresi", "Geri döngü adresi"]),
            ("orta", "/24 ön ekine karşılık gelen alt ağ maskesi hangisidir?",
             ["255.255.255.0", "255.0.0.0", "255.255.0.0", "255.255.255.255"]),
            ("orta", "NAT'ın (Network Address Translation) temel görevi nedir?",
             ["Özel IP adreslerini genel IP adresine çevirmek", "Alan adlarını çözümlemek",
              "E-posta iletmek", "Çerçevelerdeki hataları denetlemek"]),
            ("zor", "192.168.10.0/26 ağında ana bilgisayarlara atanabilecek adres sayısı kaçtır?",
             ["62", "64", "30", "126"]),
            ("zor", "10.0.0.0/8 adres bloğu hangi kapsamdadır?",
             ["Özel adres bloğu (RFC 1918)", "Genel adres bloğu", "Geri döngü bloğu", "Çok noktaya yayın bloğu"]),
            ("zor", "172.16.5.4/20 adresinin ait olduğu ağ adresi hangisidir?",
             ["172.16.0.0", "172.16.5.0", "172.16.4.0", "172.16.16.0"]),
        ],
    },
}

HARFLER = "ABCDE"


def yukle():
    rastgele = random.Random(2026)   # Sabit tohum: her çalıştırmada aynı şık sırası
    vt = get_db()
    init_db()
    soru_sayisi = 0
    for ders_adi, konular in VERI.items():
        ders_id = vt.execute("INSERT INTO dersler (ad) VALUES (?)", (ders_adi,)).lastrowid
        for konu_adi, sorular in konular.items():
            konu_id = vt.execute("INSERT INTO konular (ders_id, ad) VALUES (?, ?)",
                                 (ders_id, konu_adi)).lastrowid
            for zorluk, metin, siklar in sorular:
                dogru = siklar[0]
                karisik = siklar[:]
                rastgele.shuffle(karisik)
                soru_id = vt.execute("INSERT INTO sorular (konu_id, metin, zorluk) VALUES (?, ?, ?)",
                                     (konu_id, metin, zorluk)).lastrowid
                for harf, sik in zip(HARFLER, karisik):
                    vt.execute("INSERT INTO secenekler (soru_id, harf, metin, dogru_mu) VALUES (?, ?, ?, ?)",
                               (soru_id, harf, sik, 1 if sik == dogru else 0))
                soru_sayisi += 1
    vt.commit()
    return soru_sayisi


if __name__ == "__main__":
    cevap = input("Veritabanı sıfırlanacak ve test verisi yüklenecek. Devam edilsin mi? (e/h): ")
    if cevap.strip().lower() != "e":
        print("İptal edildi.")
        sys.exit(0)
    with app.app_context():
        sayi = yukle()
        vt = get_db()
        print(f"{sayi} test sorusu yüklendi.")
        for satir in vt.execute("""SELECT d.ad AS ders, s.zorluk, COUNT(*) AS adet
                                   FROM sorular s JOIN konular k ON k.id = s.konu_id
                                   JOIN dersler d ON d.id = k.ders_id
                                   GROUP BY d.ad, s.zorluk ORDER BY d.ad, s.zorluk"""):
            print(f"  {satir['ders']:32} {satir['zorluk']:6} {satir['adet']}")
