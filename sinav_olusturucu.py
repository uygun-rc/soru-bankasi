import random

ZORLUKLAR = ("kolay", "orta", "zor")


class YetersizSoruHatasi(Exception):
    """İstenen zorluk dağılımı için yeterli soru bulunmadığında oluşur."""

    def __init__(self, eksikler):
        self.eksikler = eksikler

        ayrintilar = ", ".join(
            f"{zorluk}: {istenen} istendi, {mevcut} mevcut"
            for zorluk, istenen, mevcut in eksikler
        )
        super().__init__(f"Yeterli soru bulunamadı ({ayrintilar}).")


def sorulari_sec(adaylar, istenen):
    """
    Zorluk seviyelerine göre aday soru kimliklerinden rastgele seçim yapar.

    Args:
        adaylar: Zorluk seviyelerini soru kimliği listelerine eşleyen sözlük.
        istenen: Zorluk seviyelerini seçilecek soru sayılarına eşleyen sözlük.

    Returns:
        Seçilen soru kimliklerinin karıştırılmış listesi.

    Raises:
        ValueError: Negatif soru sayısı verilirse, toplam istek sıfırsa
                    veya seçilen soru kimlikleri benzersiz değilse.
        YetersizSoruHatasi: Bir veya daha fazla zorluk seviyesinde yeterli
                            sayıda aday soru yoksa.
    """
    eksikler = []
    sayilar = {}

    # Önce bütün seviyeleri kontrol et; eksikleri toplu olarak bildir.
    for zorluk in ZORLUKLAR:
        n = istenen.get(zorluk, 0)

        if n < 0:
            raise ValueError(
                f"'{zorluk}' zorluk seviyesi için istenen soru sayısı "
                "negatif olamaz."
            )

        mevcut_adaylar = adaylar.get(zorluk, [])
        mevcut = len(mevcut_adaylar)
        sayilar[zorluk] = n

        if n > mevcut:
            eksikler.append((zorluk, n, mevcut))

    if sum(sayilar.values()) == 0:
        raise ValueError("Sınav için en az bir soru istenmelidir.")

    if eksikler:
        raise YetersizSoruHatasi(eksikler)

    secilen = []

    for zorluk in ZORLUKLAR:
        n = sayilar[zorluk]
        if n:
            secilen.extend(random.sample(adaylar.get(zorluk, []), n))

    # Farklı zorluk listelerinde aynı soru kimliği bulunmasını da engelle.
    if len(secilen) != len(set(secilen)):
        raise ValueError(
            "Aday soru listelerinde aynı soru kimliği birden fazla "
            "zorluk seviyesinde bulundu."
        )

    random.shuffle(secilen)
    return secilen
