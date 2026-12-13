-- Soru Bankası ve Rastgele Sınav Oluşturucu - veritabanı şeması
-- DİKKAT: Bu betik tabloları silip yeniden oluşturur. Mevcut veriler kaybolur.

DROP TABLE IF EXISTS sinav_secenekleri;
DROP TABLE IF EXISTS sinav_sorulari;
DROP TABLE IF EXISTS sinavlar;
DROP TABLE IF EXISTS secenekler;
DROP TABLE IF EXISTS sorular;
DROP TABLE IF EXISTS konular;
DROP TABLE IF EXISTS dersler;

-- ===== Soru bankası tabloları =====

CREATE TABLE dersler (
    id  INTEGER PRIMARY KEY AUTOINCREMENT,
    ad  TEXT NOT NULL UNIQUE
);

CREATE TABLE konular (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ders_id  INTEGER NOT NULL REFERENCES dersler(id) ON DELETE RESTRICT,
    ad       TEXT NOT NULL,
    UNIQUE (ders_id, ad)
);

CREATE TABLE sorular (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    konu_id            INTEGER NOT NULL REFERENCES konular(id) ON DELETE RESTRICT,
    metin              TEXT NOT NULL,
    zorluk             TEXT NOT NULL CHECK (zorluk IN ('kolay', 'orta', 'zor')),
    olusturma_tarihi   TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    guncelleme_tarihi  TEXT
);

CREATE TABLE secenekler (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    soru_id   INTEGER NOT NULL REFERENCES sorular(id) ON DELETE CASCADE,
    harf      TEXT NOT NULL CHECK (harf IN ('A', 'B', 'C', 'D', 'E')),
    metin     TEXT NOT NULL,
    dogru_mu  INTEGER NOT NULL DEFAULT 0 CHECK (dogru_mu IN (0, 1)),
    UNIQUE (soru_id, harf)
);

-- Bir sorunun EN FAZLA bir doğru şıkkı olabilir (kısmi benzersiz indeks).
-- "En az bir" kuralı uygulama katmanında kontrol edilir.
CREATE UNIQUE INDEX tek_dogru_sik ON secenekler (soru_id) WHERE dogru_mu = 1;

-- ===== Sınav tabloları (anlık kopya / snapshot) =====

CREATE TABLE sinavlar (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik            TEXT NOT NULL,
    ders_adi          TEXT NOT NULL,
    olusturma_tarihi  TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
);

CREATE TABLE sinav_sorulari (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    sinav_id        INTEGER NOT NULL REFERENCES sinavlar(id) ON DELETE CASCADE,
    sira            INTEGER NOT NULL,
    kaynak_soru_id  INTEGER REFERENCES sorular(id) ON DELETE SET NULL,
    metin           TEXT NOT NULL,
    zorluk          TEXT NOT NULL,
    konu_adi        TEXT NOT NULL,
    UNIQUE (sinav_id, sira),
    UNIQUE (sinav_id, kaynak_soru_id)
);

CREATE TABLE sinav_secenekleri (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    sinav_soru_id  INTEGER NOT NULL REFERENCES sinav_sorulari(id) ON DELETE CASCADE,
    harf           TEXT NOT NULL,
    metin          TEXT NOT NULL,
    dogru_mu       INTEGER NOT NULL CHECK (dogru_mu IN (0, 1)),
    UNIQUE (sinav_soru_id, harf)
);
