import os
import sqlite3

from flask import Flask, abort, flash, redirect, render_template, request, url_for

import db

app = Flask(__name__, instance_relative_config=True)
app.config["DATABASE"] = os.path.join(app.instance_path, "soru_bankasi.db")
# flash() mesajları için gerekli. Yalnızca yerel geliştirme içindir.
app.config["SECRET_KEY"] = "yerel-gelistirme-anahtari"
os.makedirs(app.instance_path, exist_ok=True)

db.init_app(app)

ZORLUKLAR = ["kolay", "orta", "zor"]
HARFLER = ["A", "B", "C", "D", "E"]


# ---------- Ana sayfa ----------

@app.route("/")
def ana_sayfa():
    vt = db.get_db()
    toplam = vt.execute("SELECT COUNT(*) FROM sorular").fetchone()[0]
    dagilim = {z: 0 for z in ZORLUKLAR}
    for satir in vt.execute("SELECT zorluk, COUNT(*) AS sayi FROM sorular GROUP BY zorluk"):
        dagilim[satir["zorluk"]] = satir["sayi"]
    ders_sayisi = vt.execute("SELECT COUNT(*) FROM dersler").fetchone()[0]
    return render_template("index.html", toplam=toplam, dagilim=dagilim,
                           ders_sayisi=ders_sayisi)


# ---------- Ders ve konu yönetimi ----------

@app.route("/dersler", methods=["GET", "POST"])
def dersler():
    vt = db.get_db()
    if request.method == "POST":
        islem = request.form.get("islem")
        ad = request.form.get("ad", "").strip()
        if not ad:
            flash("Ad boş bırakılamaz.", "hata")
        else:
            try:
                if islem == "ders":
                    vt.execute("INSERT INTO dersler (ad) VALUES (?)", (ad,))
                    flash(f"'{ad}' dersi eklendi.", "basari")
                elif islem == "konu":
                    ders_id = request.form.get("ders_id", type=int)
                    vt.execute("INSERT INTO konular (ders_id, ad) VALUES (?, ?)", (ders_id, ad))
                    flash(f"'{ad}' konusu eklendi.", "basari")
                vt.commit()
            except sqlite3.IntegrityError:
                flash("Bu kayıt zaten var veya seçilen ders geçersiz.", "hata")
        return redirect(url_for("dersler"))

    ders_listesi = vt.execute("SELECT * FROM dersler ORDER BY ad").fetchall()
    konu_listesi = vt.execute("""
        SELECT k.id, k.ad, k.ders_id, COUNT(s.id) AS soru_sayisi
        FROM konular k LEFT JOIN sorular s ON s.konu_id = k.id
        GROUP BY k.id ORDER BY k.ad""").fetchall()
    return render_template("dersler.html", dersler=ders_listesi, konular=konu_listesi)


# ---------- Soru işlemleri ----------

def konu_secenekleri():
    """Soru formundaki açılır liste için konuları dersleriyle birlikte getirir."""
    return db.get_db().execute("""
        SELECT k.id, k.ad, d.ad AS ders_adi
        FROM konular k JOIN dersler d ON d.id = k.ders_id
        ORDER BY d.ad, k.ad""").fetchall()


def soru_formunu_dogrula(form):
    """Formdaki veriyi kontrol eder. (veri, hatalar) döndürür."""
    hatalar = []
    veri = {
        "konu_id": form.get("konu_id", type=int),
        "zorluk": form.get("zorluk", ""),
        "metin": form.get("metin", "").strip(),
        "dogru": form.get("dogru", ""),
        "secenekler": {h: form.get(f"secenek_{h}", "").strip() for h in HARFLER},
    }
    if not veri["konu_id"]:
        hatalar.append("Bir konu seçmelisiniz.")
    if veri["zorluk"] not in ZORLUKLAR:
        hatalar.append("Geçerli bir zorluk seviyesi seçmelisiniz.")
    if not veri["metin"]:
        hatalar.append("Soru metni boş bırakılamaz.")

    dolu = [h for h in HARFLER if veri["secenekler"][h]]
    if len(dolu) < 2:
        hatalar.append("En az iki şık doldurulmalıdır.")
    elif dolu != HARFLER[:len(dolu)]:
        hatalar.append("Şıklar A'dan başlayarak boşluk bırakmadan doldurulmalıdır.")
    if veri["dogru"] not in dolu:
        hatalar.append("Doğru cevap, doldurulmuş şıklardan biri olmalıdır.")
    return veri, hatalar


@app.route("/sorular")
def soru_listesi():
    vt = db.get_db()
    ders_id = request.args.get("ders_id", type=int)
    zorluk = request.args.get("zorluk", "")

    kosullar, parametreler = [], []
    if ders_id:
        kosullar.append("d.id = ?")
        parametreler.append(ders_id)
    if zorluk in ZORLUKLAR:
        kosullar.append("s.zorluk = ?")
        parametreler.append(zorluk)
    where = ("WHERE " + " AND ".join(kosullar)) if kosullar else ""

    sorular = vt.execute(f"""
        SELECT s.id, s.metin, s.zorluk, k.ad AS konu_adi, d.ad AS ders_adi,
               (SELECT harf FROM secenekler WHERE soru_id = s.id AND dogru_mu = 1) AS dogru
        FROM sorular s
        JOIN konular k ON k.id = s.konu_id
        JOIN dersler d ON d.id = k.ders_id
        {where}
        ORDER BY s.id DESC""", parametreler).fetchall()
    ders_listesi = vt.execute("SELECT * FROM dersler ORDER BY ad").fetchall()
    return render_template("sorular/liste.html", sorular=sorular, dersler=ders_listesi,
                           secili_ders=ders_id, secili_zorluk=zorluk, zorluklar=ZORLUKLAR)


