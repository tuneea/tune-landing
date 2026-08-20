(() => {
  const menuBtn = document.querySelector("[data-menu]");
  const nav = document.querySelector(".nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", () => nav.classList.toggle("open"));
  }

  const form = document.querySelector("[data-order-form]");
  if (!form) return;

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(form);
    const lines = [
      "Заявка TUNE (v2)",
      `Имя: ${data.get("name") || "-"}`,
      `Телефон: ${data.get("phone") || "-"}`,
      `Авто: ${data.get("car") || "-"}`,
      `Android: ${data.get("android") || "-"}`,
    ];
    const text = encodeURIComponent(lines.join("\n"));
    window.open(`https://t.me/tune_app?text=${text}`, "_blank", "noopener");
  });
})();
