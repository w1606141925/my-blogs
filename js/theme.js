
(function(){
  "use strict";
  var STORAGE_KEY = "anran-blog-theme";
  var READER_FONT_KEY = "anran-blog-reader-font";
  var READER_WIDTH_KEY = "anran-blog-reader-width";
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
    return Promise.resolve();
  }
  function flashButton(btn, text) {
    if (!btn) return;
    var old = btn.textContent;
    btn.textContent = text;
    btn.classList.add("is-done");
    window.setTimeout(function() {
      btn.textContent = old;
      btn.classList.remove("is-done");
    }, 1400);
  }
  function escapeHtml(str) {
    return String(str || "").replace(/[&<>"']/g, function(ch) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch];
    });
  }
  function highlight(text, q) {
    var safe = escapeHtml(text);
    if (!q) return safe;
    var escaped = q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    return safe.replace(new RegExp("(" + escaped + ")", "ig"), "<mark>$1</mark>");
  }
  function initTheme() {
    var t = localStorage.getItem(STORAGE_KEY) || "light";
    document.documentElement.setAttribute("data-theme", t);
    var btn = document.getElementById("themeToggle");
    if (btn) btn.textContent = t === "dark" ? "☀️" : "🌙";
  }
  function toggleTheme() {
    var cur = document.documentElement.getAttribute("data-theme");
    var next = cur === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem(STORAGE_KEY, next);
    var btn = document.getElementById("themeToggle");
    if (btn) btn.textContent = next === "dark" ? "☀️" : "🌙";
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
    var buttons = document.querySelectorAll("#searchBtn, #searchBtn404");
    var closeBtn = document.getElementById("searchClose");
    var searchData = [];
    try {
      var script = document.getElementById("searchData");
      if (script) searchData = JSON.parse(script.textContent);
    } catch(e) {}
    function openSearch() {
      if (!overlay) return;
      overlay.classList.add("open");
      if (input) { input.value = ""; input.focus(); }
      if (results) results.innerHTML = "";
    }
    function closeSearch() { if (overlay) overlay.classList.remove("open"); }
    function performSearch(q) {
      if (!results) return;
      q = q.trim().toLowerCase();
      if (!q) { results.innerHTML = ""; return; }
      var hits = searchData.filter(function(item) {
        var tags = (item.tags || []).join(" ");
        return item.title.toLowerCase().indexOf(q) !== -1 ||
               item.summary.toLowerCase().indexOf(q) !== -1 ||
               item.category.toLowerCase().indexOf(q) !== -1 ||
               tags.toLowerCase().indexOf(q) !== -1 ||
               String(item.content || "").toLowerCase().indexOf(q) !== -1;
      }).slice(0, 12);
      if (!hits.length) {
        results.innerHTML = '<div class="search-empty">没有找到相关文章</div>';
        return;
      }
      results.innerHTML = hits.map(function(item) {
        var tags = (item.tags || []).slice(0, 3).map(function(tag) { return "#" + escapeHtml(tag); }).join(" ");
        return '<a href="' + item.url + '" class="search-result-item">' +
               '<div class="search-result-title">' + escapeHtml(item.icon) + ' ' + highlight(item.title, q) + '</div>' +
               '<div class="search-result-meta"><span>' + escapeHtml(item.category) + '</span><span>·</span><span>' + escapeHtml(item.date) + '</span><span>' + tags + '</span></div>' +
               '<div class="search-result-summary">' + highlight(item.summary, q) + '</div></a>';
      }).join('');
    }
    buttons.forEach(function(btn) { btn.addEventListener("click", openSearch); });
    if (closeBtn) closeBtn.addEventListener("click", closeSearch);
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
  function initTagFilters() {
    var filters = document.querySelectorAll(".tag-filter");
    var cards = document.querySelectorAll(".article-card");
    if (!filters.length || !cards.length) return;
    function applyFilter(tag) {
      filters.forEach(function(btn) {
        btn.classList.toggle("is-active", btn.getAttribute("data-tag") === tag);
      });
      cards.forEach(function(card) {
        var tags = card.getAttribute("data-tags") || "";
        var match = tag === "all" || tags.indexOf("|" + tag + "|") !== -1;
        card.classList.toggle("is-hidden", !match);
      });
      document.querySelectorAll(".category-section").forEach(function(section) {
        var visible = section.querySelector(".article-card:not(.is-hidden)");
        section.style.display = visible ? "" : "none";
      });
    }
    filters.forEach(function(btn) {
      btn.addEventListener("click", function() {
        applyFilter(btn.getAttribute("data-tag") || "all");
      });
    });
  }
  initTagFilters();
  function initCodeCopy() {
    var blocks = document.querySelectorAll(".markdown-body pre");
    if (!blocks.length) return;
    blocks.forEach(function(pre) {
      if (pre.parentNode && pre.parentNode.classList && pre.parentNode.classList.contains("code-block-wrap")) return;
      var wrap = document.createElement("div");
      wrap.className = "code-block-wrap";
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-code-btn";
      btn.textContent = "复制";
      btn.setAttribute("aria-label", "复制代码");
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      wrap.appendChild(btn);
      btn.addEventListener("click", function() {
        var code = pre.innerText || "";
        copyText(code).then(function() { flashButton(btn, "已复制"); });
      });
    });
  }
  initCodeCopy();
  function initArticleTools() {
    var root = document.documentElement;
    var currentFont = Number(localStorage.getItem(READER_FONT_KEY) || "0");
    var currentWidth = localStorage.getItem(READER_WIDTH_KEY) || "normal";
    function applyReaderPrefs() {
      root.setAttribute("data-font-scale", String(currentFont));
      root.setAttribute("data-reader-width", currentWidth);
      var widthBtn = document.getElementById("widthToggle");
      if (widthBtn) widthBtn.textContent = currentWidth === "wide" ? "↔ 标准" : "↔ 宽版";
    }
    applyReaderPrefs();
    var copyLink = document.getElementById("copyPageLink");
    var fontDec = document.getElementById("fontDec");
    var fontInc = document.getElementById("fontInc");
    var widthToggle = document.getElementById("widthToggle");
    if (copyLink) {
      copyLink.addEventListener("click", function() {
        copyText(window.location.href).then(function() { flashButton(copyLink, "已复制"); });
      });
    }
    if (fontDec) {
      fontDec.addEventListener("click", function() {
        currentFont = Math.max(-1, currentFont - 1);
        localStorage.setItem(READER_FONT_KEY, String(currentFont));
        applyReaderPrefs();
      });
    }
    if (fontInc) {
      fontInc.addEventListener("click", function() {
        currentFont = Math.min(2, currentFont + 1);
        localStorage.setItem(READER_FONT_KEY, String(currentFont));
        applyReaderPrefs();
      });
    }
    if (widthToggle) {
      widthToggle.addEventListener("click", function() {
        currentWidth = currentWidth === "wide" ? "normal" : "wide";
        localStorage.setItem(READER_WIDTH_KEY, currentWidth);
        applyReaderPrefs();
      });
    }
  }
  initArticleTools();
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
