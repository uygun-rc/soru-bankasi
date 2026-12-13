// data-onay özelliği olan formlar gönderilmeden önce kullanıcıdan onay istenir.
document.querySelectorAll("form[data-onay]").forEach(function (form) {
  form.addEventListener("submit", function (olay) {
    if (!confirm(form.dataset.onay)) {
      olay.preventDefault();   // Kullanıcı "İptal" derse form gönderilmez.
    }
  });
});
