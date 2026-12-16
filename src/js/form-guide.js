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

  function setActive(index) {
    sections.forEach(function (section, i) {
      section.classList.toggle("is-active", i === index);
    });
    root.querySelectorAll(".sheet-sec").forEach(function (section) {
      section.classList.toggle("is-active", section.getAttribute("data-preview") === String(index));
    });
  }

  function focusSection(index) {
    var section = sections[index];
    if (!section) return;
    setActive(index);
    section.scrollIntoView({behavior: "smooth", block: "start"});
    var field = section.querySelector("input, select, textarea, button");
    if (field) field.focus();
  }

  root.addEventListener("focusin", function (event) {
    var section = event.target.closest && event.target.closest(".q-section");
    if (!section || !root.contains(section)) return;
    setActive(sections.indexOf(section));
  });

  var current = 0;
  if (back) back.addEventListener("click", function () {
    current = Math.max(0, current - 1);
    focusSection(current);
  });
  if (next) next.addEventListener("click", function () {
    current = Math.min(sections.length - 1, current + 1);
    focusSection(current);
  });
  if (sections.length) setActive(0);
})();
