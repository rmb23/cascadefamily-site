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
})();
