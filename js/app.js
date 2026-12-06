(function () {
  "use strict";

  var CONTACT_EMAIL = "supernaturalpowers047@gmail.com";
  var STORAGE_KEY = "portfolio-lang";
  var LANGS = ["kk", "ru", "en"];
  var currentLang = "en";

  function getDict(lang) {
    return window.I18N && window.I18N[lang];
  }

  function readStorage() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function writeStorage(lang) {
    try {
      localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {
      /* storage unavailable: language just won't persist */
    }
  }

  function langFromUrl() {
    var value = new URLSearchParams(window.location.search).get("lang");
    return value && LANGS.indexOf(value) !== -1 ? value : null;
  }

  function browserLang() {
    var candidates = navigator.languages || [navigator.language || ""];
    for (var i = 0; i < candidates.length; i++) {
      var code = String(candidates[i] || "").toLowerCase();
      if (code.indexOf("kk") === 0) return "kk";
      if (code.indexOf("ru") === 0) return "ru";
      if (code.indexOf("en") === 0) return "en";
    }
    return "en";
  }

  function detectLang() {
    return langFromUrl() || readStorage() || browserLang();
  }

  function applyText(dict) {
    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var key = nodes[i].getAttribute("data-i18n");
      if (typeof dict[key] === "string") {
        nodes[i].textContent = dict[key];
      }
    }
  }

  function applyAttrs(dict) {
    var nodes = document.querySelectorAll("[data-i18n-attr]");
    for (var i = 0; i < nodes.length; i++) {
      var pairs = nodes[i].getAttribute("data-i18n-attr").split(";");
      for (var j = 0; j < pairs.length; j++) {
        var pair = pairs[j].trim().split(":");
        if (pair.length === 2 && typeof dict[pair[1]] === "string") {
          nodes[i].setAttribute(pair[0], dict[pair[1]]);
        }
      }
    }
  }

  function applyLang(lang) {
    var dict = getDict(lang);
    if (!dict) return;
    currentLang = lang;

    document.documentElement.setAttribute("lang", lang);
    if (typeof dict["meta.title"] === "string") {
      document.title = dict["meta.title"];
    }
    var metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc && typeof dict["meta.description"] === "string") {
      metaDesc.setAttribute("content", dict["meta.description"]);
    }

    applyText(dict);
    applyAttrs(dict);

    for (var i = 0; i < LANGS.length; i++) {
      var btn = document.querySelector('[data-testid="lang-' + LANGS[i] + '"]');
      if (btn) {
        btn.setAttribute("aria-pressed", LANGS[i] === lang ? "true" : "false");
      }
    }

    writeStorage(lang);
  }

  function initLangSwitch() {
    LANGS.forEach(function (lang) {
      var btn = document.querySelector('[data-testid="lang-' + lang + '"]');
      if (!btn) return;
      btn.addEventListener("click", function () {
        if (lang === currentLang) return;
        var scrollY = window.scrollY;
        applyLang(lang);
        window.scrollTo(0, scrollY);
      });
    });
  }

  function closeMenu() {
    var nav = document.getElementById("nav");
    var btn = document.querySelector('[data-testid="menu"]');
    if (nav && nav.classList.contains("open")) {
      nav.classList.remove("open");
      document.documentElement.classList.remove("menu-open");
      if (btn) btn.setAttribute("aria-expanded", "false");
    }
  }

  function initMenu() {
    var btn = document.querySelector('[data-testid="menu"]');
    var nav = document.getElementById("nav");
    if (!btn || !nav) return;

    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      document.documentElement.classList.toggle("menu-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeMenu();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("open")) {
        closeMenu();
        btn.focus();
      }
    });
  }

  function initReveal() {
    var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced || !("IntersectionObserver" in window)) return;

    document.documentElement.classList.add("js-reveal");
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );

    var els = document.querySelectorAll(".reveal");
    for (var i = 0; i < els.length; i++) {
      observer.observe(els[i]);
    }
  }

  function initActiveNav() {
    var links = document.querySelectorAll("#nav a[href^='#']");
    var sections = document.querySelectorAll("[data-section]");
    if (!links.length || !("IntersectionObserver" in window)) return;
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          for (var i = 0; i < links.length; i++) {
            var on = links[i].getAttribute("href") === "#" + entry.target.id;
            links[i].classList.toggle("active", on);
            if (on) links[i].setAttribute("aria-current", "true");
            else links[i].removeAttribute("aria-current");
          }
        });
      },
      { rootMargin: "-45% 0px -50% 0px" }
    );
    for (var j = 0; j < sections.length; j++) observer.observe(sections[j]);
  }

  function setError(input, errorEl, hasError) {
    input.setAttribute("aria-invalid", hasError ? "true" : "false");
    errorEl.hidden = !hasError;
  }

  function initForm() {
    var form = document.getElementById("contact-form");
    if (!form) return;

    var fields = [
      {
        input: document.getElementById("f-name"),
        error: document.getElementById("name-error"),
        valid: function (v) { return v.length >= 2 && v.length <= 60; }
      },
      {
        input: document.getElementById("f-email"),
        error: document.getElementById("email-error"),
        valid: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); }
      },
      {
        input: document.getElementById("f-message"),
        error: document.getElementById("message-error"),
        valid: function (v) { return v.length >= 10 && v.length <= 1000; }
      }
    ];

    fields.forEach(function (field) {
      field.input.addEventListener("input", function () {
        setError(field.input, field.error, false);
      });
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var allValid = true;

      fields.forEach(function (field) {
        var ok = field.valid(field.input.value.trim());
        setError(field.input, field.error, !ok);
        if (!ok) allValid = false;
      });

      if (!allValid) return;

      var dict = getDict(currentLang) || {};
      var name = fields[0].input.value.trim();
      var email = fields[1].input.value.trim();
      var message = fields[2].input.value.trim();
      var subject = typeof dict["contact.subject"] === "string" ? dict["contact.subject"] : "Message";
      var body = name + " <" + email + ">\n\n" + message;

      window.location.href =
        "mailto:" + CONTACT_EMAIL +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);

      var success = document.getElementById("form-success");
      if (success) success.hidden = false;
      form.reset();
    });
  }

  applyLang(detectLang());
  initLangSwitch();
  initMenu();
  initReveal();
  initActiveNav();
  initForm();
})();
