"""Veritabanı şemasındaki kısıtların testleri.

Çalıştırma (proje klasöründe):  python -m unittest -v
Her test, bellekte (":memory:") boş bir veritabanı kurar; gerçek veritabanı dosyasına dokunmaz.
"""
import sqlite3
import unittest
from pathlib import Path

SEMA = Path(__file__).resolve().parent.parent / "schema.sql"


class VeritabaniTestleri(unittest.TestCase):

    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.executescript(SEMA.read_text(encoding="utf-8"))
        # Ortak örnek veri: 1 ders, 1 konu, 1 soru (2 şık, B doğru)
        self.db.execute("INSERT INTO dersler (ad) VALUES ('Veritabanı')")
        self.db.execute("INSERT INTO konular (ders_id, ad) VALUES (1, 'SQL')")
        self.db.execute("INSERT INTO sorular (konu_id, metin, zorluk) VALUES (1, 'Soru 1', 'kolay')")
        self.db.execute("INSERT INTO secenekler (soru_id, harf, metin, dogru_mu) VALUES (1, 'A', 'x', 0)")
        self.db.execute("INSERT INTO secenekler (soru_id, harf, metin, dogru_mu) VALUES (1, 'B', 'y', 1)")

    def tearDown(self):
        self.db.close()

    def test_01_tablolar_olusuyor(self):
        tablolar = {r[0] for r in self.db.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
        self.assertEqual(tablolar, {"dersler", "konular", "sorular", "secenekler",
                                    "sinavlar", "sinav_sorulari", "sinav_secenekleri"})

    def test_02_gecersiz_zorluk_reddedilir(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO sorular (konu_id, metin, zorluk) VALUES (1, 'x', 'çok zor')")

    def test_03_olmayan_konuya_soru_eklenemez(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO sorular (konu_id, metin, zorluk) VALUES (99, 'x', 'orta')")

    def test_04_ikinci_dogru_sik_reddedilir(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO secenekler (soru_id, harf, metin, dogru_mu) VALUES (1, 'C', 'z', 1)")

    def test_05_ayni_harf_tekrar_edilemez(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO secenekler (soru_id, harf, metin) VALUES (1, 'A', 'tekrar')")

    def test_06_soru_silinince_sikleri_de_silinir(self):
        self.db.execute("DELETE FROM sorular WHERE id = 1")
        sayi = self.db.execute("SELECT COUNT(*) FROM secenekler WHERE soru_id = 1").fetchone()[0]
        self.assertEqual(sayi, 0)

    def test_07_ayni_soru_ayni_sinava_iki_kez_eklenemez(self):
        self.db.execute("INSERT INTO sinavlar (baslik, ders_adi) VALUES ('Deneme', 'Veritabanı')")
        self.db.execute("""INSERT INTO sinav_sorulari (sinav_id, sira, kaynak_soru_id, metin, zorluk, konu_adi)
                           VALUES (1, 1, 1, 'Soru 1', 'kolay', 'SQL')""")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("""INSERT INTO sinav_sorulari (sinav_id, sira, kaynak_soru_id, metin, zorluk, konu_adi)
                               VALUES (1, 2, 1, 'Soru 1', 'kolay', 'SQL')""")

    def test_08_soru_silinince_gecmis_sinav_korunur(self):
        self.db.execute("INSERT INTO sinavlar (baslik, ders_adi) VALUES ('Deneme', 'Veritabanı')")
        self.db.execute("""INSERT INTO sinav_sorulari (sinav_id, sira, kaynak_soru_id, metin, zorluk, konu_adi)
                           VALUES (1, 1, 1, 'Soru 1', 'kolay', 'SQL')""")
        self.db.execute("DELETE FROM sorular WHERE id = 1")
        satir = self.db.execute("SELECT kaynak_soru_id, metin FROM sinav_sorulari WHERE sinav_id = 1").fetchone()
        self.assertEqual(satir, (None, "Soru 1"))   # bağlantı boşaldı, kopya duruyor

    def test_09_soru_duzenlenince_gecmis_sinav_degismez(self):
        self.db.execute("INSERT INTO sinavlar (baslik, ders_adi) VALUES ('Deneme', 'Veritabanı')")
        self.db.execute("""INSERT INTO sinav_sorulari (sinav_id, sira, kaynak_soru_id, metin, zorluk, konu_adi)
                           VALUES (1, 1, 1, 'Soru 1', 'kolay', 'SQL')""")
        self.db.execute("UPDATE sorular SET metin = 'Değişmiş soru' WHERE id = 1")
        metin = self.db.execute("SELECT metin FROM sinav_sorulari WHERE sinav_id = 1").fetchone()[0]
        self.assertEqual(metin, "Soru 1")

    def test_10_soru_iceren_konu_silinemez(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("DELETE FROM konular WHERE id = 1")


if __name__ == "__main__":
    unittest.main()
