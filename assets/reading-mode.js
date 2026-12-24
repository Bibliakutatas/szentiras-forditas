(function() {
  function initReadToggle() {
    const h1 = document.querySelector(".md-content h1");
    if (!h1 || document.getElementById("read-mode-btn")) return;
    const paras = [];
    let el = h1.nextElementSibling;
    while (el) {
      if ((el.tagName === "H2" || el.tagName === "H3") && /Szövegkritikai/i.test(el.textContent)) {
        break;
      }
      if (el.tagName === "P") {
        paras.push(el);
      }
      el = el.nextElementSibling;
    }
    const hasVerses = paras.some(p => /^\s*\d+\./.test(p.textContent));
    if (!paras.length || !hasVerses) return;

    paras.forEach(p => {
      p.dataset.orig = p.innerHTML;
      let clean = p.innerHTML.replace(/\s*\([^()]*\)/g, "").replace(/\s*\[[^\[\]]*\]/g, "");
      p.dataset.clean = clean.replace(/\s+([.,;:!?»”])/g, "$1").replace(/\(\s*\)/g, "");
    });

    const btn = document.createElement("button");
    btn.id = "read-mode-btn";
    btn.style.cssText = "float:right;font-size:.75rem;padding:4px 10px;border-radius:14px;border:1px solid #8b6f47;background:#f7f2e7;color:#3b2f1e;cursor:pointer;font-weight:600;margin-left:8px;";
    const apply = (mode) => {
      paras.forEach(p => p.innerHTML = mode === "olvas" ? p.dataset.clean : p.dataset.orig);
      btn.textContent = mode === "olvas" ? "📖 Tanul mód" : "👁 Olvas mód";
      localStorage.setItem("bible_view_mode", mode);
    };
    btn.onclick = () => apply(localStorage.getItem("bible_view_mode") === "olvas" ? "tanul" : "olvas");
    h1.prepend(btn);
    apply(localStorage.getItem("bible_view_mode") || "tanul");
  }
  document.addEventListener("DOMContentLoaded", initReadToggle);
  if (typeof document$ !== "undefined") document$.subscribe(initReadToggle);
})();
