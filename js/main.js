/* Whale Bay Realty — site script (no libraries). */
(function () {
  "use strict";

  var CONFIG = {
    email: "[EMAIL]",
    phone: "0431 557 367",
    tel: "+61431557367"
  };

  var doc = document.documentElement;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var esc = function (s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  };

  var ICONS = {
    bed: '<path d="M3 18.5v-11M3 14.5h18v4M21 14.5v-3a2.5 2.5 0 0 0-2.5-2.5H11v5.5"/><circle cx="7" cy="11.3" r="1.8"/>',
    bath: '<path d="M4 12.5h16v2a4.5 4.5 0 0 1-4.5 4.5h-7A4.5 4.5 0 0 1 4 14.5zM6.5 12.5V6a2 2 0 0 1 3.7-1M7 19l-1 2M17 19l1 2"/>',
    car: '<path d="M4.5 16.5v-4l2-5h11l2 5v4zM4.5 16.5V19M19.5 16.5V19M4.5 12.5h15"/><circle cx="8" cy="14.6" r=".6"/><circle cx="16" cy="14.6" r=".6"/>',
    arrow: '<path d="M4 12h15M13.5 6.5 19 12l-5.5 5.5"/>',
    phone: '<path d="M5.5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 5.2 5.2l1.3-2 4 1.5v3a2 2 0 0 1-2.1 2A16 16 0 0 1 3.5 5.6a2 2 0 0 1 2-2.1z"/>',
    mail: '<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    expand: '<path d="M4.5 9V4.5H9M15 4.5h4.5V9M19.5 15v4.5H15M9 19.5H4.5V15"/>'
  };
  var icon = function (n) {
    return '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + ICONS[n] + "</svg>";
  };

  /* ---------------- mobile navigation ---------------- */
  var toggle = $(".nav-toggle");
  var setNav = function (open) {
    doc.classList.toggle("nav-open", open);
    document.body.classList.toggle("no-scroll", open);
    if (toggle) {
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      var lbl = $(".nt-label", toggle);
      if (lbl) lbl.textContent = open ? "Close menu" : "Menu";
    }
  };
  if (toggle) {
    toggle.addEventListener("click", function () { setNav(!doc.classList.contains("nav-open")); });
    $$("#site-nav a").forEach(function (a) { a.addEventListener("click", function () { setNav(false); }); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && doc.classList.contains("nav-open")) { setNav(false); toggle.focus(); }
    });
    window.addEventListener("resize", function () { if (window.innerWidth >= 900) setNav(false); });
  }

  /* ---------------- listings ---------------- */
  var LISTINGS = Array.isArray(window.LISTINGS) ? window.LISTINGS : [];
  var place = function (l) { return [l.address, l.suburb].filter(Boolean).join(", "); };
  var specs = function (l) {
    var out = [];
    if (l.beds !== "" && l.beds != null) out.push('<li>' + icon("bed") + esc(l.beds) + ' <span class="lbl">bed</span></li>');
    if (l.baths !== "" && l.baths != null) out.push('<li>' + icon("bath") + esc(l.baths) + ' <span class="lbl">bath</span></li>');
    if (l.cars !== "" && l.cars != null) out.push('<li>' + icon("car") + esc(l.cars) + ' <span class="lbl">car</span></li>');
    return '<ul class="specs" aria-label="Bedrooms, bathrooms and car spaces">' + out.join("") + "</ul>";
  };
  var paragraphs = function (t) {
    return String(t || "").split(/\n\s*\n/).map(function (p) { return "<p>" + esc(p.trim()) + "</p>"; }).join("");
  };
  var enquireHref = function (l) {
    var subject = "Enquiry: " + place(l);
    var body = "Hi Trudy,\n\nI'm interested in " + place(l) + (l.price ? " (" + l.price + ")" : "") +
      ". Please contact me with more information or to arrange an inspection.\n\nName:\nPhone:\n";
    return "mailto:" + CONFIG.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  };

  var featured = $("[data-featured]");
  if (featured && LISTINGS.length) {
    var f = LISTINGS[0];
    var firstSentence = String(f.description || "").split(/\n\s*\n/)[0];
    if (firstSentence.length > 220) firstSentence = firstSentence.slice(0, 217).replace(/\s+\S*$/, "") + "…";
    featured.innerHTML =
      '<article class="feature-card reveal">' +
        '<a class="feature-media" href="listings.html#' + esc(f.id) + '" tabindex="-1" aria-hidden="true">' +
          '<img src="' + esc(f.photos && f.photos[0]) + '" width="1400" height="1050" alt="' + esc(f.alt || place(f)) + '" loading="lazy" decoding="async">' +
          (f.status ? '<span class="badge">' + esc(f.status) + "</span>" : "") +
        "</a>" +
        '<div class="feature-body">' +
          '<p class="price">' + esc(f.price) + "</p>" +
          '<h3 class="address">' + esc(f.address) + "</h3>" +
          '<p class="locality">' + esc([f.suburb, "QLD"].filter(Boolean).join(" ")) + "</p>" +
          specs(f) +
          '<p class="excerpt">' + esc(firstSentence) + "</p>" +
          '<div class="btn-row"><a class="btn btn-navy" href="listings.html#' + esc(f.id) + '">View the property ' + icon("arrow") + "</a></div>" +
        "</div>" +
      "</article>";
  }

  var listWrap = $("[data-listings]");
  var lightbox = $(".lightbox");
  if (listWrap) {
    if (!LISTINGS.length) {
      listWrap.innerHTML = '<div class="empty-state"><h2>New listings coming soon</h2><p>Trudy is preparing new properties for the market. Call her on <a href="tel:' + CONFIG.tel + '">' + CONFIG.phone + "</a> to hear about them first.</p></div>";
    } else {
      listWrap.innerHTML = LISTINGS.map(function (l, i) {
        var photos = l.photos || [];
        var thumbs = photos.length > 1 ? '<div class="thumbs" role="list">' + photos.map(function (p, j) {
          return '<button type="button" role="listitem" data-i="' + j + '" aria-label="Show photo ' + (j + 1) + ' of ' + photos.length + '"' + (j === 0 ? ' aria-current="true"' : "") + '><img src="' + esc(p) + '" width="1400" height="1050" alt="" loading="lazy" decoding="async"></button>';
        }).join("") + "</div>" : "";
        var feats = (l.features && l.features.length) ? '<ul class="listing-features">' + l.features.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "";
        var meta = [l.type, l.land ? "Land " + l.land : ""].filter(Boolean).join(" · ");
        return '<article class="listing" id="' + esc(l.id) + '" data-listing="' + i + '">' +
          '<div class="gallery">' +
            '<button class="gallery-main" type="button" aria-label="Open photo gallery for ' + esc(place(l)) + '">' +
              '<img src="' + esc(photos[0]) + '" width="1400" height="1050" alt="' + esc(l.alt || place(l)) + '"' + (i === 0 ? ' fetchpriority="high"' : ' loading="lazy"') + ' decoding="async">' +
              (photos.length ? '<span class="gallery-expand">' + icon("expand") + photos.length + " photos</span>" : "") +
            "</button>" + thumbs +
          "</div>" +
          '<div class="listing-info">' +
            (l.status ? '<p class="tl-place">' + esc(l.status) + "</p>" : "") +
            '<h2>' + esc(l.address) + "</h2>" +
            '<p class="locality">' + esc([l.suburb, "QLD"].filter(Boolean).join(" ")) + (meta ? " · " + esc(meta) : "") + "</p>" +
            '<p class="price">' + esc(l.price) + "</p>" +
            specs(l) +
            '<div class="listing-desc">' + paragraphs(l.description) + "</div>" + feats +
            '<div class="btn-row">' +
              '<a class="btn btn-gold btn-lg" href="' + enquireHref(l) + '">' + icon("mail") + "Enquire about this property</a>" +
              '<a class="btn btn-line btn-lg" href="tel:' + CONFIG.tel + '">' + icon("phone") + "Call Trudy " + CONFIG.phone + "</a>" +
            "</div>" +
          "</div>" +
        "</article>";
      }).join("");

      $$("[data-listing]", listWrap).forEach(function (art) {
        var l = LISTINGS[+art.getAttribute("data-listing")];
        var cur = 0;
        var mainImg = $(".gallery-main img", art);
        var show = function (i) {
          cur = i;
          mainImg.src = l.photos[i];
          $$(".thumbs button", art).forEach(function (b, j) {
            if (j === i) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
          });
        };
        $$(".thumbs button", art).forEach(function (b) {
          b.addEventListener("click", function () { show(+b.getAttribute("data-i")); });
        });
        $(".gallery-main", art).addEventListener("click", function () { openLightbox(l, cur, show); });
      });

      if (location.hash) {
        var target = document.getElementById(location.hash.slice(1));
        if (target) setTimeout(function () { target.scrollIntoView(); }, 60);
      }
    }
  }

  /* ---------------- lightbox (swipe + keys) ---------------- */
  var lb = { list: null, i: 0, sync: null };
  function openLightbox(l, i, sync) {
    if (!lightbox || !l.photos || !l.photos.length) return;
    lb.list = l; lb.sync = sync; setLb(i);
    if (typeof lightbox.showModal === "function") lightbox.showModal(); else lightbox.setAttribute("open", "");
    document.body.classList.add("no-scroll");
    $(".lb-close", lightbox).focus();
  }
  function setLb(i) {
    var n = lb.list.photos.length;
    lb.i = (i + n) % n;
    var img = $(".lb-img", lightbox);
    img.src = lb.list.photos[lb.i];
    img.alt = (lb.list.alt || place(lb.list)) + ", photo " + (lb.i + 1) + " of " + n;
    $(".lb-count", lightbox).textContent = (lb.i + 1) + " / " + n;
    var multi = n > 1;
    $(".lb-prev", lightbox).hidden = !multi;
    $(".lb-next", lightbox).hidden = !multi;
    if (lb.sync) lb.sync(lb.i);
  }
  function closeLb() {
    if (!lightbox) return;
    if (typeof lightbox.close === "function" && lightbox.open) lightbox.close(); else lightbox.removeAttribute("open");
    document.body.classList.remove("no-scroll");
  }
  if (lightbox) {
    $(".lb-prev", lightbox).addEventListener("click", function () { setLb(lb.i - 1); });
    $(".lb-next", lightbox).addEventListener("click", function () { setLb(lb.i + 1); });
    $(".lb-close", lightbox).addEventListener("click", closeLb);
    lightbox.addEventListener("close", function () { document.body.classList.remove("no-scroll"); });
    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox || e.target.classList.contains("lb-frame")) closeLb();
    });
    lightbox.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") setLb(lb.i - 1);
      else if (e.key === "ArrowRight") setLb(lb.i + 1);
    });
    var sx = 0, sy = 0, tracking = false;
    var frame = $(".lb-frame", lightbox);
    frame.addEventListener("touchstart", function (e) {
      if (e.touches.length !== 1) return;
      tracking = true; sx = e.touches[0].clientX; sy = e.touches[0].clientY;
    }, { passive: true });
    frame.addEventListener("touchend", function (e) {
      if (!tracking) return; tracking = false;
      var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) setLb(lb.i + (dx < 0 ? 1 : -1));
      else if (dy > 90 && Math.abs(dy) > Math.abs(dx) * 1.5) closeLb();
    }, { passive: true });
  }

  /* ---------------- mailto forms ---------------- */
  var lastText = "";
  var copyText = function (text, btn) {
    var done = function () {
      var span = $("span", btn);
      if (span) { var old = span.textContent; span.textContent = "Copied"; setTimeout(function () { span.textContent = old; }, 2200); }
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { legacyCopy(text); done(); });
    } else { legacyCopy(text); done(); }
  };
  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.top = "-1000px";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); } catch (e) { /* ignore */ }
    document.body.removeChild(ta);
  }

  $$("form[data-mailto-form]").forEach(function (form) {
    var kind = form.getAttribute("data-mailto-form");
    var card = form.parentNode;
    var success = $(".form-success", card);
    var errorEl = $(".form-error", form);

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var bad = [];
      $$("input, select, textarea", form).forEach(function (el) {
        var field = el.closest(".field");
        var v = el.value.trim();
        var ok = !(el.required && !v) && !(el.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v));
        if (field) field.classList.toggle("invalid", !ok);
        el.setAttribute("aria-invalid", ok ? "false" : "true");
        if (!ok) bad.push(el);
      });
      if (bad.length) {
        errorEl.textContent = "Please check the highlighted fields" + (bad.some(function (b) { return b.type === "email" && b.value.trim(); }) ? ", including a valid email address." : ".");
        errorEl.hidden = false;
        bad[0].focus();
        return;
      }
      errorEl.hidden = true;

      var lines = [];
      $$("input, select, textarea", form).forEach(function (el) {
        var v = el.value.trim();
        if (!v) return;
        var label = $('label[for="' + el.id + '"]', form);
        var name = label ? label.textContent.replace(/\s*\*$/, "").trim() : el.name;
        lines.push(el.tagName === "TEXTAREA" ? "\n" + name + ":\n" + v : name + ": " + v);
      });
      var get = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ""; };
      var subject = kind === "appraisal"
        ? "Free appraisal request: " + [get("Property address"), get("Suburb")].filter(Boolean).join(", ")
        : "Website enquiry from " + get("Name") + (get("Enquiry") ? " (" + get("Enquiry") + ")" : "");
      var intro = kind === "appraisal"
        ? "Hi Trudy,\n\nI would like a free property appraisal. My details:\n\n"
        : "Hi Trudy,\n\n";
      var body = intro + lines.join("\n") + "\n\nSent from the Whale Bay Realty website";
      lastText = "To: " + CONFIG.email + "\nSubject: " + subject + "\n\n" + body;

      window.location.href = "mailto:" + CONFIG.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);

      if (success) {
        setTimeout(function () {
          form.hidden = true;
          success.hidden = false;
          success.focus();
          var top = card.getBoundingClientRect().top + window.pageYOffset - 100;
          if (card.getBoundingClientRect().top < 0) window.scrollTo(0, top);
        }, 400);
      }
    });

    form.addEventListener("input", function (e) {
      var field = e.target.closest(".field");
      if (field && field.classList.contains("invalid") && e.target.value.trim()) field.classList.remove("invalid");
    });

    var copyBtn = success && $("[data-copy]", success);
    if (copyBtn) copyBtn.addEventListener("click", function () { copyText(lastText, copyBtn); });
  });

  /* ?suburb= preselect on the appraisal form */
  var suburbSel = $("#f-suburb");
  if (suburbSel) {
    var q = new URLSearchParams(location.search).get("suburb");
    if (q) {
      q = q.replace(/\+/g, " ").trim().toLowerCase();
      $$("option", suburbSel).forEach(function (o) { if (o.value.toLowerCase() === q) suburbSel.value = o.value; });
    }
  }

  /* ---------------- header shadow and photo parallax ---------------- */
  var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var heroBg = reduceMotion ? null : $(".hero-bg");
  var parallax = reduceMotion ? [] : $$("[data-parallax] img");
  var ticking = false;
  var onScroll = function () {
    ticking = false;
    var y = window.pageYOffset || 0, vh = window.innerHeight;
    doc.classList.toggle("scrolled", y > 8);
    if (heroBg && y < vh * 1.5) heroBg.style.transform = "translate3d(0," + (y * 0.16).toFixed(1) + "px,0)";
    parallax.forEach(function (img) {
      var r = img.parentNode.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
      img.style.transform = "translate3d(0," + (-90 * p).toFixed(1) + "px,0)";
    });
  };
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; window.requestAnimationFrame(onScroll); }
  }, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------------- reveal on scroll ---------------- */
  var reveals = $$(".reveal");
  var showAll = function () { reveals.forEach(function (el) { el.classList.add("in"); }); };
  if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    showAll();
  } else {
    // stagger siblings slightly
    reveals.forEach(function (el) {
      var sibs = $$(":scope > .reveal", el.parentNode);
      var idx = sibs.indexOf(el);
      if (idx > 0) el.style.transitionDelay = Math.min(idx, 4) * 90 + "ms";
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
    // safety net: never leave content hidden (hidden tabs, print, odd browsers)
    setTimeout(function () {
      reveals.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight && r.bottom > 0) el.classList.add("in");
      });
    }, 1500);
    window.addEventListener("beforeprint", showAll);
  }
})();
