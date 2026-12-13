"""sinav_olusturucu.sorulari_sec fonksiyonunun testleri.

Çalıştırma (proje klasöründe):  python -m unittest discover -s tests -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sinav_olusturucu import YetersizSoruHatasi, sorulari_sec  # noqa: E402

ADAYLAR = {
    "kolay": [1, 2, 3, 4, 5, 6],
    "orta": [10, 11, 12, 13],
    "zor": [20, 21, 22],
}


class SinavOlusturucuTestleri(unittest.TestCase):

    def test_01_istenen_sayida_soru_secilir(self):
        secilen = sorulari_sec(ADAYLAR, {"kolay": 3, "orta": 2, "zor": 1})
        self.assertEqual(len(secilen), 6)

    def test_02_zorluk_dagilimi_dogru(self):
        secilen = sorulari_sec(ADAYLAR, {"kolay": 3, "orta": 2, "zor": 1})
        self.assertEqual(sum(1 for s in secilen if s in ADAYLAR["kolay"]), 3)
        self.assertEqual(sum(1 for s in secilen if s in ADAYLAR["orta"]), 2)
        self.assertEqual(sum(1 for s in secilen if s in ADAYLAR["zor"]), 1)

    def test_03_ayni_soru_tekrar_etmez_1000_deneme(self):
        for _ in range(1000):
            secilen = sorulari_sec(ADAYLAR, {"kolay": 6, "orta": 4, "zor": 3})
            self.assertEqual(len(secilen), len(set(secilen)))

    def test_04_tum_havuz_istenirse_hepsi_gelir(self):
        secilen = sorulari_sec(ADAYLAR, {"kolay": 6, "orta": 4, "zor": 3})
        self.assertEqual(sorted(secilen), sorted(ADAYLAR["kolay"] + ADAYLAR["orta"] + ADAYLAR["zor"]))

    def test_05_yetersiz_soruda_hata_ve_ayrinti(self):
        with self.assertRaises(YetersizSoruHatasi) as baglam:
            sorulari_sec(ADAYLAR, {"kolay": 2, "orta": 1, "zor": 5})
        self.assertEqual(baglam.exception.eksikler, [("zor", 5, 3)])

    def test_06_birden_fazla_eksik_hepsi_raporlanir(self):
        with self.assertRaises(YetersizSoruHatasi) as baglam:
            sorulari_sec(ADAYLAR, {"kolay": 7, "orta": 1, "zor": 4})
        self.assertEqual(baglam.exception.eksikler, [("kolay", 7, 6), ("zor", 4, 3)])

    def test_07_hic_soru_istenmezse_hata(self):
        with self.assertRaises(ValueError):
            sorulari_sec(ADAYLAR, {"kolay": 0, "orta": 0, "zor": 0})

    def test_08_negatif_sayi_hata(self):
        with self.assertRaises(ValueError):
            sorulari_sec(ADAYLAR, {"kolay": -1, "orta": 2, "zor": 0})

    def test_09_eksik_zorluk_anahtari_sifir_sayilir(self):
        secilen = sorulari_sec(ADAYLAR, {"orta": 2})
        self.assertEqual(len(secilen), 2)
        self.assertTrue(all(s in ADAYLAR["orta"] for s in secilen))

    def test_10_aday_listeleri_degistirilmez(self):
        kopya = {z: list(l) for z, l in ADAYLAR.items()}
        sorulari_sec(ADAYLAR, {"kolay": 3, "orta": 2, "zor": 1})
        self.assertEqual(ADAYLAR, kopya)

    def test_11_sira_karistirilir(self):
        # Kolay sorular her zaman başta gelmemeli. 50 denemede en az bir kez farklı sıra beklenir.
        farkli = False
        for _ in range(50):
            secilen = sorulari_sec(ADAYLAR, {"kolay": 3, "orta": 3, "zor": 3})
            if any(s not in ADAYLAR["kolay"] for s in secilen[:3]):
                farkli = True
                break
        self.assertTrue(farkli)


if __name__ == "__main__":
    unittest.main()
