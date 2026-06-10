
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
  function initWebdavMusic() {
    var panel = document.getElementById("musicPanel");
    var toggle = document.getElementById("musicToggle");
    var close = document.getElementById("musicClose");
    var form = document.getElementById("musicConfig");
    var clear = document.getElementById("musicClear");
    var list = document.getElementById("musicList");
    var audio = document.getElementById("musicAudio");
    var status = document.getElementById("musicStatus");
    var urlInput = document.getElementById("musicUrl");
    var userInput = document.getElementById("musicUser");
    var passInput = document.getElementById("musicPass");
    if (!panel || !toggle || !form || !list || !audio) return;
    var MUSIC_KEY = "anran-blog-webdav-music";
    var tracks = [];
    var activeIndex = -1;
    var objectUrl = "";
    function setStatus(text) { if (status) status.textContent = text; }
    function openPanel() { panel.classList.add("open"); panel.setAttribute("aria-hidden", "false"); }
    function closePanel() { panel.classList.remove("open"); panel.setAttribute("aria-hidden", "true"); }
    function normalizeDir(url) { return url.endsWith("/") ? url : url + "/"; }
    function getConfig() {
      return {
        url: normalizeDir((urlInput.value || "").trim()),
        user: (userInput.value || "").trim(),
        pass: passInput.value || ""
      };
    }
    function authHeaders(cfg) {
      var headers = {};
      if (cfg.user || cfg.pass) {
        headers.Authorization = "Basic " + btoa(unescape(encodeURIComponent(cfg.user + ":" + cfg.pass)));
      }
      return headers;
    }
    function saveConfig(cfg) {
      localStorage.setItem(MUSIC_KEY, JSON.stringify(cfg));
    }
    function loadConfig() {
      try {
        var cfg = JSON.parse(localStorage.getItem(MUSIC_KEY) || "{}");
        if (cfg.url) urlInput.value = cfg.url;
        if (cfg.user) userInput.value = cfg.user;
        if (cfg.pass) passInput.value = cfg.pass;
        if (cfg.url) setStatus("已读取本地配置，点击“读取歌单”加载音乐。");
      } catch(e) {}
    }
    function firstByName(el, name) {
      return el.getElementsByTagNameNS("*", name)[0] || el.getElementsByTagName(name)[0];
    }
    function filenameFromHref(href) {
      var clean = href.split("?")[0].replace(/\/$/, "");
      var part = clean.split("/").pop() || "未知曲目";
      try { return decodeURIComponent(part); } catch(e) { return part; }
    }
    function hrefToUrl(baseDir, href) {
      var base = new URL(baseDir);
      if (/^https?:\/\//i.test(href)) return href;
      if (href.charAt(0) === "/") return new URL(href, base.origin).href;
      return new URL(href, baseDir).href;
    }
    function webdavToPublicUrl(url) {
      try {
        var u = new URL(url);
        u.pathname = u.pathname.replace(/^\/dav\//, "/d/");
        return u.href;
      } catch(e) {
        return url;
      }
    }
    function describeFetchError(err) {
      if (!err || err.name !== "TypeError") return err && err.message ? err.message : "播放失败";
      if (location.protocol === "https:" && /^http:\/\//i.test((tracks[activeIndex] || {}).url || "")) {
        return "当前博客是 HTTPS，但音乐源是 HTTP，浏览器会拦截混合内容。请给 OpenList 配 HTTPS，或本地用 HTTP 预览。";
      }
      return "浏览器拦截了音频请求，常见原因是 WebDAV 音频 GET 没有允许跨域，或文件直链需要额外登录。";
    }
    async function fetchAudioViaProxy(track, cfg) {
      var basePath = location.pathname.indexOf("/my-blogs/") === 0 ? "/my-blogs" : "";
      var res = await fetch(basePath + "/music-proxy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          url: track.url,
          user: cfg.user,
          pass: cfg.pass
        })
      });
      if (!res.ok) throw new Error("代理播放失败：" + res.status + " " + res.statusText);
      return await res.blob();
    }
    function renderTracks() {
      if (!tracks.length) {
        list.innerHTML = '<li class="music-empty">没有找到 mp3/flac/wav/ogg/m4a/aac 音频文件</li>';
        return;
      }
      list.innerHTML = tracks.map(function(track, index) {
        return '<li><button type="button" class="music-track' + (index === activeIndex ? ' is-active' : '') + '" data-index="' + index + '">' +
          '<span class="music-track-index">' + String(index + 1).padStart(2, "0") + '</span>' +
          '<span class="music-track-name">' + escapeHtml(track.name) + '</span></button></li>';
      }).join("");
    }
    async function loadWebdav() {
      var cfg = getConfig();
      if (!cfg.url || cfg.url === "/") {
        setStatus("请先填写 WebDAV 目录地址。");
        return;
      }
      saveConfig(cfg);
      setStatus("正在读取 WebDAV 歌单...");
      list.innerHTML = "";
      var headers = authHeaders(cfg);
      headers.Depth = "1";
      headers["Content-Type"] = "application/xml; charset=utf-8";
      var res = await fetch(cfg.url, {
        method: "PROPFIND",
        headers: headers,
        body: '<?xml version="1.0" encoding="utf-8"?><d:propfind xmlns:d="DAV:"><d:prop><d:displayname/><d:getcontenttype/></d:prop></d:propfind>'
      });
      if (!res.ok) throw new Error("WebDAV 读取失败：" + res.status + " " + res.statusText);
      var text = await res.text();
      var doc = new DOMParser().parseFromString(text, "application/xml");
      var responses = Array.prototype.slice.call(doc.getElementsByTagNameNS("*", "response"));
      var audioRe = /\.(mp3|flac|wav|ogg|m4a|aac)$/i;
      tracks = responses.map(function(item) {
        var hrefEl = firstByName(item, "href");
        if (!hrefEl) return null;
        var href = hrefEl.textContent || "";
        var name = filenameFromHref(href);
        if (!audioRe.test(name)) return null;
        var url = hrefToUrl(cfg.url, href);
        return { name: name, url: url, publicUrl: webdavToPublicUrl(url) };
      }).filter(Boolean);
      tracks.sort(function(a, b) { return a.name.localeCompare(b.name, "zh-CN"); });
      activeIndex = -1;
      renderTracks();
      setStatus(tracks.length ? "已加载 " + tracks.length + " 首音乐。" : "目录里没有找到可播放音频。");
    }
    async function playTrack(index) {
      var track = tracks[index];
      if (!track) return;
      activeIndex = index;
      renderTracks();
      setStatus("正在加载：" + track.name);
      var cfg = getConfig();
      try {
        var res = await fetch(track.url, { headers: authHeaders(cfg), mode: "cors" });
        if (!res.ok) throw new Error("音频读取失败：" + res.status + " " + res.statusText);
        var blob = await res.blob();
        if (objectUrl) URL.revokeObjectURL(objectUrl);
        objectUrl = URL.createObjectURL(blob);
        audio.src = objectUrl;
        audio.play().catch(function() {});
        setStatus("正在播放：" + track.name);
      } catch(err) {
        try {
          var proxiedBlob = await fetchAudioViaProxy(track, cfg);
          if (objectUrl) URL.revokeObjectURL(objectUrl);
          objectUrl = URL.createObjectURL(proxiedBlob);
          audio.src = objectUrl;
          audio.play().catch(function() {});
          setStatus("正在播放：" + track.name + "（代理模式）");
        } catch(proxyErr) {
          if (objectUrl) { URL.revokeObjectURL(objectUrl); objectUrl = ""; }
          audio.src = track.publicUrl;
          audio.play().then(function() {
            setStatus("正在播放：" + track.name + "（直链模式）");
          }).catch(function() {
            setStatus(describeFetchError(err) + " 如果不改 OpenList，请用项目里的 serve_blog.py 启动本地代理预览。");
          });
        }
      }
    }
    toggle.addEventListener("click", function() {
      if (panel.classList.contains("open")) closePanel(); else openPanel();
    });
    if (close) close.addEventListener("click", closePanel);
    form.addEventListener("submit", function(e) {
      e.preventDefault();
      loadWebdav().catch(function(err) {
        setStatus(err.message + "。请确认 WebDAV 地址、账号密码和 CORS 设置。");
      });
    });
    if (clear) {
      clear.addEventListener("click", function() {
        localStorage.removeItem(MUSIC_KEY);
        urlInput.value = ""; userInput.value = ""; passInput.value = "";
        tracks = []; activeIndex = -1; audio.removeAttribute("src"); renderTracks();
        setStatus("配置已清空。");
      });
    }
    list.addEventListener("click", function(e) {
      var btn = e.target.closest(".music-track");
      if (!btn) return;
      playTrack(Number(btn.getAttribute("data-index"))).catch(function(err) {
        setStatus(err.message + "。");
      });
    });
    audio.addEventListener("ended", function() {
      if (activeIndex >= 0 && activeIndex + 1 < tracks.length) {
        playTrack(activeIndex + 1).catch(function(err) { setStatus(err.message + "。"); });
      }
    });
    loadConfig();
  }
  initWebdavMusic();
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
