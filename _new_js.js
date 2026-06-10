(function(){
  "use strict";
  var STORAGE_KEY = "anran-blog-theme";
  function initTheme() {
    var t = localStorage.getItem(STORAGE_KEY) || "light";
    document.documentElement.setAttribute("data-theme", t);
    var btn = document.getElementById("themeToggle");
    if (btn) btn.textContent = t === "dark" ? "\u2600\uFE0F" : "\U0001F319";
  }
  function toggleTheme() {
    var cur = document.documentElement.getAttribute("data-theme");
    var next = cur === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem(STORAGE_KEY, next);
    var btn = document.getElementById("themeToggle");
    if (btn) btn.textContent = next === "dark" ? "\u2600\uFE0F" : "\U0001F319";
  }
  initTheme();
  document.addEventListener("click", function(e) {
    if (e.target.closest("#themeToggle")) toggleTheme();
  });
  function initReadingProgress() {
    var bar = document.getElementById("reading-progress");
    if (!bar) return;
    window.addEventListener("scroll", function() {
      var scrollTop = window.scrollY;
      var docHeight = document.documentElement.scrollHeight - window.innerHeight;
      if (docHeight <= 0) { bar.style.width = "0%"; return; }
      bar.style.width = Math.min(100, (scrollTop / docHeight) * 100) + "%";
    }, { passive: true });
  }
  initReadingProgress();
  function initBackToTop() {
    var btn = document.getElementById("back-to-top");
    if (!btn) return;
    window.addEventListener("scroll", function() {
      btn.classList.toggle("visible", window.scrollY > 400);
    }, { passive: true });
    btn.addEventListener("click", function() { window.scrollTo({ top: 0, behavior: "smooth" }); });
  }
  initBackToTop();
  function initReveal() {
    if (!window.IntersectionObserver) return;
    var els = document.querySelectorAll(".reveal");
    if (!els.length) return;
    var obs = new IntersectionObserver(function(entries) {
      entries.forEach(function(e) {
        if (e.isIntersecting) { e.target.classList.add("visible"); obs.unobserve(e.target); }
      });
    }, { threshold: 0.1, rootMargin: "0px 0px -40px 0px" });
    els.forEach(function(el) { obs.observe(el); });
  }
  initReveal();
  function initSearch() {
    var overlay = document.getElementById("searchOverlay");
    var input = document.getElementById("searchInput");
    var results = document.getElementById("searchResults");
    var btn = document.getElementById("searchBtn");
    var searchData = [];
    try {
      var script = document.getElementById("searchData");
      if (script) searchData = JSON.parse(script.textContent);
    } catch(e) {}
    function openSearch() {
      overlay.classList.add("open");
      if (input) { input.value = ""; input.focus(); }
      if (results) results.innerHTML = "";
    }
    function closeSearch() { overlay.classList.remove("open"); }
    function performSearch(q) {
      if (!results) return;
      q = q.trim().toLowerCase();
      if (!q) { results.innerHTML = ""; return; }
      var hits = searchData.filter(function(item) {
        return item.title.toLowerCase().indexOf(q) !== -1 ||
               item.summary.toLowerCase().indexOf(q) !== -1 ||
               item.category.toLowerCase().indexOf(q) !== -1;
      }).slice(0, 12);
      if (!hits.length) {
        results.innerHTML = '<div class="search-empty">\u6CA1\u6709\u627E\u5230\u76F8\u5173\u6587\u7AE0</div>';
        return;
      }
      results.innerHTML = hits.map(function(item) {
        return '<a href="' + item.url + '" class="search-result-item">' +
               '<div class="search-result-title">' + item.icon + ' ' + item.title + '</div>' +
               '<div class="search-result-meta"><span>' + item.category + '</span><span>\u00B7</span><span>' + item.date + '</span></div></a>';
      }).join('');
    }
    if (btn) btn.addEventListener("click", openSearch);
    if (input) {
      input.addEventListener("input", function() { performSearch(this.value); });
      input.addEventListener("keydown", function(e) {
        if (e.key === "Escape") closeSearch();
        if (e.key === "Enter") { e.preventDefault(); performSearch(this.value); }
      });
    }
    if (overlay) {
      overlay.addEventListener("click", function(e) { if (e.target === overlay) closeSearch(); });
    }
    document.addEventListener("keydown", function(e) {
      if ((e.ctrlKey || e.metaKey) && e.key === "k") {
        e.preventDefault();
        if (overlay && overlay.classList.contains("open")) closeSearch();
        else openSearch();
      }
    });
  }
  initSearch();
  function initTOC() {
    if (!window.IntersectionObserver) return;
    var links = document.querySelectorAll(".sidebar-inner .toc a");
    if (!links.length) return;
    var headings = [];
    links.forEach(function(link) {
      var href = link.getAttribute("href");
      if (href && href.charAt(0) === "#") {
        var el = document.getElementById(href.slice(1));
        if (el) headings.push({ el: el, link: link });
      }
    });
    if (!headings.length) return;
    var obs = new IntersectionObserver(function(entries) {
      entries.forEach(function(e) {
        if (e.isIntersecting) {
          links.forEach(function(l) { l.classList.remove("active"); });
          var matched = null;
          for (var i = 0; i < headings.length; i++) {
            if (headings[i].el === e.target) { matched = headings[i]; break; }
          }
          if (matched) matched.link.classList.add("active");
        }
      });
    }, { threshold: 0.2, rootMargin: "-80px 0px 0px 0px" });
    headings.forEach(function(h) { obs.observe(h.el); });
  }
  initTOC();
})();