/* hub.js: analysis finder, troubleshooting search, first-notebook checklist, pop-up cleanup */
(function () {
  function finder() {
    var form = document.querySelector("[data-hub-finder]");
    if (!form || form.dataset.ready) return;
    form.dataset.ready = "1";
    var cards = Array.from(document.querySelectorAll(".hub-cards .hub-card"));
    var empty = document.querySelector(".hub-empty");
    var count = form.querySelector(".hub-count");
    var fields = ["topic", "level", "language", "compute"], all = fields.concat("show", "q");
    var params = new URLSearchParams(location.search);
    all.forEach(function (f) { if (params.get(f)) form.elements[f].value = params.get(f); });

    function apply() {
      var words = form.elements.q.value.toLowerCase().split(/\s+/).filter(Boolean);
      var shown = 0;
      cards.forEach(function (c) {
        // Search the visible text plus hidden keywords (data-keywords) for synonyms, regions, and cell types
        var text = (c.textContent + " " + (c.dataset.keywords || "")).toLowerCase();
        // One-letter searches such as "R" match whole words only
        var ok = words.every(function (w) {
          return w.length === 1 ? text.split(/[^a-z0-9]+/).includes(w) || c.dataset.language.toLowerCase().split(" ").includes(w) : text.includes(w);
        }) && fields.every(function (f) {
          var v = form.elements[f].value;
          return !v || c.dataset[f].split(" ").includes(v);
        }) && !(form.elements.show.value && (form.elements.show.value === "ideas") !== (c.dataset.idea === "1"));
        c.hidden = !ok;
        if (ok) shown++;
      });
      count.textContent = shown + " of " + cards.length + " analyses";
      empty.hidden = shown > 0;
      var next = new URLSearchParams();
      all.forEach(function (f) { if (form.elements[f].value) next.set(f, form.elements[f].value); });
      history.replaceState(history.state, "", location.pathname + (next.toString() ? "?" + next : "") + location.hash);
    }
    form.addEventListener("input", apply);
    empty.querySelector("[data-hub-clear]").addEventListener("click", function () { form.reset(); all.forEach(function (f) { form.elements[f].value = ""; }); apply(); });
    apply();
  }

  function trouble() {
    var form = document.querySelector("[data-hub-trouble]");
    if (!form || form.dataset.ready) return;
    form.dataset.ready = "1";
    var items = Array.from(document.querySelectorAll(".md-content details.question"));
    var heads = Array.from(document.querySelectorAll(".md-content h2"));
    var count = form.querySelector(".hub-count");
    form.addEventListener("input", function () {
      var words = form.elements.q.value.toLowerCase().split(/\s+/).filter(Boolean);
      var shown = 0;
      items.forEach(function (d) {
        var text = d.textContent.toLowerCase();
        d.hidden = !words.every(function (w) { return text.includes(w); });
        if (!d.hidden) shown++;
      });
      heads.forEach(function (h) {
        var n = h.nextElementSibling, own = [];
        while (n && n.tagName !== "H2") { if (n.matches("details.question")) own.push(n); n = n.nextElementSibling; }
        h.hidden = own.length > 0 && own.every(function (d) { return d.hidden; });
      });
      count.textContent = !words.length ? "" : shown ? shown + (shown === 1 ? " match" : " matches") : "No matches. Try a shorter word, or contact us below.";
    });
  }

  function steps() {
    var list = document.querySelector("[data-hub-steps]");
    if (!list || list.dataset.ready) return;
    list.dataset.ready = "1";
    var key = "crn-first-notebook", done = {};
    try { done = JSON.parse(localStorage.getItem(key)) || {}; } catch (e) {}
    var items = Array.from(list.children).filter(function (x) { return x.tagName === "LI"; });
    var bar = document.querySelector("[data-hub-progress]");
    function draw() {
      var n = items.filter(function (li) { return li.classList.contains("is-done"); }).length;
      bar.style.setProperty("--done", (n / items.length) * 100 + "%");
      bar.firstElementChild.textContent = n === items.length ? "All steps done. Nice work!" : n + " of " + items.length + " steps done. Saved in this browser only.";
    }
    items.forEach(function (li, i) {
      var label = document.createElement("label");
      var box = document.createElement("input");
      box.type = "checkbox"; box.checked = !!done[i];
      li.classList.toggle("is-done", box.checked);
      label.className = "hub-done"; label.append(box, " Done");
      box.setAttribute("aria-label", "Step " + (i + 1) + " done");
      box.addEventListener("change", function () {
        done[i] = box.checked; li.classList.toggle("is-done", box.checked);
        try { localStorage.setItem(key, JSON.stringify(done)); } catch (e) {}
        draw();
      });
      li.append(label);
    });
    draw();
  }

  // Swap a video link for YouTube's player when it's pressed. Saved copies (file://) open YouTube instead.
  function videos() {
    document.querySelectorAll("[data-hub-video]").forEach(function (a) {
      if (a.dataset.ready || location.protocol === "file:") return;
      a.dataset.ready = "1";
      a.addEventListener("click", function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault();
        var f = document.createElement("iframe");
        f.className = "hub-video__frame";
        f.src = "https://www.youtube-nocookie.com/embed/" + a.dataset.hubVideo + "?autoplay=1&rel=0";
        f.title = a.dataset.title;
        f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
        f.allowFullscreen = true;
        f.referrerPolicy = "strict-origin-when-cross-origin";
        a.replaceWith(f);
        f.focus();
      });
    });
  }

  // Keep one pop-up per term per page, and none in headings, links, or code
  function popups() {
    var seen = {};
    document.querySelectorAll(".md-typeset abbr").forEach(function (a) {
      var k = a.title || a.getAttribute("data-title") || a.textContent;
      if (seen[k] || a.closest("h1,h2,h3,h4,h5,a,summary,code")) a.replaceWith(a.textContent);
      else seen[k] = 1;
    });
  }

  function init() { popups(); finder(); trouble(); steps(); videos(); }
  if (typeof document$ !== "undefined") document$.subscribe(init);
  else document.addEventListener("DOMContentLoaded", init);
})();
