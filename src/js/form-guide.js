(function () {
  var root = document.querySelector("[data-guided]");
  if (!root) return;
  var sections = Array.prototype.slice.call(root.querySelectorAll(".q-section"));
  var host = root.querySelector("[data-sheet-sections]");
  var fold = root.querySelector("[data-sheet-fold]");
  var back = root.querySelector("[data-section-back]");
  var next = root.querySelector("[data-section-next]");
  var wide = window.matchMedia("(min-width: 960px)");
  if (fold) fold.open = wide.matches;
  wide.addEventListener("change", function (event) { if (fold) fold.open = event.matches; });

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

  function sectionTitle(section) {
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
  if (paper) {
    paper.insertBefore(count, paper.firstChild);
    paper.insertBefore(steps, paper.firstChild);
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
    count.textContent = es
      ? "Paso " + (current + 1) + " de " + sections.length
      : "Step " + (current + 1) + " of " + sections.length;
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

  function show(index) {
    current = index;
    setActive(index);
    paintSteps();
    if (panel && panel.scrollIntoView) {
      panel.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    }
    var heading = headingOf(sections[index]);
    if (heading) heading.focus();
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
  if (sections.length) {
    setActive(0);
    paintSteps();
  }
})();
