(function () {
  var root = document.querySelector("[data-guided]");
  if (!root) return;
  var sections = Array.prototype.slice.call(root.querySelectorAll(".q-section"));
  var host = root.querySelector("[data-sheet-sections]");
  var fold = root.querySelector("[data-sheet-fold]");
  var back = root.querySelector("[data-section-back]");
  var next = root.querySelector("[data-section-next]");
  /* Keep in sync with the side-by-side rule in forms.css. */
  var wide = window.matchMedia("(min-width: 760px)");
  function syncFold() {
    if (fold && wide.matches) fold.open = true;
  }
  syncFold();
  wide.addEventListener("change", syncFold);

  function textOf(node) {
    var span = node.querySelector(":scope > span");
    if (span) return span.textContent.replace(/\s+/g, " ").trim();
    var legend = node.querySelector("legend");
    if (legend) return legend.textContent.replace(/\s+/g, " ").trim();
    return "";
  }

  function valueOf(node) {
    var bits = [];
    node.querySelectorAll("input, select, textarea").forEach(function (el) {
      if (el.type === "hidden" || el.name === "_honey") return;
      if (el.type === "radio" || el.type === "checkbox") {
        if (el.checked) {
          var label = el.closest("label");
          var shown = label ? label.textContent.replace(/\s+/g, " ").trim() : el.value;
          bits.push(shown);
        }
        return;
      }
      if ((el.value || "").trim()) bits.push(el.value.trim());
    });
    return bits.join(", ");
  }

  sections.forEach(function (section, index) {
    if (!host) return;
    var block = document.createElement("section");
    block.className = "sheet-sec";
    block.setAttribute("data-preview", String(index));
    var heading = section.querySelector("h2");
    var h = document.createElement("h3");
    h.textContent = heading ? heading.textContent.trim() : "";
    block.appendChild(h);
    section.querySelectorAll("label.f, fieldset, label.agree, label.checkline").forEach(function (field) {
      var row = document.createElement("p");
      row.className = "sheet-line";
      var name = document.createElement("span");
      name.textContent = textOf(field);
      var val = document.createElement("span");
      val.className = "sheet-value";
      row.appendChild(name);
      row.appendChild(document.createTextNode(" "));
      row.appendChild(val);
      block.appendChild(row);
      field.querySelectorAll("input, select, textarea").forEach(function (el) {
        el.addEventListener("input", function () { val.textContent = valueOf(field); });
        el.addEventListener("change", function () { val.textContent = valueOf(field); });
      });
    });
    host.appendChild(block);
  });

  var form = root.querySelector("form");
  var panel = root.querySelector(".guided-ask") || root.querySelector(".paper");
  var paper = root.querySelector(".paper");
  var moves = root.querySelector(".guided-moves");
  var submit = form ? form.querySelector('button[type="submit"]') : null;
  var es = document.documentElement.lang === "es";
  var current = 0;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var showRegion = function () {};

  function sectionTitle(section) {
    var custom = section.getAttribute("data-step-label");
    if (custom) return custom.replace(/\s+/g, " ").trim();
    var heading = section.querySelector("h2");
    if (heading) return heading.textContent.replace(/\s+/g, " ").trim();
    var label = section.querySelector("label.f > span, label > span");
    if (label) return label.textContent.replace("*", "").replace(/\s+/g, " ").trim();
    return es ? "Paso" : "Step";
  }

  function setActive(index) {
    sections.forEach(function (section, i) {
      var on = i === index;
      section.classList.toggle("is-active", on);
      section.classList.toggle("is-current", on);
    });
    root.querySelectorAll(".sheet-sec").forEach(function (section) {
      section.classList.toggle("is-active", section.getAttribute("data-preview") === String(index));
    });
  }

  var steps = document.createElement("div");
  steps.className = "steps";
  steps.setAttribute("role", "list");
  steps.setAttribute("aria-label", es ? "Pasos" : "Steps");
  var count = document.createElement("p");
  count.className = "step-count";
  count.setAttribute("aria-live", "polite");
  var bar = document.createElement("div");
  bar.className = "step-progress";
  bar.setAttribute("role", "progressbar");
  bar.setAttribute("aria-valuemin", "1");
  bar.setAttribute("aria-valuemax", String(sections.length || 1));
  var fill = document.createElement("span");
  bar.appendChild(fill);
  sections.forEach(function (section, index) {
    var item = document.createElement("button");
    item.type = "button";
    item.textContent = sectionTitle(section);
    item.setAttribute("role", "listitem");
    item.addEventListener("click", function () {
      if (index < current) show(index);
    });
    steps.appendChild(item);
  });
  var officeGate = root.querySelector(".office-gate");
  if (officeGate && officeGate.parentNode) {
    var afterGate = officeGate.nextSibling;
    officeGate.parentNode.insertBefore(count, afterGate);
    officeGate.parentNode.insertBefore(bar, afterGate);
    officeGate.parentNode.insertBefore(steps, afterGate);
  } else if (paper) {
    paper.insertBefore(steps, paper.firstChild);
    paper.insertBefore(bar, paper.firstChild);
    paper.insertBefore(count, paper.firstChild);
  }

  function paintSteps() {
    var buttons = steps.querySelectorAll("button");
    buttons.forEach(function (item, index) {
      var on = index === current;
      var done = index < current;
      item.classList.toggle("on", on);
      item.disabled = !done && !on;
      if (on) item.setAttribute("aria-current", "step");
      else item.removeAttribute("aria-current");
      item.tabIndex = done || on ? 0 : -1;
    });
    var stepNumber = current + 1;
    count.textContent = es
      ? "Paso " + stepNumber + " de " + sections.length
      : "Step " + stepNumber + " of " + sections.length;
    bar.setAttribute("aria-valuenow", String(stepNumber));
    bar.setAttribute("aria-valuemax", String(sections.length || 1));
    fill.style.width = (sections.length ? Math.round((stepNumber / sections.length) * 100) : 0) + "%";
    if (back) back.disabled = current === 0;
    if (next && submit) {
      next.textContent = current === sections.length - 1
        ? submit.textContent.trim()
        : (es ? "Siguiente" : "Next");
    }
    var section = sections[current];
    if (moves && section) section.appendChild(moves);
  }

  function headingOf(section) {
    var heading = section.querySelector("h2");
    if (!heading) heading = section;
    if (!heading.hasAttribute("tabindex")) heading.setAttribute("tabindex", "-1");
    return heading;
  }

  function scrollToFormTop() {
    var anchor = root.querySelector(".form-fill-prompt") || panel || root;
    var header = document.querySelector(".site-header");
    var headerH = header ? Math.ceil(header.getBoundingClientRect().height) : 0;
    var top = anchor.getBoundingClientRect().top + window.scrollY - headerH - 8;
    window.scrollTo({ top: Math.max(0, top), behavior: reduce ? "auto" : "smooth" });
  }

  function show(index) {
    current = index;
    setActive(index);
    paintSteps();
    scrollToFormTop();
    var heading = headingOf(sections[index]);
    if (heading && heading.focus) heading.focus({ preventScroll: true });
    showRegion(index);
  }

  function invalidField(section) {
    var fields = section.querySelectorAll("input, select, textarea");
    for (var i = 0; i < fields.length; i++) {
      var el = fields[i];
      if (el.disabled || el.type === "hidden" || el.name === "_honey") continue;
      if (!el.checkValidity()) return el;
    }
    return null;
  }

  steps.addEventListener("keydown", function (event) {
    if (event.key !== "ArrowRight" && event.key !== "ArrowLeft") return;
    var buttons = Array.prototype.slice.call(steps.querySelectorAll("button"));
    var index = buttons.indexOf(document.activeElement);
    if (index < 0) return;
    event.preventDefault();
    var step = event.key === "ArrowRight" ? 1 : -1;
    var nextButton = buttons[index + step];
    if (nextButton) nextButton.focus();
  });

  if (form) {
    form.addEventListener("submit", function (event) {
      for (var i = 0; i < sections.length; i++) {
        var field = invalidField(sections[i]);
        if (!field) continue;
        event.preventDefault();
        event.stopImmediatePropagation();
        show(i);
        field.reportValidity();
        field.focus();
        return;
      }
    }, true);
  }

  if (back) back.addEventListener("click", function () {
    if (current > 0) show(current - 1);
  });
  if (next) next.addEventListener("click", function () {
    var field = invalidField(sections[current]);
    if (field) {
      field.reportValidity();
      field.focus();
      return;
    }
    if (current < sections.length - 1) {
      show(current + 1);
      return;
    }
    if (form && form.requestSubmit) form.requestSubmit();
    else if (form) form.submit();
  });

  root.classList.add("is-stepped");
  showRegion = mountPaperPreview(root, form, es, reduce);

  var officeField = form ? form.querySelector('[name="office"]') : null;
  function officeReady() {
    if (!root.hasAttribute("data-office-gate")) return true;
    return !!(officeField && (officeField.value || "").trim());
  }
  function syncOfficeGate() {
    var ready = officeReady();
    steps.hidden = !ready;
    count.hidden = !ready;
    bar.hidden = !ready;
    if (moves) moves.hidden = !ready;
    if (!ready) {
      sections.forEach(function (section) {
        section.classList.remove("is-current");
        section.classList.remove("is-active");
      });
      delete root.dataset.gateOpened;
      return;
    }
    if (!root.dataset.gateOpened && sections.length) {
      root.dataset.gateOpened = "1";
      show(0);
    }
  }
  if (root.hasAttribute("data-office-gate")) {
    if (officeField) officeField.addEventListener("change", syncOfficeGate);
    syncOfficeGate();
  } else if (sections.length) {
    setActive(0);
    paintSteps();
    showRegion(current);
  }

  function mountPaperPreview(root, form, es, reduce) {
    var catalog = window.FORM_PREVIEW;
    if (!catalog || !form) return function () {};
    var kind = form.id === "new-patient-form" ? "new-patient" : form.id === "membership-form" ? "membership" : "";
    var pack = kind && catalog[kind] && catalog[kind][es ? "es" : "en"];
    var imgs = Array.prototype.slice.call(root.querySelectorAll(".pdf-page"));
    if (!pack || !imgs.length) return function () {};
    var preview = root.querySelector(".guided-preview");
    var sheets = imgs.map(function (img) {
      var sheet = document.createElement("div");
      sheet.className = "pdf-sheet";
      img.parentNode.insertBefore(sheet, img);
      sheet.appendChild(img);
      return sheet;
    });
    var mark = document.createElement("div");
    mark.className = "pdf-mark";
    mark.setAttribute("aria-hidden", "true");
    mark.hidden = true;
    var inks = [];
    Object.keys(pack.fields).forEach(function (name) {
      readSpec(pack.fields[name]).forEach(function (item) {
        var sheet = sheets[item.box[0]];
        if (!sheet) return;
        var el = document.createElement("div");
        var markMode = item.mode === "mark" || item.mode === "choice";
        el.className = "pdf-ink" + (item.mode === "script" ? " is-script" : "") + (markMode ? " is-mark" : "");
        el.setAttribute("aria-hidden", "true");
        placeInk(el, item);
        sheet.appendChild(el);
        inks.push({ name: name, item: item, el: el });
      });
    });

    function readSpec(spec) {
      if (Array.isArray(spec)) return [{ box: spec, mode: "text" }];
      if (spec.script) return [{ box: spec.script, mode: "script" }];
      if (spec.mark) return [{ box: spec.mark, mode: "mark" }];
      if (spec.choices) {
        return Object.keys(spec.choices).map(function (value) {
          return { box: spec.choices[value], mode: "choice", value: value };
        });
      }
      return [];
    }

    function placeInk(el, item) {
      var box = item.box;
      var x = box[1];
      var y = box[2];
      var w = box[3];
      var h = box[4];
      if (item.mode === "text" || item.mode === "script") {
        h = 0.017;
        y = box[2] - h;
      }
      el.style.left = (x * 100) + "%";
      el.style.top = (y * 100) + "%";
      el.style.width = (w * 100) + "%";
      el.style.height = (h * 100) + "%";
    }

    function inkText(name, item) {
      var nodes = form.querySelectorAll('[name="' + name + '"]');
      if (!nodes.length) return "";
      if (item.mode === "mark") return nodes[0].checked ? "X" : "";
      if (item.mode === "choice") {
        var chosen = "";
        nodes.forEach(function (node) { if (node.checked) chosen = node.value; });
        return chosen === item.value ? "X" : "";
      }
      return (nodes[0].value || "").replace(/\s+/g, " ").trim();
    }

    function paintInks(name) {
      inks.forEach(function (entry) {
        if (name && entry.name !== name) return;
        entry.el.textContent = inkText(entry.name, entry.item);
      });
    }

    var shownPage = 0;
    var pageNav = document.createElement("div");
    pageNav.className = "pdf-page-nav";
    var previousPage = document.createElement("button");
    var nextPage = document.createElement("button");
    var pageLabel = document.createElement("span");
    previousPage.type = nextPage.type = "button";
    previousPage.textContent = es ? "Anterior" : "Previous";
    nextPage.textContent = es ? "Siguiente" : "Next";
    previousPage.setAttribute("aria-label", es ? "Página anterior de la vista previa" : "Previous preview page");
    nextPage.setAttribute("aria-label", es ? "Página siguiente de la vista previa" : "Next preview page");
    pageLabel.setAttribute("aria-live", "polite");
    pageNav.append(previousPage, pageLabel, nextPage);
    if (preview && sheets.length > 1) preview.appendChild(pageNav);

    function showPage(index) {
      if (!sheets[index]) return;
      shownPage = index;
      sheets.forEach(function (sheet, i) {
        sheet.classList.toggle("is-preview-page", i === index);
        var ratio = Number(imgs[i].getAttribute("width")) / Number(imgs[i].getAttribute("height"));
        if (ratio > 0) sheet.style.setProperty("--preview-ratio", String(ratio));
      });
      pageLabel.textContent = es ? "Página " + (index + 1) + " de " + sheets.length : "Page " + (index + 1) + " of " + sheets.length;
      previousPage.disabled = index === 0;
      nextPage.disabled = index === sheets.length - 1;
      if (preview) preview.scrollTop = 0;
    }
    previousPage.addEventListener("click", function () { showPage(shownPage - 1); });
    nextPage.addEventListener("click", function () { showPage(shownPage + 1); });
    showPage(0);

    form.addEventListener("input", function (event) {
      if (event.target && event.target.name) paintInks(event.target.name);
    });
    form.addEventListener("change", function (event) {
      if (event.target && event.target.name) paintInks(event.target.name);
    });
    paintInks();

    return function (index) {
      var region = pack.sections[index];
      if (!region || !sheets[region[0]]) {
        mark.hidden = true;
        return;
      }
      showPage(region[0]);
      mark.hidden = false;
      sheets[region[0]].appendChild(mark);
      mark.style.left = (region[1] * 100) + "%";
      mark.style.top = (region[2] * 100) + "%";
      mark.style.width = (region[3] * 100) + "%";
      mark.style.height = (region[4] * 100) + "%";
    };
  }
})();