@app.route("/sorular/yeni", methods=["GET", "POST"])
def soru_ekle():
    veri, hatalar = {}, []
    if request.method == "POST":
        veri, hatalar = soru_formunu_dogrula(request.form)
        if not hatalar:
            vt = db.get_db()
            try:
                imlec = vt.execute(
                    "INSERT INTO sorular (konu_id, metin, zorluk) VALUES (?, ?, ?)",
                    (veri["konu_id"], veri["metin"], veri["zorluk"]))
                soru_id = imlec.lastrowid
                for harf, metin in veri["secenekler"].items():
                    if metin:
                        vt.execute(
                            "INSERT INTO secenekler (soru_id, harf, metin, dogru_mu) VALUES (?, ?, ?, ?)",
                            (soru_id, harf, metin, 1 if harf == veri["dogru"] else 0))
                vt.commit()
                flash("Soru eklendi.", "basari")
                return redirect(url_for("soru_listesi"))
            except sqlite3.IntegrityError:
                vt.rollback()
                hatalar.append("Soru kaydedilemedi: seçilen konu geçersiz olabilir.")
    return render_template("sorular/form.html", veri=veri, hatalar=hatalar, baslik="Soru ekle",
                           konular=konu_secenekleri(), zorluklar=ZORLUKLAR, harfler=HARFLER)


def soruyu_getir(soru_id):
    """Soruyu şıklarıyla birlikte form verisi biçiminde döndürür. Yoksa 404 verir."""
    vt = db.get_db()
    soru = vt.execute("SELECT * FROM sorular WHERE id = ?", (soru_id,)).fetchone()
    if soru is None:
        abort(404)
    veri = {"konu_id": soru["konu_id"], "zorluk": soru["zorluk"], "metin": soru["metin"],
            "dogru": "", "secenekler": {h: "" for h in HARFLER}}
    for sik in vt.execute("SELECT harf, metin, dogru_mu FROM secenekler WHERE soru_id = ?", (soru_id,)):
        veri["secenekler"][sik["harf"]] = sik["metin"]
        if sik["dogru_mu"]:
            veri["dogru"] = sik["harf"]
    return veri


@app.route("/sorular/<int:soru_id>/duzenle", methods=["GET", "POST"])
def soru_duzenle(soru_id):
    veri, hatalar = soruyu_getir(soru_id), []
    if request.method == "POST":
        veri, hatalar = soru_formunu_dogrula(request.form)
        if not hatalar:
            vt = db.get_db()
            try:
                vt.execute("""UPDATE sorular
                              SET konu_id = ?, metin = ?, zorluk = ?,
                                  guncelleme_tarihi = datetime('now', 'localtime')
                              WHERE id = ?""",
                           (veri["konu_id"], veri["metin"], veri["zorluk"], soru_id))
                # Şıkları silip yeniden yazmak, hangi şıkkın değiştiğini tek tek izlemekten daha basit.
                vt.execute("DELETE FROM secenekler WHERE soru_id = ?", (soru_id,))
                for harf, metin in veri["secenekler"].items():
                    if metin:
                        vt.execute(
                            "INSERT INTO secenekler (soru_id, harf, metin, dogru_mu) VALUES (?, ?, ?, ?)",
                            (soru_id, harf, metin, 1 if harf == veri["dogru"] else 0))
                vt.commit()
                flash(f"{soru_id} numaralı soru güncellendi.", "basari")
                return redirect(url_for("soru_listesi"))
            except sqlite3.IntegrityError:
                vt.rollback()
                hatalar.append("Soru güncellenemedi: seçilen konu geçersiz olabilir.")
    return render_template("sorular/form.html", veri=veri, hatalar=hatalar,
                           baslik=f"Soruyu düzenle (No {soru_id})",
                           konular=konu_secenekleri(), zorluklar=ZORLUKLAR, harfler=HARFLER)


@app.route("/sorular/<int:soru_id>/sil", methods=["POST"])
def soru_sil(soru_id):
    vt = db.get_db()
    imlec = vt.execute("DELETE FROM sorular WHERE id = ?", (soru_id,))
    vt.commit()
    if imlec.rowcount == 0:
        flash("Silinecek soru bulunamadı.", "hata")
    else:
        # Şıklar CASCADE ile silinir; geçmiş sınavlardaki kopyalar SET NULL sayesinde korunur.
        flash(f"{soru_id} numaralı soru silindi. Bu soruyu içeren eski sınavlar değişmedi.", "basari")
    return redirect(url_for("soru_listesi"))


if __name__ == "__main__":
    app.run(debug=True)
