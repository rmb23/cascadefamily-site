(function () {
  var toggle = document.querySelector(".menu-toggle");
  var panel = document.getElementById("site-nav");
  if (toggle && panel) {
    toggle.addEventListener("click", function () {
      var open = panel.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    panel.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        panel.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") {
        panel.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        closeSubs();
      }
    });
  }

  function closeSubs() {
    document.querySelectorAll(".nav-item.open").forEach(function (item) {
      item.classList.remove("open");
      var btn = item.querySelector(":scope > .nav-sub-toggle");
      if (btn) btn.setAttribute("aria-expanded", "false");
    });
  }

  document.querySelectorAll(".nav-sub-toggle").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".nav-item");
      if (!item) return;
      var open = !item.classList.contains("open");
      var parent = item.parentElement;
      if (parent) {
        parent.querySelectorAll(":scope > .nav-item.open").forEach(function (sib) {
          if (sib === item) return;
          sib.classList.remove("open");
          var sibBtn = sib.querySelector(":scope > .nav-sub-toggle");
          if (sibBtn) sibBtn.setAttribute("aria-expanded", "false");
        });
      }
      item.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  var dialog = document.getElementById("call-chooser");
  if (dialog && typeof dialog.showModal === "function") {
    document.querySelectorAll("[data-open-call]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        dialog.showModal();
      });
    });
    dialog.querySelectorAll("[data-close-call]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        dialog.close();
      });
    });
    document.querySelectorAll('a[href="#call"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        dialog.showModal();
      });
    });
  }

  var filter = document.querySelector("[data-filter]");
  if (filter) {
    var items = document.querySelectorAll("[data-filter-item]");
    filter.addEventListener("input", function () {
      var q = filter.value.trim().toLowerCase();
      items.forEach(function (item) {
        var hay = (item.getAttribute("data-filter-item") || "").toLowerCase();
        item.hidden = q.length > 0 && hay.indexOf(q) === -1;
      });
    });
  }

  document.querySelectorAll(".paper .q input[type=radio], .paper .qrow input[type=radio]").forEach(function (r) {
    r.addEventListener("change", function () {
      var row = r.closest(".q, .qrow");
      if (!row) return;
      var yes = row.querySelector('input[value="yes"]');
      row.classList.toggle("yes", !!(yes && yes.checked));
    });
  });
  document.querySelectorAll(".paper [data-rp] input[type=radio]").forEach(function (r) {
    r.addEventListener("change", function () {
      var box = document.querySelector(".paper [data-rp-fields]");
      var no = document.querySelector('.paper [data-rp] input[value="no"]');
      if (box && no) box.style.display = no.checked ? "block" : "none";
    });
  });
  document.querySelectorAll(".paper canvas.sigc").forEach(function (c) {
    var ratio = window.devicePixelRatio || 1;
    function size() {
      var rect = c.getBoundingClientRect();
      c.width = Math.max(1, rect.width) * ratio;
      c.height = Math.max(1, rect.height) * ratio;
      var ctx = c.getContext("2d");
      ctx.scale(ratio, ratio);
      ctx.lineWidth = 2.2;
      ctx.lineCap = "round";
      ctx.strokeStyle = "#222";
      c._ctx = ctx;
    }
    size();
    var ctx = c.getContext("2d");
    var drawing = false;
    function point(e) {
      var b = c.getBoundingClientRect();
      return [e.clientX - b.left, e.clientY - b.top];
    }
    c.addEventListener("pointerdown", function (e) {
      drawing = true;
      var p = point(e);
      ctx.beginPath();
      ctx.moveTo(p[0], p[1]);
      var hint = c.closest(".pad").querySelector(".hint");
      if (hint) hint.style.display = "none";
      c.setPointerCapture(e.pointerId);
    });
    c.addEventListener("pointermove", function (e) {
      if (!drawing) return;
      var p = point(e);
      ctx.lineTo(p[0], p[1]);
      ctx.stroke();
    });
    c.addEventListener("pointerup", function () { drawing = false; });
    c.addEventListener("pointercancel", function () { drawing = false; });
    var clearBtn = c.closest(".sig").querySelector("button");
    if (clearBtn) {
      clearBtn.addEventListener("click", function () {
        ctx.clearRect(0, 0, c.width, c.height);
        var hint = c.closest(".pad").querySelector(".hint");
        if (hint) hint.style.display = "block";
      });
    }
  });
  document.querySelectorAll(".paper form[data-next]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var next = f.getAttribute("data-next");
      if (next) window.location.href = next;
    });
  });

  document.querySelectorAll(".office-pick").forEach(function (pick) {
    var btn = pick.querySelector(".pick-toggle");
    var list = pick.querySelector(".office-list");
    if (!btn || !list) return;
    btn.hidden = false;
    list.hidden = true;
    btn.setAttribute("aria-expanded", "false");
    btn.addEventListener("click", function () {
      var willOpen = btn.getAttribute("aria-expanded") !== "true";
      document.querySelectorAll(".office-pick").forEach(function (other) {
        var otherBtn = other.querySelector(".pick-toggle");
        var otherList = other.querySelector(".office-list");
        if (!otherBtn || !otherList) return;
        otherBtn.setAttribute("aria-expanded", "false");
        otherList.hidden = true;
      });
      if (willOpen) {
        btn.setAttribute("aria-expanded", "true");
        list.hidden = false;
        var first = list.querySelector("a");
        if (first) first.focus();
      }
    });
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    document.querySelectorAll(".office-pick").forEach(function (pick) {
      var btn = pick.querySelector(".pick-toggle");
      var list = pick.querySelector(".office-list");
      if (!btn || !list || btn.getAttribute("aria-expanded") !== "true") return;
      btn.setAttribute("aria-expanded", "false");
      list.hidden = true;
      btn.focus();
    });
  });

  var hoursTile = document.querySelector("[data-hours-tile]");
  if (hoursTile) {
    var open = officeOpen(new Date());
    if (open === true) hoursTile.classList.add("is-open");
    if (open === false) hoursTile.classList.add("is-closed");
  }

  var messageReturn = null;

  function applyEmmaTask(panel, text, account) {
    var message = panel.querySelector('[name="message"]');
    if (message && text) message.value = text;
    panel.querySelectorAll("[data-emma-fill]").forEach(function (chip) {
      var on = !!text && chip.getAttribute("data-emma-fill") === text;
      chip.setAttribute("aria-pressed", on ? "true" : "false");
    });
    var note = panel.querySelector("[data-emma-account-note]");
    if (note) note.hidden = !account;
  }

  function openMessage(emergency, opener) {
    var panel = document.getElementById("message-emma");
    if (!panel) return;
    messageReturn = opener || document.activeElement;
    var text = opener && opener.getAttribute("data-emma-text");
    applyEmmaTask(panel, text, !!(opener && opener.hasAttribute("data-emma-account")));
    var box = panel.querySelector('[name="emergency"]');
    if (box && emergency) box.checked = true;
    if (typeof panel.showModal === "function") {
      if (!panel.open) panel.showModal();
    } else if (panel.tagName === "DIALOG") {
      panel.open = true;
    } else {
      panel.scrollIntoView({ block: "nearest" });
    }
    var message = panel.querySelector('[name="message"]');
    var chip = panel.querySelector(".emma-chip");
    var focusTarget = text ? message : chip;
    if (focusTarget) focusTarget.focus();
  }

  if (new URLSearchParams(location.search).get("emergency") === "yes") openMessage(true);

  document.querySelectorAll("[data-open-message]").forEach(function (link) {
    link.addEventListener("click", function (event) {
      if (!document.getElementById("message-emma")) return;
      event.preventDefault();
      openMessage(link.hasAttribute("data-emergency"), link);
    });
  });

  var emmaPanel = document.getElementById("message-emma");
  if (emmaPanel) {
    emmaPanel.querySelectorAll("[data-emma-fill]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        applyEmmaTask(emmaPanel, chip.getAttribute("data-emma-fill"), false);
        var message = emmaPanel.querySelector('[name="message"]');
        if (message) message.focus();
      });
    });
    if (emmaPanel.tagName === "DIALOG") {
      emmaPanel.addEventListener("close", function () {
        var back = messageReturn;
        messageReturn = null;
        if (back && typeof back.focus === "function") back.focus();
      });
    }
  }

  var messageForm = document.getElementById("message-form");
  if (messageForm) {
    messageForm.addEventListener("submit", function (event) {
      var office = messageForm.querySelector('[name="office"]');
      if (office && !(office.value || "").trim()) {
        event.preventDefault();
        if (office.reportValidity) office.reportValidity();
        office.focus();
        return;
      }
      var last = (messageForm.last_name.value || "").trim();
      var first = (messageForm.first_name.value || "").trim();
      var who = last && first ? last + ", " + first : (last || first);
      var subject = messageForm.querySelector('[name="_subject"]');
      if (subject) subject.value = who ? "Website Message - [" + who + "]" : "Website Message";
    });
  }

  function officeOpen(date) {
    try {
      var fmt = new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        weekday: "short",
        hour: "2-digit",
        minute: "2-digit",
        hourCycle: "h23"
      });
      var map = {};
      fmt.formatToParts(date).forEach(function (part) { map[part.type] = part.value; });
      var hour = Number(map.hour);
      if (hour === 24) hour = 0;
      var minutes = hour * 60 + Number(map.minute);
      var sets = {
        standard: { Mon: [8 * 60, 17 * 60], Tue: [7 * 60, 19 * 60], Wed: [7 * 60, 19 * 60], Thu: [7 * 60, 19 * 60], Fri: [7 * 60, 14 * 60] },
        "spanish-fork": { Mon: [8 * 60, 17 * 60], Tue: [8 * 60, 19 * 60], Wed: [8 * 60, 19 * 60], Thu: [7 * 60, 17 * 60], Fri: [7 * 60, 14 * 60] }
      };
      var windows = sets[officeOpen.schedule || "standard"] || sets.standard;
      var win = windows[map.weekday];
      if (!win) return false;
      return minutes >= win[0] && minutes < win[1];
    } catch (err) {
      return null;
    }
  }

  document.querySelectorAll("[data-close-message]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var panel = document.getElementById("message-emma");
      if (panel && panel.close) panel.close();
    });
  });
  document.querySelectorAll("[data-hours-chip]").forEach(function (chip) {
    officeOpen.schedule = chip.getAttribute("data-schedule") || "standard";
    var open = officeOpen(new Date());
    if (open === null) return;
    chip.textContent = open ? (chip.getAttribute("data-open") || "Open now") : (chip.getAttribute("data-closed") || "Closed");
  });
  document.querySelectorAll("[data-unmute]").forEach(function (btn) {
    var video = btn.parentElement.querySelector("video");
    if (!video) return;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) {
      video.removeAttribute("autoplay");
      video.pause();
    }
    btn.addEventListener("click", function () {
      video.muted = !video.muted;
      if (!video.muted) video.play();
      btn.setAttribute("aria-pressed", video.muted ? "false" : "true");
      btn.textContent = video.muted ? (document.documentElement.lang === "es" ? "Activar sonido" : "Sound on") : (document.documentElement.lang === "es" ? "Silenciar" : "Sound off");
    });
  });
  document.addEventListener("focusin", function (event) {
    if (event.target.matches && event.target.matches("input, textarea, select")) document.body.classList.add("input-focus");
  });
  document.addEventListener("focusout", function () {
    document.body.classList.remove("input-focus");
  });

  var igRoot = document.querySelector("[data-ig-gallery]");
  if (igRoot) {
    function processInstagram() {
      if (window.instgrm && window.instgrm.Embeds) window.instgrm.Embeds.process();
    }
    function loadInstagram() {
      var existing = document.querySelector('script[data-ig-embed="1"]');
      if (existing) {
        if (window.instgrm) processInstagram();
        else existing.addEventListener("load", processInstagram);
        return;
      }
      var script = document.createElement("script");
      script.async = true;
      script.src = "https://www.instagram.com/embed.js";
      script.setAttribute("data-ig-embed", "1");
      script.onload = processInstagram;
      document.body.appendChild(script);
    }
    if (!("IntersectionObserver" in window)) loadInstagram();
    else {
      var igWatch = new IntersectionObserver(function (entries) {
        if (entries.some(function (entry) { return entry.isIntersecting; })) {
          loadInstagram();
          igWatch.disconnect();
        }
      }, {rootMargin: "240px"});
      igWatch.observe(igRoot);
    }
  }
})();
