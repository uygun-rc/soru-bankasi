// data-onay özelliği olan formlar gönderilmeden önce kullanıcıdan onay istenir.
document.querySelectorAll("form[data-onay]").forEach(function (form) {
  form.addEventListener("submit", function (olay) {
    if (!confirm(form.dataset.onay)) {
      olay.preventDefault();   // Kullanıcı "İptal" derse form gönderilmez.
    }
  });
});

// Sınav oluşturma formu: toplam soru sayısını canlı hesapla, konuları seçili derse göre göster.
var sinavFormu = document.getElementById("sinav-formu");
if (sinavFormu) {
  var sayiAlanlari = sinavFormu.querySelectorAll(".zorluk-sayisi");
  var toplamAlani = document.getElementById("toplam");
  function toplamiGuncelle() {
    var toplam = 0;
    sayiAlanlari.forEach(function (alan) { toplam += parseInt(alan.value, 10) || 0; });
    toplamAlani.textContent = toplam;
  }
  sayiAlanlari.forEach(function (alan) { alan.addEventListener("input", toplamiGuncelle); });
  toplamiGuncelle();

  var dersSecimi = document.getElementById("ders-secimi");
  var konuYok = document.getElementById("konu-yok");
  function konulariFiltrele() {
    var gorunen = 0;
    sinavFormu.querySelectorAll(".konu").forEach(function (etiket) {
      var uygun = etiket.dataset.ders === dersSecimi.value;
      etiket.style.display = uygun ? "" : "none";
      if (!uygun) { etiket.querySelector("input").checked = false; }  // başka dersin konusu gönderilmesin
      if (uygun) { gorunen++; }
    });
    konuYok.style.display = gorunen ? "none" : "";
    konuYok.textContent = dersSecimi.value ? "Bu dersin konusu yok." : "Önce bir ders seçin.";
  }
  dersSecimi.addEventListener("change", konulariFiltrele);
  konulariFiltrele();
}
