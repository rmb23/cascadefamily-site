(function () {
  var root = document.querySelector("[data-task-chat]");
  if (!root) return;
  var endpoint = (typeof CHAT_ENDPOINT === "string" ? CHAT_ENDPOINT : "").trim();
  var preview = new URLSearchParams(location.search).get("chat") === "preview";
  var fallback = root.querySelector("[data-task-fallback]");
  var ui = root.querySelector("[data-task-ui]");
  if (!endpoint && !preview) {
    if (ui) ui.hidden = true;
    if (fallback) fallback.hidden = false;
    return;
  }
  if (fallback) fallback.hidden = true;
  if (ui) ui.hidden = false;

  var topic = root.getAttribute("data-topic") || "book";
  var lang = document.documentElement.lang === "es" ? "es" : "en";
  var started = false;
  var verifiedContact = "";
  var verifiedMethod = "sms";

  function selected(group) {
    var on = root.querySelector('[data-chip-group="' + group + '"][aria-pressed="true"]');
    return on ? on.getAttribute("data-value") : "";
  }

  root.querySelectorAll("[data-chip-group]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var group = btn.getAttribute("data-chip-group");
      root.querySelectorAll('[data-chip-group="' + group + '"]').forEach(function (other) {
        other.setAttribute("aria-pressed", other === btn ? "true" : "false");
      });
      if (group === "office") {
        var value = btn.getAttribute("data-value");
        root.querySelectorAll("[data-hours-for]").forEach(function (panel) {
          panel.hidden = panel.getAttribute("data-hours-for") !== value;
        });
      }
    });
  });

  function showStep(name) {
    root.querySelectorAll("[data-step]").forEach(function (el) {
      el.hidden = el.getAttribute("data-step") !== name;
    });
  }

  function showError(scope, text) {
    var box = scope.querySelector("[data-task-error]");
    if (!box) return;
    box.hidden = !text;
    box.textContent = text || "";
  }

  function failText() {
    return lang === "es"
      ? "Emma no pudo responder. Por favor llame a la oficina."
      : "Emma could not answer. Please call the office.";
  }

  function post(body) {
    if (!endpoint) return Promise.resolve({preview: true, ok: true, verified: true});
    return fetch(endpoint, {
      method: "POST",
      headers: {"Content-Type": "application/json", "Accept": "application/json"},
      body: JSON.stringify(body)
    }).then(function (response) {
      if (!response.ok) throw new Error("status");
      return response.json();
    });
  }

  function bubble(text, kind) {
    var log = root.querySelector("[data-task-log]");
    if (!log) return;
    var item = document.createElement("p");
    item.className = "ask-bubble " + kind;
    item.textContent = text;
    log.appendChild(item);
  }

  var methodInputs = root.querySelectorAll("[name=verify_method]");
  var contactLabel = root.querySelector("[data-contact-label]");
  var contactInput = root.querySelector("[name=contact]");
  methodInputs.forEach(function (input) {
    input.addEventListener("change", function () {
      if (!contactLabel || !contactInput) return;
      var sms = input.value !== "email";
      contactLabel.firstChild.textContent = (sms ? contactLabel.getAttribute("data-sms") : contactLabel.getAttribute("data-email")) + " ";
      contactInput.setAttribute("autocomplete", sms ? "tel" : "email");
      contactInput.setAttribute("inputmode", sms ? "tel" : "email");
    });
  });

  var sendCode = root.querySelector("[data-send-code]");
  if (sendCode) {
    sendCode.addEventListener("click", function () {
      var step = root.querySelector('[data-step="contact"]');
      var contact = contactInput ? contactInput.value.trim() : "";
      if (!contact) {
        if (contactInput) contactInput.focus();
        return;
      }
      var chosen = root.querySelector("[name=verify_method]:checked");
      verifiedMethod = chosen && chosen.value === "email" ? "email" : "sms";
      verifiedContact = contact;
      showError(step, "");
      post({
        action: "send_code",
        topic: "change",
        verify_method: verifiedMethod,
        contact: contact,
        page: location.pathname,
        lang: lang
      }).then(function () {
        showStep("code");
        var code = root.querySelector("[name=code]");
        if (code) code.focus();
      }).catch(function () {
        showError(step, failText());
      });
    });
  }

  var verify = root.querySelector("[data-verify-code]");
  if (verify) {
    verify.addEventListener("click", function () {
      var step = root.querySelector('[data-step="code"]');
      var codeInput = root.querySelector("[name=code]");
      var code = codeInput ? codeInput.value.trim() : "";
      if (!code) {
        if (codeInput) codeInput.focus();
        return;
      }
      showError(step, "");
      post({
        action: "verify_code",
        topic: "change",
        verify_method: verifiedMethod,
        contact: verifiedContact,
        code: code,
        page: location.pathname,
        lang: lang
      }).then(function (data) {
        if (endpoint && !(data && (data.ok === true || data.verified === true))) {
          showError(step, lang === "es" ? "Ese código no coincidió. Intente de nuevo." : "That code did not match. Try again.");
          return;
        }
        showStep("verified");
      }).catch(function () {
        showError(step, failText());
      });
    });
  }

  var back = root.querySelector("[data-step-back]");
  if (back) back.addEventListener("click", function () { showStep("contact"); });
  var openChat = root.querySelector("[data-open-task-chat]");
  if (openChat) {
    openChat.addEventListener("click", function () {
      showStep("chat");
      var box = root.querySelector("[data-step=chat] textarea");
      if (box) box.focus();
    });
  }

  var form = root.querySelector("[data-task-compose]");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var message = (form.message.value || "").trim();
      if (!message) {
        form.message.focus();
        return;
      }
      var first = form.first_name ? form.first_name.value.trim() : "";
      var last = form.last_name ? form.last_name.value.trim() : "";
      var lead = [first, last].filter(Boolean).join(" ");
      bubble(lead ? (lead + "\n" + message) : message, "user");
      form.message.value = "";
      var body = {
        topic: topic,
        first_name: first,
        last_name: last,
        message: message,
        page: location.pathname,
        lang: lang
      };
      if (!started) {
        started = true;
        if (topic === "book") {
          body.visit_type = selected("visit");
          body.office = selected("office");
        }
        if (topic === "change") {
          body.verify_method = verifiedMethod;
          body.contact = verifiedContact;
        }
      }
      if (!endpoint) return;
      post(body).then(function (data) {
        if (!data || typeof data.reply !== "string") throw new Error("shape");
        bubble(data.reply, "emma");
      }).catch(function () {
        bubble(failText(), "emma");
      });
    });
  }
})();
