/* Tinta para Madeira — interações da landing page (JavaScript puro, sem dependências).
   Fonte legível; a versão publicada (js/script.min.js) é gerada por tools/build.py. */
(function () {
  "use strict";
  var d = document;

  /* ---------- Medição centralizada (GA4 / GTM / Ads) ----------
     Nenhuma ferramenta é carregada aqui. Os eventos são enviados ao dataLayer
     e, se existir, ao gtag(). Para ativar, instale o GTM/GA4 depois do
     consentimento do visitante (LGPD) — ver README. */
  window.dataLayer = window.dataLayer || [];
  function track(evento, params) {
    var p = params || {};
    try {
      window.dataLayer.push(Object.assign({ event: evento }, p));
      if (typeof window.gtag === "function") window.gtag("event", evento, p);
    } catch (e) { /* nunca interromper a navegação */ }
  }
  window.tpmTrack = track;

  var corAtual = "";

  // Cliques nos marketplaces: marketplace, seção de origem e cor selecionada
  d.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[data-mkt]");
    if (!a) return;
    var mkt = a.getAttribute("data-mkt");
    var sec = a.closest("[data-sec]");
    track(mkt === "shopee" ? "click_shopee" : "click_mercado_livre", {
      marketplace: mkt === "shopee" ? "Shopee" : "Mercado Livre",
      section: sec ? sec.getAttribute("data-sec") : "desconhecida",
      color: corAtual || undefined,
      link_url: a.href
    });
  });

  /* ---------- Menu mobile ---------- */
  var tg = d.querySelector(".nav-tg"), nav = d.getElementById("menu");
  if (tg && nav) {
    var setMenu = function (open) {
      nav.classList.toggle("is-open", open);
      tg.setAttribute("aria-expanded", open ? "true" : "false");
      tg.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    };
    tg.addEventListener("click", function () { setMenu(tg.getAttribute("aria-expanded") !== "true"); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    d.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && tg.getAttribute("aria-expanded") === "true") { setMenu(false); tg.focus(); }
    });
  }

  /* ---------- Galeria das 31 cores ---------- */
  var lista = d.getElementById("lista-cores");
  var vImg = d.getElementById("v-img"), vNome = d.getElementById("v-nome"), vNum = d.getElementById("v-num");
  var vSw = d.getElementById("v-sw"), vBtn = d.getElementById("v-zoom"), vLive = d.getElementById("v-live");
  var lb = d.getElementById("lightbox"), lbImg = d.getElementById("lb-img"), lbCap = d.getElementById("lb-cap");

  function selecionar(a, foco) {
    if (!a || !vImg) return;
    var atual = lista.querySelector('[aria-current="true"]');
    if (atual) atual.removeAttribute("aria-current");
    a.setAttribute("aria-current", "true");
    var nome = a.getAttribute("data-nome");
    corAtual = nome;
    vImg.src = a.getAttribute("data-m");
    vImg.alt = a.getAttribute("data-alt");
    vImg.setAttribute("data-full", a.getAttribute("href"));
    vNome.textContent = nome;
    vNum.textContent = "Cor " + a.getAttribute("data-n") + " de 31 · Tinta para Madeira 1L";
    vSw.style.setProperty("--c", a.getAttribute("data-hex"));
    if (vLive) vLive.textContent = "Cor selecionada: " + nome;
    d.querySelectorAll("[data-cor-label]").forEach(function (el) { el.textContent = nome; });
    if (foco) a.focus();
  }

  if (lista) {
    var itens = Array.prototype.slice.call(lista.querySelectorAll("a"));
    lista.addEventListener("click", function (e) {
      var a = e.target.closest("a");
      if (!a) return;
      e.preventDefault();
      selecionar(a);
      track("select_color", { color: a.getAttribute("data-nome"), color_index: +a.getAttribute("data-n") });
      if (window.matchMedia("(max-width: 959px)").matches) {
        d.getElementById("vitrine").scrollIntoView({ block: "start" });
      }
    });
    // Navegação por setas entre as cores
    lista.addEventListener("keydown", function (e) {
      var i = itens.indexOf(d.activeElement);
      if (i < 0) return;
      var n = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (e.key === "Home") n = -i; else if (e.key === "End") n = itens.length - 1 - i;
      if (n === undefined) return;
      e.preventDefault();
      itens[(i + n + itens.length) % itens.length].focus();
    });
  }

  function abrirZoom() {
    if (!lb || typeof lb.showModal !== "function") {
      window.open(vImg.getAttribute("data-full"), "_blank", "noopener");
      return;
    }
    lbImg.src = vImg.getAttribute("data-full");
    lbImg.alt = vImg.alt;
    lbCap.textContent = "Tinta para Madeira · " + vNome.textContent;
    lb.showModal();
    track("open_product_image", { color: vNome.textContent });
  }
  if (vBtn) vBtn.addEventListener("click", abrirZoom);
  if (lb) {
    d.getElementById("lb-x").addEventListener("click", function () { lb.close(); });
    lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); }); // clique fora
    // ESC fecha nativamente o <dialog>; o foco volta ao botão que abriu.
  }

  /* ---------- Comparador antes e depois ---------- */
  var ba = d.getElementById("ba");
  if (ba) {
    var range = ba.querySelector("input"), imgA = d.getElementById("ba-a"), imgD = d.getElementById("ba-d");
    var cap = d.getElementById("ba-cap"), tagD = d.getElementById("ba-tag"), usou = false;
    var setPos = function () {
      ba.style.setProperty("--pos", range.value + "%");
      range.setAttribute("aria-valuetext", range.value + "% revelando o depois");
    };
    var interagiu = function () {
      if (!usou) { usou = true; track("interact_before_after", { project: ba.getAttribute("data-proj") }); }
    };
    range.addEventListener("input", function () { setPos(); interagiu(); });
    // Arrastar com mouse ou toque em qualquer ponto da imagem
    var arrastando = false;
    var mover = function (e) {
      var r = ba.getBoundingClientRect();
      range.value = Math.round(Math.min(100, Math.max(0, (e.clientX - r.left) / r.width * 100)));
      setPos(); interagiu();
    };
    ba.addEventListener("pointerdown", function (e) {
      arrastando = true; mover(e);
      try { ba.setPointerCapture(e.pointerId); } catch (err) { /* sem suporte */ }
      e.preventDefault(); range.focus({ preventScroll: true });
    });
    ba.addEventListener("pointermove", function (e) { if (arrastando) mover(e); });
    ["pointerup", "pointercancel"].forEach(function (t) { ba.addEventListener(t, function () { arrastando = false; }); });
    var tabs = Array.prototype.slice.call(d.querySelectorAll(".ba-tabs button"));
    tabs.forEach(function (b, i) {
      b.addEventListener("click", function () {
        tabs.forEach(function (t) { t.setAttribute("aria-selected", "false"); t.tabIndex = -1; });
        b.setAttribute("aria-selected", "true"); b.tabIndex = 0;
        imgA.src = b.getAttribute("data-a"); imgA.alt = b.getAttribute("data-alt-a");
        imgD.src = b.getAttribute("data-d"); imgD.alt = b.getAttribute("data-alt-d");
        cap.textContent = b.getAttribute("data-cap");
        tagD.textContent = b.getAttribute("data-tag");
        ba.setAttribute("data-proj", b.getAttribute("data-proj"));
        range.value = 50; setPos(); usou = false;
      });
      b.addEventListener("keydown", function (e) {
        var n = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        if (!n) return;
        var t = tabs[(i + n + tabs.length) % tabs.length];
        t.focus(); t.click();
      });
    });
    setPos();
  }

  /* ---------- FAQ ---------- */
  d.querySelectorAll(".faq details").forEach(function (det) {
    det.addEventListener("toggle", function () {
      if (det.open) track("open_faq", { question: det.querySelector("summary").textContent.trim() });
    });
  });

  /* ---------- Ano no rodapé ---------- */
  var ano = d.getElementById("ano");
  if (ano) ano.textContent = new Date().getFullYear();
})();
