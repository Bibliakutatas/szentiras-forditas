(async function(){
  const r = document.querySelector("script[src*=xref]");
  const root = r ? r.src.replace(/assets\/xref\.js.*$/, "") : "/szentiras-forditas/";
  const books = await fetch(root + "assets/books.json").then(x => x.json()).catch(() => ({}));
  const alias = {"ámós":"amos","amos":"amos","mishlé":"mishle","mishle":"mishle","joel":"joel","1korinthus":"korintimalef","2korinthus":"korintimbet","1korintim":"korintimalef","2korintim":"korintimbet","2shmuel":"shmuelbet","1shmuel":"shmuelalef","1melakhim":"melakhimalef","2melakhim":"melakhimbet","ézsaiás":"jeshajahu","zsolt":"tehillim","zsoltárok":"tehillim","máté":"mattitjahu","márk":"markus","lukács":"lukas","jános":"yochanan","róma":"romiyim","zsid":"ivrim","jakab":"yaakov","1péter":"kefaalef","2péter":"kefabet","jelenések":"chazon"};
  const norm = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]/g, "");
  function run(){
    const el = document.querySelector(".md-content__inner");
    if(!el) return;
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while(w.nextNode()) if(!w.currentNode.parentElement.closest("a,code,pre,h1,h2,h3")) nodes.push(w.currentNode);
    const rx = /\b([1-3]?\s*[A-ZÁÉÍÓÖŐÚÜŰ][a-zA-Záéíóöőúüű'\-]+)\s+(\d{1,3})[,:](\d{1,3})\b/g;
    for(const n of nodes){
      if(!rx.test(n.nodeValue)) continue;
      rx.lastIndex = 0;
      const span = document.createElement("span");
      span.innerHTML = n.nodeValue.replace(rx, (m, b, c, v) => {
        const k = norm(b);
        const path = books[k] || books[alias[k]];
        if(!path) return m;
        const ch = c.padStart(2, "0");
        return `<a class="step-ref-link" href="${root}${path}/${ch}/#v-${v}">${m}</a>`;
      });
      n.parentNode.replaceChild(span, n);
    }
  }
  document.addEventListener("DOMContentLoaded", run);
  if(typeof document$ !== "undefined") document$.subscribe(run);
})();