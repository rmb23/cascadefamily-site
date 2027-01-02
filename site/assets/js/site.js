(function () {
  var OFFICE_IDS = ["payson", "springville", "spanish_fork"];
  var OFFICE_NAMES = {payson: "Payson", springville: "Springville", spanish_fork: "Spanish Fork"};

  function closeOfficeMenu(root) {
    if (!root) return;
    var menu = root.querySelector(".office-switch-menu");
    var btn = root.querySelector("[data-office-change]");
    if (menu) menu.hidden = true;
    if (btn) btn.setAttribute("aria-expanded", "false");
  }

  function paintOfficeSwitch() {
    var root = document.querySelector("[data-office-switch]");
    if (!root) return;
    var id = document.documentElement.getAttribute("data-office") || "";
    var selected = OFFICE_IDS.indexOf(id) >= 0;
    var btn = root.querySelector("[data-office-change]");
    var lead = root.querySelector("[data-office-lead]");
    var word = btn ? btn.querySelector("em") : null;
    var clearBtn = root.querySelector("[data-office-clear]");
    root.classList.toggle("is-unselected", !selected);
    if (lead) {
      if (selected) {
        var pattern = lead.getAttribute("data-lead-pattern") || "{name} office – ";
        lead.hidden = false;
        lead.textContent = pattern.replace("{name}", OFFICE_NAMES[id]);
      } else {
        lead.hidden = true;
        lead.textContent = "";
      }
    }
    if (btn) {
      var choose = btn.getAttribute("data-choose-label") || "Choose office";
      var changeWord = btn.getAttribute("data-change-word") || "change";
      var named = btn.getAttribute("data-change-named") || "Change office, {name}";
      if (word) word.textContent = selected ? changeWord : choose;
      btn.setAttribute("aria-label", selected ? named.replace("{name}", OFFICE_NAMES[id]) : choose);
    }
    if (clearBtn) clearBtn.hidden = !selected;
    root.querySelectorAll("[data-office-choice]").forEach(function (choice) {
      var on = selected && choice.getAttribute("data-office-choice") === id;
      if (on) choice.setAttribute("aria-current", "true");
      else choice.removeAttribute("aria-current");
    });
  }

  function syncOfficeFields(id) {
    document.querySelectorAll('select[name="office"]').forEach(function (sel) {
      if (!id) {
        var blank = false;
        Array.prototype.forEach.call(sel.options, function (opt) {
          if (opt.value === "") blank = true;
        });
        if (blank) sel.value = "";
        return;
      }
      var has = false;
      Array.prototype.forEach.call(sel.options, function (opt) {
        if (opt.value === id) has = true;
      });
      if (has) sel.value = id;
    });
  }

  function applyOffice(id, persist) {
    if (OFFICE_IDS.indexOf(id) < 0) id = "";
    if (id) document.documentElement.setAttribute("data-office", id);
    else document.documentElement.removeAttribute("data-office");
    if (persist && id) {
      document.cookie = "cascade_office=" + encodeURIComponent(id) + "; Path=/; Max-Age=15552000; SameSite=Lax";
    } else if (persist && !id) {
      document.cookie = "cascade_office=; Path=/; Max-Age=0; SameSite=Lax";
    }
    syncOfficeFields(id);
    paintOfficeSwitch();
    document.dispatchEvent(new CustomEvent("cascade-office"));
  }

  function initOfficeChoice() {
    var root = document.querySelector("[data-office-switch]");
    if (root) {
      var btn = root.querySelector("[data-office-change]");
      var menu = root.querySelector(".office-switch-menu");
      if (btn && menu) {
        btn.addEventListener("click", function (event) {
          event.stopPropagation();
          var willOpen = menu.hidden;
          menu.hidden = !willOpen;
          btn.setAttribute("aria-expanded", willOpen ? "true" : "false");
        });
      }
      root.querySelectorAll("[data-office-choice]").forEach(function (choice) {
        choice.addEventListener("click", function () {
          applyOffice(choice.getAttribute("data-office-choice") || "", true);
          closeOfficeMenu(root);
        });
      });
      var clearBtn = root.querySelector("[data-office-clear]");
      if (clearBtn) {
        clearBtn.addEventListener("click", function () {
          applyOffice("", true);
          closeOfficeMenu(root);
        });
      }
    }
    document.addEventListener("click", function (event) {
      document.querySelectorAll("[data-office-switch]").forEach(function (switcher) {
        if (!switcher.contains(event.target)) closeOfficeMenu(switcher);
      });
    });
    document.addEventListener("keydown", function (event) {
      if (event.key !== "Escape") return;
      document.querySelectorAll("[data-office-switch]").forEach(closeOfficeMenu);
    });
    document.addEventListener("change", function (event) {
      var sel = event.target;
      if (!sel || !sel.matches || !sel.matches('select[name="office"]')) return;
      if (OFFICE_IDS.indexOf(sel.value) < 0) return;
      applyOffice(sel.value, true);
    });
    var fromUrl = "";
    try { fromUrl = new URLSearchParams(location.search).get("office") || ""; } catch (error) { fromUrl = ""; }
    if (OFFICE_IDS.indexOf(fromUrl) >= 0) applyOffice(fromUrl, true);
    else applyOffice(document.documentElement.getAttribute("data-office") || "", false);
    showCarriedOffice();
    paintRequestOffice();
    paintChatOfficePick();
    document.addEventListener("cascade-office", function () {
      showCarriedOffice();
      paintRequestOffice();
      paintChatOfficePick();
    });
    bindChatOfficePick();
  }

  var BOOK_CHAT_KEY = "cascade-book-chat-state";

  function readBookChatState() {
    try {
      var data = JSON.parse(sessionStorage.getItem(BOOK_CHAT_KEY) || "null");
      if (!data || typeof data !== "object") return null;
      var lang = document.documentElement.lang === "es" ? "es" : "en";
      if (data.lang && data.lang !== lang) return null;
      return data;
    } catch (error) {
      return null;
    }
  }

  function writeBookChatState(state) {
    try { sessionStorage.setItem(BOOK_CHAT_KEY, JSON.stringify(state)); } catch (error) {}
  }

  function clearBookChatState() {
    try {
      sessionStorage.removeItem(BOOK_CHAT_KEY);
      sessionStorage.removeItem("cascade-slot-sent");
      sessionStorage.removeItem("cascade-slot-chat");
      sessionStorage.removeItem("cascade-mock-replied");
    } catch (error) {}
  }

  function pickedOfficeId() {
    var id = document.documentElement.getAttribute("data-office") || "";
    return OFFICE_IDS.indexOf(id) >= 0 ? id : "";
  }

  function paintChatOfficePick() {
    var id = pickedOfficeId();
    document.querySelectorAll("[data-chat-office]").forEach(function (btn) {
      var on = btn.getAttribute("data-chat-office") === id;
      btn.setAttribute("aria-pressed", on ? "true" : "false");
    });
    document.querySelectorAll(".book-stack").forEach(function (stack) {
      if (!stack.querySelector("[data-slots]")) return;
      stack.classList.toggle("has-office-pick", !!id);
    });
  }

  function bindChatOfficePick() {
    document.querySelectorAll("[data-chat-office]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-chat-office") || "";
        if (OFFICE_IDS.indexOf(id) < 0) return;
        applyOffice(id, true);
        var form = document.querySelector("[data-book-chat]");
        if (form && form.dataset.pickedOfficeKey && form.dataset.pickedOfficeKey !== id) {
          delete form.dataset.picked;
          delete form.dataset.pickedOffice;
          delete form.dataset.pickedOfficeKey;
          delete form.dataset.pickedStart;
          var banner = document.querySelector("[data-slot-picked]");
          if (banner) banner.hidden = true;
          var card = document.querySelector(".request-compact");
          if (card) card.classList.remove("is-picking");
        }
        saveBookChatState();
      });
    });
  }

  function paintRequestOffice() {
    var id = pickedOfficeId();
    var name = OFFICE_NAMES[id] || "";
    var es = document.documentElement.lang === "es";
    document.querySelectorAll("[data-request-office]").forEach(function (node) {
      if (!name) {
        node.textContent = "";
        return;
      }
      node.textContent = es
        ? "Esta solicitud irá a la oficina de " + name + "."
        : "This request will go to the " + name + " office.";
    });
    document.querySelectorAll('form[data-book-chat] input[name="office"]').forEach(function (field) {
      field.value = id;
    });
  }

  function showCarriedOffice() {
    var id = document.documentElement.getAttribute("data-office") || "";
    var name = OFFICE_NAMES[id] || "";
    document.querySelectorAll("[data-carried-office]").forEach(function (node) {
      node.remove();
    });
    if (!name) return;
    var es = document.documentElement.lang === "es";
    document.querySelectorAll('select[name="office"]').forEach(function (sel) {
      var gate = sel.closest(".office-gate") || sel.closest(".book-office-first");
      if (!gate || !gate.parentNode) return;
      if (gate.getClientRects().length) return;
      var note = document.createElement("p");
      note.className = "carried-office";
      note.setAttribute("data-carried-office", "");
      note.textContent = es
        ? "Este formulario irá a la oficina de " + name + ". Puede cambiar la oficina arriba."
        : "This form will go to the " + name + " office. You can change the office at the top of the page.";
      gate.parentNode.insertBefore(note, gate);
    });
  }

  initOfficeChoice();

  (function initThemeSwitch() {
    var KEY = "cascade_theme";
    var root = document.documentElement;
    function current() {
      return root.getAttribute("data-theme") === "light" ? "light" : "dark";
    }
    function paint() {
      var light = current() === "light";
      document.querySelectorAll("[data-theme-switch]").forEach(function (btn) {
        btn.setAttribute("aria-pressed", light ? "true" : "false");
        var next = light
          ? (btn.getAttribute("data-label-dark") || "Switch to dark view")
          : (btn.getAttribute("data-label-light") || "Switch to light view");
        btn.setAttribute("aria-label", next);
        btn.setAttribute("title", next);
      });
      var meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute("content", light ? "#F8F3EB" : "#2E2B28");
    }
    function apply(theme, persist) {
      if (theme === "light") root.setAttribute("data-theme", "light");
      else root.removeAttribute("data-theme");
      if (persist) {
        try { localStorage.setItem(KEY, theme === "light" ? "light" : "dark"); } catch (error) {}
      }
      paint();
    }
    document.querySelectorAll("[data-theme-switch]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        apply(current() === "light" ? "dark" : "light", true);
      });
    });
    paint();
  })();

  function relayBase() {
    return (typeof CHAT_ENDPOINT === "string" ? CHAT_ENDPOINT : "").trim().replace(/\/$/, "");
  }
  var lastLocal = "";
  var lastLocalAt = 0;
  function chatLog(form) {
    var root = form.closest("dialog, .emma-chat, .ask-chat, .chat-widget");
    if (!root) return null;
    return root.querySelector("[data-book-log], [data-office-log], [data-emma-log], .ask-log, .account-log");
  }
  function answerLocally(log, message, input) {
    if (typeof CascadeChat === "undefined" || !CascadeChat.localAnswer) return false;
    var answer = CascadeChat.localAnswer(message);
    if (!answer) return false;
    var now = Date.now();
    if (message === lastLocal && now - lastLocalAt < 400) {
      if (input) input.value = "";
      return true;
    }
    lastLocal = message;
    lastLocalAt = now;
    if (CascadeChat.stopListening) CascadeChat.stopListening();
    if (log) {
      log.hidden = false;
      CascadeChat.bubble(log, "user", message);
      CascadeChat.bubble(log, "emma", answer);
      var last = log.lastElementChild;
      if (last && last.scrollIntoView) last.scrollIntoView({ block: "nearest" });
    }
    if (input) input.value = "";
    return true;
  }
  document.addEventListener("click", function (event) {
    var button = event.target && event.target.closest ? event.target.closest("button") : null;
    if (!button || button.type === "button") return;
    var form = button.form;
    if (!form || !form.querySelector("[data-chat-mic]")) return;
    var field = form.querySelector("textarea[name=message]");
    var message = field ? (field.value || "").trim() : "";
    if (!message) return;
    if (!answerLocally(chatLog(form), message, field)) return;
    event.preventDefault();
  });
  var chatProbe = null;
  var PROBE_MS = 45000;
  var PROBE_TRIES = 3;
  function probeOnce(base) {
    var controller = new AbortController();
    var timer = setTimeout(function () { controller.abort(); }, PROBE_MS);
    return fetch(base + "/start", {
      method: "GET",
      headers: { Accept: "application/json" },
      signal: controller.signal
    }).then(function (response) {
      clearTimeout(timer);
      return response.ok;
    }).catch(function () {
      clearTimeout(timer);
      return false;
    });
  }
  function probeChat() {
    var host = location.hostname;
    var local = host === "localhost" || host === "127.0.0.1" || host === "[::1]";
    if (local && new URLSearchParams(location.search).get("mockchat") === "1") return Promise.resolve(true);
    var base = relayBase();
    if (!base) return Promise.resolve(false);
    if (chatProbe) return chatProbe;
    function attempt(n) {
      return probeOnce(base).then(function (ok) {
        if (ok || n >= PROBE_TRIES) return ok;
        return new Promise(function (resolve) {
          setTimeout(function () { resolve(attempt(n + 1)); }, 2000);
        });
      });
    }
    chatProbe = attempt(1);
    return chatProbe;
  }
  function showBookChat() {
    var card = document.querySelector(".request-compact");
    if (!card) return;
    card.classList.add("is-chatting");
    card.classList.remove("is-picking");
    var form = card.querySelector("[data-book-chat]");
    if (form) form.hidden = true;
    var picked = card.querySelector("[data-slot-picked]");
    if (picked) picked.hidden = true;
    var log = card.querySelector("[data-book-log]");
    if (log) log.hidden = false;
    var reply = card.querySelector("[data-book-reply]");
    if (reply) reply.hidden = false;
  }

  function serializeBookLog(log) {
    if (!log) return [];
    return Array.prototype.map.call(log.querySelectorAll(".ask-bubble"), function (node) {
      var captionNode = node.querySelector(".chat-typing-caption");
      var clone = node.cloneNode(true);
      var name = clone.querySelector(".emma-name");
      if (name) name.remove();
      var caption = clone.querySelector(".chat-typing-caption");
      if (caption) caption.remove();
      var dots = clone.querySelector(".chat-typing");
      if (dots) dots.remove();
      return {
        kind: node.classList.contains("user") ? "user" : "emma",
        text: (clone.textContent || "").replace(/\s+/g, " ").trim(),
        typing: node.classList.contains("is-typing"),
        caption: captionNode ? captionNode.textContent : ""
      };
    });
  }

  var chatResetting = false;

  function saveBookChatState() {
    if (chatResetting) return;
    var form = document.querySelector("[data-book-chat]");
    if (!form) return;
    var card = document.querySelector(".request-compact");
    var log = document.querySelector("[data-book-log]");
    var reply = document.querySelector("[data-book-reply]");
    var lang = document.documentElement.lang === "es" ? "es" : "en";
    writeBookChatState({
      lang: lang,
      office: pickedOfficeId(),
      first: form.first_name ? (form.first_name.value || "") : "",
      last: form.last_name ? (form.last_name.value || "") : "",
      phone: form.phone ? (form.phone.value || "") : "",
      email: form.email ? (form.email.value || "") : "",
      smsConsent: !!(form.sms_consent && form.sms_consent.checked),
      message: form.message ? (form.message.value || "") : "",
      reply: reply && reply.message ? (reply.message.value || "") : "",
      picked: form.dataset.picked || "",
      pickedOffice: form.dataset.pickedOffice || "",
      pickedOfficeKey: form.dataset.pickedOfficeKey || "",
      pickedStart: form.dataset.pickedStart || "",
      slotSent: form.dataset.slotSent || "",
      needContact: form.dataset.needContact || "",
      chatting: !!(card && card.classList.contains("is-chatting")),
      picking: !!(card && card.classList.contains("is-picking")),
      waiting: !!(log && log.querySelector(".is-typing")),
      messages: serializeBookLog(log)
    });
  }

  function restoreBookChatState() {
    var saved = readBookChatState();
    var form = document.querySelector("[data-book-chat]");
    if (!saved || !form) return false;
    if (form.first_name && saved.first) form.first_name.value = saved.first;
    if (form.last_name && saved.last) form.last_name.value = saved.last;
    if (form.phone && saved.phone) form.phone.value = saved.phone;
    if (form.email && saved.email) form.email.value = saved.email;
    if (form.sms_consent) form.sms_consent.checked = !!saved.smsConsent;
    if (form.message && saved.message) form.message.value = saved.message;
    if (saved.picked) form.dataset.picked = saved.picked;
    if (saved.pickedOffice) form.dataset.pickedOffice = saved.pickedOffice;
    if (saved.pickedOfficeKey) form.dataset.pickedOfficeKey = saved.pickedOfficeKey;
    if (saved.pickedStart) form.dataset.pickedStart = saved.pickedStart;
    if (saved.slotSent) form.dataset.slotSent = saved.slotSent;
    if (saved.needContact) form.dataset.needContact = saved.needContact;
    if (saved.office) applyOffice(saved.office, true);
    var hidden = document.querySelector('[name="requested_start"]');
    if (hidden && saved.pickedStart) hidden.value = saved.pickedStart;
    if (saved.picked) {
      var banner = document.querySelector("[data-slot-picked]");
      if (banner) {
        banner.hidden = !!saved.chatting;
        var field = banner.querySelector("[data-slot-request]");
        if (field) field.value = saved.picked;
        var shown = banner.querySelector("[data-slot-picked-line]");
        if (shown) shown.textContent = saved.picked;
      }
    }
    var card = document.querySelector(".request-compact");
    if (saved.picking && card && !saved.chatting) card.classList.add("is-picking");
    var log = document.querySelector("[data-book-log]");
    var lang = document.documentElement.lang === "es" ? "es" : "en";
    if (saved.chatting && log && typeof CascadeChat !== "undefined") {
      showBookChat();
      log.textContent = "";
      (saved.messages || []).forEach(function (item) {
        if (!item) return;
        if (item.typing) {
          CascadeChat.typing(log, item.caption || (lang === "es" ? "La oficina está escribiendo" : "The office is typing"), item.caption || "");
          return;
        }
        if (item.text) {
          var restoredText = item.kind === "user" && form.querySelector("[data-appointment-no-sms]")
            ? item.text.replace(/, (?:SMS consent|Consentimiento SMS): (?:no|yes)$/, "")
            : item.text;
          CascadeChat.bubble(log, item.kind === "user" ? "user" : "emma", restoredText);
        }
      });
      var reply = document.querySelector("[data-book-reply]");
      if (reply && reply.message && saved.reply) reply.message.value = saved.reply;
      var name = [saved.first, saved.last].filter(Boolean).join(" ");
      CascadeChat.restore();
      CascadeChat.setSink(function (replyMsg) {
        var typing = log.querySelector(".is-typing");
        if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
        if (log) CascadeChat.bubble(log, "emma", replyMsg.text);
        saveBookChatState();
      });
      CascadeChat.startPolling();
      saveBookChatState();
      return true;
    }
    saveBookChatState();
    return false;
  }

  function resetBookChat() {
    chatResetting = true;
    var form = document.querySelector("[data-book-chat]");
    var card = document.querySelector(".request-compact");
    var log = document.querySelector("[data-book-log]");
    var reply = document.querySelector("[data-book-reply]");
    if (typeof CascadeChat !== "undefined") {
      if (CascadeChat.reset) CascadeChat.reset();
      else if (CascadeChat.stop) CascadeChat.stop();
      if (CascadeChat.stopListening) CascadeChat.stopListening();
    }
    clearBookChatState();
    if (form) {
      form.reset();
      delete form.dataset.picked;
      delete form.dataset.pickedOffice;
      delete form.dataset.pickedOfficeKey;
      delete form.dataset.pickedStart;
      delete form.dataset.slotSent;
      delete form.dataset.sending;
      delete form.dataset.needContact;
      form.hidden = false;
    }
    if (reply) {
      reply.reset();
      reply.hidden = true;
    }
    if (log) {
      log.textContent = "";
      log.hidden = true;
    }
    var banner = document.querySelector("[data-slot-picked]");
    if (banner) {
      banner.hidden = true;
      var field = banner.querySelector("[data-slot-request]");
      if (field) field.value = "";
      var shown = banner.querySelector("[data-slot-picked-line]");
      if (shown) shown.textContent = "";
    }
    var hidden = document.querySelector('[name="requested_start"]');
    if (hidden) hidden.value = "";
    if (card) {
      card.classList.remove("is-chatting");
      card.classList.remove("is-picking");
    }
    var status = document.querySelector("[data-book-status]");
    if (status) status.textContent = "";
    try {
      var params = new URLSearchParams(location.search);
      params.delete("office");
      params.delete("start");
      params.delete("about");
      var next = params.toString();
      history.replaceState(null, "", location.pathname + (next ? "?" + next : "") + location.hash);
    } catch (error) {}
    applyOffice("", true);
    paintChatOfficePick();
    probeChat().then(applyChatAvailability);
    if (form && form.first_name) form.first_name.focus();
    clearBookChatState();
    window.setTimeout(function () {
      clearBookChatState();
      chatResetting = false;
    }, 0);
  }

  function bookHoldMessage(lang) {
    return lang === "es"
      ? "Un momento mientras confirmo esa cita para usted. Podría tardar un minuto."
      : "Just a moment while I confirm that appointment for you. This might take a minute.";
  }

  function bookSecureContactMessage(lang) {
    return lang === "es"
      ? "Intentando asegurar esa cita ahora. Para asegurarla, necesitamos su número de teléfono o correo electrónico."
      : "Trying to secure that appointment now. To secure this, we need your phone number or email.";
  }

  function bookSecureWaitLabel(lang) {
    return lang === "es" ? "Intentando asegurar esa cita" : "Trying to secure that appointment";
  }

  function bookNeedContactMessage(lang) {
    return lang === "es"
      ? "Para asegurar una cita, necesitamos su número de teléfono o correo electrónico."
      : "To secure an appointment, we need your phone number or email.";
  }

  function extractContact(text) {
    var emailMatch = String(text || "").match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/i);
    var email = emailMatch ? emailMatch[0] : "";
    var phone = "";
    var digits = String(text || "").replace(/\D/g, "");
    if (digits.length >= 10) {
      var phoneMatch = String(text || "").match(/(\+?1[\s.-]?)?(\(?\d{3}\)?[\s.-]?)\d{3}[\s.-]?\d{4}/);
      phone = phoneMatch ? phoneMatch[0].trim() : digits.slice(-10);
    }
    return {phone: phone, email: email};
  }

  function bookContactNote(note, name, phone, email, lang, smsConsent) {
    var extras = [];
    if (name) extras.push((lang === "es" ? "Nombre: " : "Name: ") + name);
    if (phone) extras.push((lang === "es" ? "Teléfono: " : "Phone: ") + phone);
    if (email) extras.push((lang === "es" ? "Correo: " : "Email: ") + email);
    extras.push((lang === "es" ? "Consentimiento SMS: " : "SMS consent: ") + (smsConsent ? "yes" : "no"));
    if (!extras.length) return note;
    return String(note || "").replace(/\.$/, "") + ". " + extras.join(", ");
  }

  function applyChatAvailability(ok) {
    document.querySelectorAll("[data-chat-status]").forEach(function (badge) {
      var word = badge.querySelector(".status-word");
      var label = ok ? (badge.getAttribute("data-online") || "Online") : (badge.getAttribute("data-offline") || "Offline");
      badge.classList.toggle("is-online", !!ok);
      badge.classList.toggle("is-offline", !ok);
      badge.hidden = false;
      if (word) word.textContent = label;
    });
    document.querySelectorAll("[data-chat-offline]").forEach(function (node) {
      node.hidden = !!ok;
    });
    document.querySelectorAll("[data-chat-composer]").forEach(function (node) {
      var chatting = node.closest(".request-compact.is-chatting");
      node.hidden = !ok || !!chatting;
    });
    if (!ok) {
      document.querySelectorAll("[data-emma-chat]").forEach(function (node) { node.hidden = true; });
      document.querySelectorAll("[data-open-emma]").forEach(function (btn) {
        if (!btn.hasAttribute("data-emma-pick")) btn.hidden = true;
      });
      document.querySelectorAll(".emma-page.is-live-chat").forEach(function (node) {
        node.classList.remove("is-live-chat");
      });
    }
  }
  function postChat(url, body) {
    var controller = new AbortController();
    var timer = setTimeout(function () { controller.abort(); }, 8000);
    return fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(body),
      signal: controller.signal
    }).then(function (response) {
      clearTimeout(timer);
      if (!response.ok) throw new Error("status");
      return response.json().catch(function () { return {}; });
    }).catch(function (error) {
      clearTimeout(timer);
      applyChatAvailability(false);
      throw error;
    });
  }

  var toggle = document.querySelector(".menu-toggle");
  var panel = document.getElementById("site-nav");
  var OPEN_DELAY = 300;
  var CLOSE_DELAY = 400;
  var openTimers = new WeakMap();
  var closeTimers = new WeakMap();

  function toggleBtn(item) {
    return item.querySelector(":scope > .nav-sub-toggle");
  }

  function clearTimer(map, item) {
    var id = map.get(item);
    if (id) clearTimeout(id);
    map.delete(item);
  }

  function setExpanded(item, open) {
    item.classList.toggle("open", open);
    var btn = toggleBtn(item);
    if (btn) btn.setAttribute("aria-expanded", open ? "true" : "false");
    if (!open) {
      item.querySelectorAll(".nav-item.open").forEach(function (nested) {
        nested.classList.remove("open");
        var nestedBtn = toggleBtn(nested);
        if (nestedBtn) nestedBtn.setAttribute("aria-expanded", "false");
      });
    }
  }

  function closeSiblings(item) {
    var parent = item.parentElement;
    if (!parent) return;
    parent.querySelectorAll(":scope > .nav-item.open").forEach(function (sib) {
      if (sib === item) return;
      clearTimer(openTimers, sib);
      clearTimer(closeTimers, sib);
      setExpanded(sib, false);
    });
  }

  function openItem(item) {
    clearTimer(closeTimers, item);
    closeSiblings(item);
    setExpanded(item, true);
  }

  function closeItem(item, restoreFocus) {
    clearTimer(openTimers, item);
    clearTimer(closeTimers, item);
    var btn = toggleBtn(item);
    setExpanded(item, false);
    if (restoreFocus && btn) btn.focus();
  }

  function scheduleClose(item) {
    clearTimer(openTimers, item);
    clearTimer(closeTimers, item);
    closeTimers.set(item, setTimeout(function () {
      closeItem(item, false);
    }, CLOSE_DELAY));
  }

  function menuEntries(menu) {
    if (!menu) return [];
    return Array.prototype.slice.call(menu.querySelectorAll(":scope > .nav-item > a, :scope > .nav-item > button.nav-action"));
  }

  var mobileNav = window.matchMedia("(max-width: 860px) and (orientation: portrait)");
  function syncHeaderHeight() {
    var header = document.querySelector(".site-header");
    if (!header) return;
    document.documentElement.style.setProperty("--header-h", Math.ceil(header.getBoundingClientRect().height) + "px");
  }
  function syncNavInert() {
    if (!panel) return;
    var closedDrawer = mobileNav.matches && !panel.classList.contains("open");
    if (closedDrawer) {
      panel.setAttribute("inert", "");
      panel.setAttribute("aria-hidden", "true");
    } else {
      panel.removeAttribute("inert");
      panel.removeAttribute("aria-hidden");
    }
  }
  if (toggle && panel) {
    toggle.addEventListener("click", function () {
      var open = panel.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      syncNavInert();
      if (!open) {
        document.querySelectorAll(".nav-item.open").forEach(function (item) {
          closeItem(item, false);
        });
      }
    });
    panel.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        panel.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        syncNavInert();
      });
    });
    if (mobileNav.addEventListener) mobileNav.addEventListener("change", syncNavInert);
    syncNavInert();
  }
  syncHeaderHeight();
  if (window.ResizeObserver && document.querySelector(".site-header")) {
    new ResizeObserver(syncHeaderHeight).observe(document.querySelector(".site-header"));
  }
  window.addEventListener("resize", syncHeaderHeight);
  document.addEventListener("cascade-office", syncHeaderHeight);

  document.querySelectorAll(".nav-item.has-sub").forEach(function (item) {
    var btn = toggleBtn(item);
    var menu = item.querySelector(":scope > .submenu");
    if (!btn || !menu) return;
    btn.addEventListener("click", function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      clearTimer(openTimers, item);
      clearTimer(closeTimers, item);
      if (item.classList.contains("open")) closeItem(item, false);
      else openItem(item);
    });
    function isPointing(ev) {
      return ev.pointerType === "mouse" || ev.pointerType === "pen";
    }
    // pointerenter does not bubble, so the open timer has to sit on the
    // whole item. The trigger button (label, padding, gap, and caret) is
    // inside that box. Moving across it must not restart the timer.
    item.addEventListener("pointerenter", function (ev) {
      if (!isPointing(ev)) return;
      clearTimer(closeTimers, item);
      if (item.classList.contains("open") || openTimers.has(item)) return;
      openTimers.set(item, setTimeout(function () {
        openItem(item);
      }, OPEN_DELAY));
    });
    item.addEventListener("pointerleave", function (ev) {
      if (!isPointing(ev)) return;
      clearTimer(openTimers, item);
      if (!item.classList.contains("open")) return;
      if (ev.relatedTarget && item.contains(ev.relatedTarget)) return;
      scheduleClose(item);
    });
    item.addEventListener("focusout", function (ev) {
      if (item.contains(ev.relatedTarget)) return;
      clearTimer(openTimers, item);
      closeTimers.set(item, setTimeout(function () {
        if (!item.contains(document.activeElement)) closeItem(item, false);
      }, 80));
    });
  });

  document.addEventListener("click", function (ev) {
    document.querySelectorAll(".nav-item.open").forEach(function (item) {
      if (item.contains(ev.target)) return;
      closeItem(item, false);
    });
  });

  document.addEventListener("keydown", function (ev) {
    var key = ev.key;
    if (key === "Escape") {
      var openDialog = document.querySelector("dialog[open]");
      if (openDialog && openDialog.close) {
        openDialog.close();
        ev.preventDefault();
        return;
      }
      var openItems = document.querySelectorAll(".nav-item.open");
      if (openItems.length) {
        var focused = document.activeElement && document.activeElement.closest(".nav-item.open");
        closeItem(focused || openItems[openItems.length - 1], true);
        ev.preventDefault();
        return;
      }
      if (panel && panel.classList.contains("open") && toggle) {
        panel.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        syncNavInert();
        toggle.focus();
      }
      return;
    }
    var nav = ev.target.closest && ev.target.closest(".main-nav");
    if (!nav) return;
    var disclosure = ev.target.closest && ev.target.closest(".nav-sub-toggle");
    if (disclosure && (key === "ArrowDown" || key === "ArrowUp")) {
      var parentItem = disclosure.closest(".nav-item");
      var entries = menuEntries(parentItem.querySelector(":scope > .submenu"));
      if (!entries.length) return;
      ev.preventDefault();
      openItem(parentItem);
      (key === "ArrowDown" ? entries[0] : entries[entries.length - 1]).focus();
      return;
    }
    var entry = ev.target.closest && ev.target.closest(".submenu a, .submenu button.nav-action");
    if (!entry) return;
    var submenu = entry.closest(".submenu");
    var entries = menuEntries(submenu);
    var index = entries.indexOf(entry);
    if (index < 0) return;
    if (key === "ArrowDown" || key === "ArrowUp") {
      ev.preventDefault();
      var step = key === "ArrowDown" ? 1 : -1;
      entries[(index + step + entries.length) % entries.length].focus();
    } else if (key === "ArrowRight") {
      var row = entry.parentElement;
      var nestedMenu = row.querySelector(":scope > .submenu");
      var nested = menuEntries(nestedMenu);
      if (!nested.length) return;
      ev.preventDefault();
      openItem(row);
      nested[0].focus();
    } else if (key === "ArrowLeft") {
      var owner = submenu.parentElement;
      if (!owner || !owner.parentElement || !owner.parentElement.closest(".submenu")) return;
      ev.preventDefault();
      closeItem(owner, false);
      var back = owner.querySelector(":scope > .nav-sub-toggle, :scope > a, :scope > button.nav-action");
      if (back) back.focus();
    }
  });

  var dialog = document.getElementById("call-chooser");
  var callReturn = null;
  if (dialog && typeof dialog.showModal === "function") {
    function openCall(opener) {
      callReturn = opener || document.activeElement;
      dialog.showModal();
    }
    document.querySelectorAll("[data-open-call]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        if (accountPanel && accountPanel.open) accountPanel.close();
        openCall(btn);
      });
    });
    var accountPanel = document.getElementById("account-chat");
    var accountReturn = null;
    function chatEndpoint() {
      return relayBase();
    }
    function previewAccount() {
      var params = new URLSearchParams(location.search);
      return params.get("chat") === "preview" && params.get("topic") === "account";
    }
    function closeDrawer() {
      if (panel && panel.classList.contains("open")) {
        panel.classList.remove("open");
        if (toggle) toggle.setAttribute("aria-expanded", "false");
        syncNavInert();
      }
    }
    function openAccount(opener) {
      if (!accountPanel || typeof accountPanel.showModal !== "function") return;
      accountReturn = opener || document.activeElement;
      closeDrawer();
      if (!accountPanel.open) accountPanel.showModal();
      if (typeof CascadeChat !== "undefined") {
        CascadeChat.setSink(function (reply) {
          accountBubble("emma", reply.text);
        });
      }
      var box = accountPanel.querySelector("textarea");
      if (box) box.focus();
    }
    function accountBubble(kind, text) {
      var log = accountPanel.querySelector(".account-log");
      if (typeof CascadeChat !== "undefined") return CascadeChat.bubble(log, kind, text);
      var item = document.createElement("p");
      item.className = "ask-bubble " + kind;
      item.textContent = text;
      log.appendChild(item);
      return item;
    }
    if (accountPanel) {
      accountPanel.querySelectorAll("[data-account-close]").forEach(function (btn) {
        btn.addEventListener("click", function () { accountPanel.close(); });
      });
      accountPanel.addEventListener("close", function () {
        if (typeof CascadeChat !== "undefined") CascadeChat.stop();
        var back = accountReturn;
        accountReturn = null;
        if (back && typeof back.focus === "function") back.focus();
      });
      accountPanel.addEventListener("click", function (event) {
        if (event.target === accountPanel) accountPanel.close();
      });
      var accountForm = accountPanel.querySelector("[data-account-chat]");
      if (accountForm) {
        accountForm.addEventListener("submit", function (event) {
          event.preventDefault();
          var message = (accountForm.message.value || "").trim();
          if (!message) {
            accountForm.message.focus();
            return;
          }
          var first = (accountForm.first_name.value || "").trim();
          var last = (accountForm.last_name.value || "").trim();
          var es = document.documentElement.lang === "es";
          var name = [first, last].filter(Boolean).join(" ");
          if (answerLocally(accountPanel.querySelector(".account-log"), message, accountForm.message)) return;
          if (!name) {
            accountForm.first_name.focus();
            return;
          }
          accountBubble("user", message);
          accountForm.message.value = "";
          var typing = (typeof CascadeChat !== "undefined")
            ? CascadeChat.typing(accountPanel.querySelector(".account-log"), es ? "La oficina está escribiendo" : "The office is typing")
            : null;
          var text = "[topic: account | lang: " + (es ? "es" : "en") + "] " + message;
          if (typeof CascadeChat === "undefined") {
            applyChatAvailability(false);
            return;
          }
          CascadeChat.send("existing", name, text).then(function () {
            CascadeChat.setSink(function (reply) {
              if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
              typing = null;
              accountBubble("emma", reply.text);
            });
            CascadeChat.startPolling();
          }).catch(function () {
            if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
            applyChatAvailability(false);
          });
        });
      }
    }
    document.querySelectorAll("[data-open-chat]").forEach(function (btn) {
      btn.addEventListener("click", function (event) {
        event.preventDefault();
        var topic = btn.getAttribute("data-chat-topic") || "account";
        if (topic === "account" && (chatEndpoint() || previewAccount())) {
          openAccount(btn);
          return;
        }
        closeDrawer();
        openCall(btn);
      });
    });
    function officePersonal(text) {
      var list = (typeof OFFICE_TOPICS === "object" && OFFICE_TOPICS && OFFICE_TOPICS.personal) || [];
      var folded = String(text || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
      return list.some(function (word) {
        var needle = String(word).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
        return new RegExp("(^|[^a-z])" + needle.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z]|$)").test(folded);
      });
    }
    var officePage = document.querySelector("[data-office-chat-page]");
    var OFFICE_CHAT_KEY = "cascade-office-chat-state";
    function saveOfficeChat() {
      if (!officePage) return;
      var form = officePage.querySelector("[data-office-chat]");
      var log = officePage.querySelector("[data-office-log]");
      try {
        sessionStorage.setItem(OFFICE_CHAT_KEY, JSON.stringify({
          first: form && form.first_name ? form.first_name.value : "",
          last: form && form.last_name ? form.last_name.value : "",
          html: log ? log.innerHTML : ""
        }));
      } catch (error) {}
    }
    function restoreOfficeChat() {
      if (!officePage) return false;
      try {
        var data = JSON.parse(sessionStorage.getItem(OFFICE_CHAT_KEY) || "null");
        if (!data || typeof data !== "object") return false;
        var form = officePage.querySelector("[data-office-chat]");
        var log = officePage.querySelector("[data-office-log]");
        if (form && form.first_name && data.first) form.first_name.value = data.first;
        if (form && form.last_name && data.last) form.last_name.value = data.last;
        if (log && data.html) log.innerHTML = data.html;
        return !!(data.html);
      } catch (error) {
        return false;
      }
    }
    if (officePage) {
      var officeForm = officePage.querySelector("[data-office-chat]");
      var officeLog = officePage.querySelector("[data-office-log]");
      var offlineBox = officePage.querySelector("[data-chat-offline]");
      function showOfficeOffline() {
        if (offlineBox) offlineBox.hidden = false;
        if (officeForm) officeForm.hidden = true;
      }
      function startOfficeChat() {
        if (!restoreOfficeChat() && officeLog && typeof CascadeChat !== "undefined") {
          officeLog.textContent = "";
          CascadeChat.bubble(officeLog, "emma", officePage.getAttribute("data-emma-greeting") || "");
        }
        if (typeof CascadeChat !== "undefined") {
          CascadeChat.setSink(function (reply) {
            if (officeLog) CascadeChat.bubble(officeLog, "emma", reply.text);
            saveOfficeChat();
          });
          CascadeChat.startPolling();
        }
        saveOfficeChat();
      }
      if (officeForm) {
        officeForm.addEventListener("input", saveOfficeChat);
        officeForm.addEventListener("submit", function (event) {
          event.preventDefault();
          var message = (officeForm.message.value || "").trim();
          var first = (officeForm.first_name.value || "").trim();
          var last = (officeForm.last_name.value || "").trim();
          var name = [first, last].filter(Boolean).join(" ");
          if (message && answerLocally(officeLog, message, officeForm.message)) {
            saveOfficeChat();
            return;
          }
          if (!name) {
            officeForm.first_name.focus();
            return;
          }
          if (!message) {
            officeForm.message.focus();
            return;
          }
          if (officePersonal(message)) {
            var accountForm = document.querySelector("#account-chat [data-account-chat]");
            if (accountForm) {
              if (accountForm.first_name) accountForm.first_name.value = first;
              if (accountForm.last_name) accountForm.last_name.value = last;
              if (accountForm.message) accountForm.message.value = message;
            }
            openAccount(officeForm);
            return;
          }
          var es = document.documentElement.lang === "es";
          if (officeLog && typeof CascadeChat !== "undefined") CascadeChat.bubble(officeLog, "user", message);
          officeForm.message.value = "";
          saveOfficeChat();
          var typing = (officeLog && typeof CascadeChat !== "undefined")
            ? CascadeChat.typing(officeLog, es ? "La oficina está escribiendo" : "The office is typing")
            : null;
          var text = "[topic: office | lang: " + (es ? "es" : "en") + "] " + message;
          if (typeof CascadeChat === "undefined") return;
          CascadeChat.send("new", name, text).then(function () {
            CascadeChat.setSink(function (reply) {
              if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
              typing = null;
              if (officeLog) CascadeChat.bubble(officeLog, "emma", reply.text);
              saveOfficeChat();
            });
            CascadeChat.startPolling();
          }).catch(function () {
            if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
            showOfficeOffline();
          });
        });
      }
      if (typeof CascadeChat === "undefined") showOfficeOffline();
      else {
        CascadeChat.online().then(function (ok) {
          if (!ok) showOfficeOffline();
          else startOfficeChat();
        });
      }
    }
    if (previewAccount()) openAccount(null);
    dialog.querySelectorAll("[data-close-call]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        dialog.close();
      });
    });
    dialog.addEventListener("close", function () {
      var back = callReturn;
      callReturn = null;
      if (back && typeof back.focus === "function") back.focus();
    });
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close();
    });
    document.querySelectorAll('a[href="#call"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        openCall(a);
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
  var requestTask = document.querySelector("[name=request_task]");
  if (requestTask && new URLSearchParams(location.search).get("task") === "change") requestTask.value = "change";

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
        if (back && back.closest && back.closest(".submenu")) {
          var owner = back.closest(".submenu").parentElement;
          var backBtn = owner && owner.querySelector(":scope > .nav-sub-toggle");
          document.querySelectorAll(".nav-item.open").forEach(function (item) {
            item.classList.remove("open");
            var itemBtn = item.querySelector(":scope > .nav-sub-toggle");
            if (itemBtn) itemBtn.setAttribute("aria-expanded", "false");
          });
          if (backBtn) backBtn.focus();
          return;
        }
        if (back && typeof back.focus === "function") back.focus();
      });
    }
  }

  function smsConsentValue(form) {
    var box = form && form.querySelector('input[type="checkbox"][name="sms_consent"]');
    return box && box.checked ? "yes" : "no";
  }

  document.querySelectorAll("form").forEach(function (form) {
    if (!form.querySelector('input[type="checkbox"][name="sms_consent"]')) return;
    form.addEventListener("submit", function () {
      var hidden = form.querySelector('input[type="hidden"][name="sms_consent"]');
      if (!hidden) {
        hidden = document.createElement("input");
        hidden.type = "hidden";
        hidden.name = "sms_consent";
        form.appendChild(hidden);
      }
      hidden.value = smsConsentValue(form);
      var box = form.querySelector('input[type="checkbox"][name="sms_consent"]');
      if (box) box.disabled = true;
    });
  });

  var messageForm = document.getElementById("message-form");
  if (messageForm) {
    messageForm.addEventListener("submit", function () {
      var last = (messageForm.last_name.value || "").trim();
      var first = (messageForm.first_name.value || "").trim();
      var who = last && first ? last + ", " + first : (last || first);
      var subject = messageForm.querySelector('[name="_subject"]');
      if (subject) subject.value = who ? "Website Message - [" + who + "]" : "Website Message";
    });
  }

  document.querySelectorAll("[data-secure-appointments]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var root = btn.closest("[data-emma]") || document;
      var composer = root.querySelector("[data-chat-composer]");
      var chat = root.querySelector("[data-emma-chat]");
      var target = (composer && !composer.hidden) ? composer : (chat && !chat.hidden) ? chat : root.querySelector("[data-chat-widget]");
      if (!target) return;
      target.scrollIntoView({ block: "nearest" });
      var field = target.querySelector("input, textarea, button");
      if (field) field.focus();
    });
  });

  function denverClock(date) {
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
    return { weekday: map.weekday, minutes: hour * 60 + Number(map.minute) };
  }
  function officeOpen(date, schedule) {
    try {
      var clock = denverClock(date);
      var sets = (typeof OFFICE_HOURS === "object" && OFFICE_HOURS) || null;
      if (!sets) return null;
      var windows = sets[schedule || "standard"] || sets.standard;
      if (!windows) return null;
      var win = windows[clock.weekday];
      if (!win) return false;
      return clock.minutes >= win[0] && clock.minutes < win[1];
    } catch (err) {
      return null;
    }
  }
  function teledentalOpen(date) {
    var config = (typeof TELEDENTAL_HOURS === "object" && TELEDENTAL_HOURS) || null;
    if (!config || !config.days || !Object.keys(config.days).length) return null;
    try {
      var fmt = new Intl.DateTimeFormat("en-US", {
        timeZone: config.tz || "America/Denver",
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
      var win = config.days[map.weekday];
      if (!win) return false;
      return minutes >= win[0] && minutes < win[1];
    } catch (err) {
      return null;
    }
  }
  function statusNow() {
    var now = new Date();
    var host = location.hostname;
    var local = host === "localhost" || host === "127.0.0.1" || host === "[::1]";
    if (local) {
      var stamped = new URLSearchParams(location.search).get("now");
      if (stamped) {
        var parsed = new Date(stamped);
        if (!isNaN(parsed.getTime())) now = parsed;
      }
    }
    return now;
  }
  function paintTeledentalStatus() {
    var badges = document.querySelectorAll("[data-teledental-status]");
    if (!badges.length) return;
    var open = teledentalOpen(statusNow());
    if (open === null) return;
    badges.forEach(function (badge) {
      var word = badge.querySelector(".status-word");
      var label = open ? (badge.getAttribute("data-online") || "Online") : (badge.getAttribute("data-offline") || "Offline");
      badge.classList.toggle("is-online", !!open);
      badge.classList.toggle("is-offline", !open);
      if (word) word.textContent = label;
    });
  }

  document.querySelectorAll("[data-close-message]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var panel = document.getElementById("message-emma");
      if (panel && panel.close) panel.close();
    });
  });
  var messageDialog = document.getElementById("message-emma");
  if (messageDialog) {
    messageDialog.addEventListener("click", function (event) {
      if (event.target === messageDialog) messageDialog.close();
    });
  }
  document.querySelectorAll("[data-hours-chip]").forEach(function (chip) {
    var open = officeOpen(new Date(), chip.getAttribute("data-schedule") || "standard");
    if (open === null) return;
    chip.textContent = open ? (chip.getAttribute("data-open") || "Open now") : (chip.getAttribute("data-closed") || "Closed");
  });
  if (document.querySelector("[data-teledental-status]") && teledentalOpen(new Date()) !== null) {
    paintTeledentalStatus();
    setInterval(paintTeledentalStatus, 60000);
    document.addEventListener("visibilitychange", function () {
      if (document.visibilityState === "visible") paintTeledentalStatus();
    });
  }
  document.querySelectorAll("[data-hours-glance]").forEach(function (panel) {
    var weekday = new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Denver",
      weekday: "long",
    }).format(new Date()).toLowerCase();
    var label = panel.getAttribute("data-today-label") || "Today";
    panel.querySelectorAll("tr[data-days]").forEach(function (row) {
      var days = (row.getAttribute("data-days") || "").split(/\s+/);
      if (days.indexOf(weekday) === -1) return;
      row.classList.add("is-today");
      row.setAttribute("aria-current", "date");
      var cell = row.querySelector("th");
      if (!cell || cell.querySelector(".today-pill")) return;
      var wrap = document.createElement("span");
      wrap.className = "today-day";
      while (cell.firstChild) wrap.appendChild(cell.firstChild);
      var pill = document.createElement("span");
      pill.className = "today-pill";
      pill.textContent = label;
      wrap.appendChild(pill);
      cell.appendChild(wrap);
    });
  });
  document.querySelectorAll(".clip-player").forEach(function (box) {
    var video = box.querySelector("video");
    var sound = box.querySelector(".clip-sound");
    var start = box.querySelector(".clip-start");
    var bar = box.querySelector(".clip-progress > span");
    if (!video || !sound || !bar) return;
    var playLabel = video.getAttribute("data-play-label") || "Play";
    var pauseLabel = video.getAttribute("data-pause-label") || "Pause";
    function setPlayState() {
      var playing = !video.paused && !video.ended;
      video.setAttribute("aria-label", playing ? pauseLabel : playLabel);
      if (start) start.hidden = playing;
    }
    function ensureSrc() {
      if (video.getAttribute("src") || video.querySelector("source")) return;
      var src = video.getAttribute("data-src");
      if (!src) return;
      video.src = src;
      video.load();
    }
    function togglePlay() {
      if (video.paused || video.ended) {
        ensureSrc();
        var pending = video.play();
        if (pending && pending.catch) pending.catch(function () {});
      } else {
        video.pause();
      }
    }
    video.pause();
    if (start) start.hidden = false;
    video.addEventListener("click", function (event) {
      event.preventDefault();
      togglePlay();
    });
    video.addEventListener("keydown", function (event) {
      if (event.key !== " " && event.key !== "Enter") return;
      event.preventDefault();
      togglePlay();
    });
    if (start) {
      start.addEventListener("click", function (event) {
        event.stopPropagation();
        ensureSrc();
        var pending = video.play();
        if (pending && pending.catch) pending.catch(function () {});
      });
    }
    video.addEventListener("play", setPlayState);
    video.addEventListener("pause", setPlayState);
    sound.addEventListener("click", function (event) {
      event.stopPropagation();
      video.muted = !video.muted;
      var spanish = document.documentElement.lang === "es";
      sound.setAttribute("aria-label", video.muted ? (spanish ? "Activar sonido" : "Unmute") : (spanish ? "Silenciar" : "Mute"));
      sound.setAttribute("aria-pressed", video.muted ? "false" : "true");
      if (!video.muted && video.paused) {
        ensureSrc();
        var pending = video.play();
        if (pending && pending.catch) pending.catch(function () {});
      }
    });
    video.addEventListener("timeupdate", function () {
      if (!video.duration) return;
      bar.style.width = ((video.currentTime / video.duration) * 100) + "%";
    });
    setPlayState();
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

  document.querySelectorAll("img[data-poster-fallback]").forEach(function (img) {
    function useFallback() {
      var fallback = img.getAttribute("data-poster-fallback");
      if (!fallback || img.getAttribute("src") === fallback) return;
      img.removeAttribute("data-poster-fallback");
      img.src = fallback;
    }
    img.addEventListener("error", useFallback);
    if (img.complete && img.naturalWidth === 0) useFallback();
  });

  var igRoot = document.querySelector("[data-ig-gallery]");
  if (igRoot) {
    function titleInstagramFrame(frame) {
      if (!frame || frame.tagName !== "IFRAME") return;
      if ((frame.getAttribute("title") || "").replace(/\s+/g, "")) return;
      var row = frame.closest(".meet-row");
      var heading = row;
      while (heading && heading.tagName !== "H3") heading = heading.previousElementSibling;
      var article = frame.closest("article");
      var caption = article && article.querySelector("p");
      var text = (caption && caption.textContent.trim()) || (heading && heading.textContent.trim()) || "";
      frame.setAttribute("title", text ? text + " on Instagram" : "Instagram");
    }
    function titleInstagramFrames(root) {
      if (!root || root.nodeType !== 1) return;
      if (root.tagName === "IFRAME") titleInstagramFrame(root);
      if (root.querySelectorAll) root.querySelectorAll("iframe").forEach(titleInstagramFrame);
    }
    new MutationObserver(function (records) {
      records.forEach(function (record) {
        record.addedNodes.forEach(function (node) {
          if (node && node.nodeType === 1) titleInstagramFrames(node);
        });
      });
    }).observe(igRoot, { childList: true, subtree: true });
    function processInstagram() {
      if (window.instgrm && window.instgrm.Embeds) window.instgrm.Embeds.process();
      titleInstagramFrames(igRoot);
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

  window.dataLayer = window.dataLayer || [];
  var OFFICE_BY_TEL = {
    "+18014654490": "Payson",
    "8014654490": "Payson",
    "+18017945428": "Spanish Fork",
    "8017945428": "Spanish Fork",
    "+18014916920": "Springville",
    "8014916920": "Springville"
  };
  function track(eventName, params) {
    var payload = {};
    if (params) {
      Object.keys(params).forEach(function (key) {
        var value = params[key];
        if (value == null || value === "") return;
        payload[key] = String(value).slice(0, 120);
      });
    }
    // GA4 is loaded with gtag.js, not Tag Manager. A plain {event: name}
    // object never becomes a GA4 event, which is why call and form counts stayed at 0.
    if (typeof window.gtag === "function") window.gtag("event", eventName, payload);
    else window.dataLayer.push(payload);
  }
  function officeForCall(node, href) {
    var id = node.getAttribute("data-office-id") || "";
    if (!id && node.closest) {
      var host = node.closest("[data-office-id]");
      if (host) id = host.getAttribute("data-office-id") || "";
    }
    if (id && OFFICE_NAMES[id]) return OFFICE_NAMES[id];
    var tel = String(href || "").replace(/^tel:/i, "").replace(/[^\d+]/g, "");
    return OFFICE_BY_TEL[tel] || OFFICE_BY_TEL[tel.replace(/^\+1/, "")] || "";
  }
  function isBookingControl(node, href, label) {
    if (node.hasAttribute("data-secure-appointments")) return true;
    if (/visit\/chat\/book|visita\/chat\/reservar|\/visit\/book\//i.test(href)) return true;
    return /request an appointment|request a new patient appointment|pedir cita|pedir una cita|solicitar una cita|solicitar una cita de paciente nuevo/i.test(label);
  }
  document.addEventListener("click", function (event) {
    var node = event.target.closest("a, button");
    if (!node) return;
    var href = node.getAttribute("href") || "";
    var label = (node.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80);
    var pageLocation = window.location.href;
    if (href.indexOf("tel:") === 0) {
      track("click_to_call", {
        link_url: href,
        page_location: pageLocation,
        office: officeForCall(node, href),
        label: label
      });
    } else if (isBookingControl(node, href, label)) {
      track("booking_click", {
        link_text: label,
        link_url: href || pageLocation,
        page_location: pageLocation
      });
    } else if (/maps|Cómo llegar|Directions/i.test(href + " " + label)) track("directions_click", { label: label });
    else if (node.closest(".lang-pill")) track("language_toggle", { language: node.getAttribute("lang") || label });
    else if (node.classList.contains("btn") || node.classList.contains("card")) track("cta_click", { label: label, path: href.split("?")[0] });
  });
  document.querySelectorAll("[data-open-message]").forEach(function (node) {
    node.addEventListener("click", function () {
      track("emma_open", { label: (node.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80) });
    });
  });
  document.querySelectorAll("[data-emma-fill]").forEach(function (node) {
    node.addEventListener("click", function () {
      track("emma_task_select", { label: (node.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80) });
    });
  });
  document.querySelectorAll("form").forEach(function (form) {
    var started = false;
    form.addEventListener("focusin", function () {
      if (started) return;
      started = true;
      track("form_start", { form_id: form.id || "form" });
    });
    form.addEventListener("submit", function () {
      if (form.getAttribute("data-ga-submitted") === "1") return;
      form.setAttribute("data-ga-submitted", "1");
      window.setTimeout(function () { form.removeAttribute("data-ga-submitted"); }, 1500);
      var kind = (form.querySelector('[name="form_type"]') || {}).value || form.id || "form";
      track("form_submit", {
        form_name: kind,
        form_id: form.id || "form",
        form_type: kind,
        page_location: window.location.href
      });
      if (kind === "appointment_request" || kind === "message") track("generate_lead", { form_type: kind });
    });
  });

  var show = document.querySelector("[data-hero-show]");
  if (show) {
    var slides = Array.prototype.slice.call(show.querySelectorAll("[data-hero-slide]"));
    var dots = Array.prototype.slice.call(show.querySelectorAll("[data-hero-dot]"));
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var index = 0;
    var timer = null;
    var paused = false;
    var INTERVAL = 3000;
    function preload() {
      var next = slides[1];
      if (!next) return;
      next.querySelectorAll("img").forEach(function (img) {
        var picture = img.closest("picture");
        var source = picture && picture.querySelector("source[type='image/webp']");
        var srcset = source && source.getAttribute("srcset");
        var src = "";
        if (srcset) src = srcset.split(",")[0].trim().split(" ")[0];
        if (!src) src = img.currentSrc || img.getAttribute("src");
        if (!src) return;
        var pre = new Image();
        pre.src = src;
      });
    }
    function go(next) {
      index = ((next % slides.length) + slides.length) % slides.length;
      slides.forEach(function (slide, i) { slide.classList.toggle("is-on", i === index); });
      dots.forEach(function (dot, i) {
        var on = i === index;
        dot.setAttribute("aria-selected", on ? "true" : "false");
        dot.tabIndex = on ? 0 : -1;
      });
    }
    function stop() {
      if (timer) {
        clearInterval(timer);
        timer = null;
      }
    }
    function start() {
      stop();
      if (reduce || paused || slides.length < 2) return;
      timer = setInterval(function () { go(index + 1); }, INTERVAL);
    }
    function manual(next) {
      go(next);
      if (!reduce) start();
    }
    preload();
    if (!reduce) {
      dots.forEach(function (dot) {
        dot.addEventListener("click", function () {
          manual(Number(dot.getAttribute("data-hero-dot")));
        });
      });
      var prevBtn = show.querySelector("[data-hero-prev]");
      var nextBtn = show.querySelector("[data-hero-next]");
      if (prevBtn) prevBtn.addEventListener("click", function () { manual(index - 1); });
      if (nextBtn) nextBtn.addEventListener("click", function () { manual(index + 1); });
      show.addEventListener("keydown", function (event) {
        if (event.key === "ArrowLeft") {
          event.preventDefault();
          manual(index - 1);
        } else if (event.key === "ArrowRight") {
          event.preventDefault();
          manual(index + 1);
        }
      });
      show.addEventListener("mouseenter", function () { paused = true; stop(); });
      show.addEventListener("mouseleave", function () { paused = false; start(); });
      var touchX = 0;
      var touchY = 0;
      show.addEventListener("touchstart", function (event) {
        var t = event.changedTouches[0];
        touchX = t.clientX;
        touchY = t.clientY;
      }, { passive: true });
      show.addEventListener("touchend", function (event) {
        var t = event.changedTouches[0];
        var dx = t.clientX - touchX;
        var dy = t.clientY - touchY;
        if (Math.abs(dx) < 48 || Math.abs(dx) < Math.abs(dy)) return;
        manual(dx < 0 ? index + 1 : index - 1);
      }, { passive: true });
      start();
    }
    var box = document.getElementById("hero-lightbox");
    var full = box && box.querySelector("video");
    var opener = null;
    function openFilm() {
      if (!box || !full) return;
      opener = document.activeElement;
      if (!full.getAttribute("src")) {
        full.src = full.getAttribute("data-src");
      }
      full.muted = false;
      if (box.showModal) box.showModal();
      var pending = full.play();
      if (pending && pending.catch) pending.catch(function () {});
    }
    function closeFilm() {
      if (!box) return;
      if (full) { full.pause(); full.muted = true; }
      if (box.open && box.close) box.close();
      if (opener && opener.focus) opener.focus();
    }
    var openBtn = show.querySelector("[data-hero-open]");
    if (openBtn) openBtn.addEventListener("click", openFilm);
    if (box) {
      box.querySelectorAll("[data-hero-close]").forEach(function (btn) {
        btn.addEventListener("click", closeFilm);
      });
      box.addEventListener("click", function (event) {
        if (event.target === box) closeFilm();
      });
      box.addEventListener("cancel", function (event) {
        event.preventDefault();
        closeFilm();
      });
    }
  }
  if (typeof CascadeChat !== "undefined" && CascadeChat.bindSpeech) CascadeChat.bindSpeech(document);
  document.querySelectorAll(".chat-composer textarea").forEach(function (field) {
    if (!field.getAttribute("enterkeyhint")) field.setAttribute("enterkeyhint", "send");
  });
  document.addEventListener("keydown", function (event) {
    var field = event.target;
    if (!field || field.tagName !== "TEXTAREA") return;
    if (!field.closest || !field.closest(".chat-composer")) return;
    if (event.key !== "Enter" || event.shiftKey || event.isComposing || event.repeat) return;
    event.preventDefault();
    var form = field.form;
    if (!form || form.hidden) return;
    var send = form.querySelector('[type="submit"]');
    if (field.disabled || field.readOnly || (send && send.disabled)) return;
    if (form.dataset.sending) return;
    if (form.hasAttribute("data-book-chat") && form.dataset.slotSent) return;
    var text = (field.value || "").trim();
    if (!text && field.required) return;
    if (typeof form.requestSubmit === "function") form.requestSubmit(send || undefined);
    else form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  });
  document.querySelectorAll("[data-book-chat][data-chat-composer]").forEach(function (node) {
    node.hidden = false;
  });
  probeChat().then(applyChatAvailability);
  document.querySelectorAll("[data-emma]").forEach(function (root) {
    var endpoint = relayBase();
    var preview = new URLSearchParams(location.search).get("chat") === "preview";
    var live = preview && !endpoint;
    var chat = root.querySelector("[data-emma-chat]");
    var launchers = root.querySelectorAll("[data-open-emma]");
    var typeField = root.querySelector("[data-emma-type-field]");
    var lang = document.documentElement.lang === "es" ? "es" : "en";
    function setType(value) {
      if (value) root.setAttribute("data-patient-type", value);
      if (typeField) typeField.value = value || "";
      launchers.forEach(function (btn) {
        if (!btn.hasAttribute("data-emma-pick")) return;
        btn.setAttribute("aria-pressed", btn.getAttribute("data-patient-type") === value ? "true" : "false");
      });
    }
    function openLiveChat(focus) {
      if (!chat) return;
      chat.hidden = false;
      if (root.querySelector("#ask-office-form")) root.classList.add("is-live-chat");
      if (!focus) return;
      var name = chat.querySelector("[name=name]");
      if (name) name.focus();
    }
    function needsPatientType() {
      return !!root.querySelector("[data-emma-pick]") && !root.querySelector('[data-emma-pick][aria-pressed="true"]');
    }
    function showTypePrompt() {
      root.querySelectorAll("[data-ask-type-prompt]").forEach(function (node) {
        node.hidden = false;
      });
    }
    launchers.forEach(function (btn) {
      btn.addEventListener("click", function () {
        setType(btn.getAttribute("data-patient-type") || root.getAttribute("data-patient-type") || "");
        if (live) {
          openLiveChat(true);
          return;
        }
        probeChat().then(function (ok) {
          if (!ok) return;
          live = true;
          openLiveChat(true);
        });
      });
    });
    if (live) {
      launchers.forEach(function (btn) {
        if (!btn.hasAttribute("data-emma-pick")) btn.hidden = false;
      });
    }
    probeChat().then(function (ok) {
      if (!ok) return;
      live = true;
      launchers.forEach(function (btn) {
        if (!btn.hasAttribute("data-emma-pick")) btn.hidden = false;
      });
      if (chat && chat.querySelector("[name=message]")) openLiveChat(false);
    });
    var send = root.querySelector("[data-emma-send]");
    if (send) {
      send.addEventListener("submit", function (event) {
        event.preventDefault();
        if (needsPatientType()) {
          showTypePrompt();
          return;
        }
        var nameInput = send.querySelector("[name=name]");
        var name = nameInput ? nameInput.value.trim() : "";
        if (!name) {
          if (nameInput) nameInput.focus();
          return;
        }
        var messageInput = send.querySelector("[name=message]");
        var question = messageInput ? messageInput.value.trim() : "";
        if (messageInput && !question) {
          messageInput.focus();
          return;
        }
        var log = root.querySelector("[data-emma-log]");
        if (question && answerLocally(log, question, messageInput)) return;
        if (!endpoint || typeof CascadeChat === "undefined") {
          if (log) {
            var preview = document.createElement("p");
            preview.textContent = lang === "es" ? "Esto es una vista previa. Nada se envió." : "This is a preview. Nothing was sent.";
            log.appendChild(preview);
          }
          return;
        }
        var kind = root.getAttribute("data-patient-type") === "EXISTING PATIENT" ? "existing" : "new";
        var context = (root.getAttribute("data-context") || "").toLowerCase();
        var topic = "ask";
        if (context.indexOf("change") >= 0) topic = "change";
        else if (context.indexOf("appointment") >= 0 || context.indexOf("book") >= 0) topic = "book";
        var spoken = question || name;
        var text = "[topic: " + topic + " | lang: " + lang + "] " + spoken;
        if (log) CascadeChat.bubble(log, "user", spoken);
        if (messageInput) messageInput.value = "";
        var typing = log ? CascadeChat.typing(log, lang === "es" ? "La oficina está escribiendo" : "The office is typing") : null;
        CascadeChat.send(kind, name, text).then(function () {
          CascadeChat.setSink(function (reply) {
            if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
            typing = null;
            if (log) CascadeChat.bubble(log, "emma", reply.text);
          });
          CascadeChat.startPolling();
        }).catch(function () {
          if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
          applyChatAvailability(false);
        });
      });
    }
    var bookChat = root.querySelector("[data-book-chat]");
    if (bookChat) {
      if (!bookChat.hasAttribute("data-change-chat")) {
        ["phone", "email"].forEach(function (fieldName) {
          var field = bookChat[fieldName];
          if (!field) return;
          field.addEventListener("input", function () {
            field.setCustomValidity("");
          });
        });
      }
      bookChat.addEventListener("submit", function (event) {
        event.preventDefault();
        var isChange = bookChat.hasAttribute("data-change-chat");
        var status = bookChat.querySelector("[data-book-status]");
        function say(text) {
          if (status) status.textContent = text;
        }
        if (bookChat.dataset.sending || bookChat.dataset.slotSent) return;
        if (!isChange) {
          if (bookChat.phone) bookChat.phone.setCustomValidity("");
          if (bookChat.email) bookChat.email.setCustomValidity("");
        }
        if (bookChat.reportValidity && !bookChat.reportValidity()) return;
        var first = (bookChat.first_name.value || "").trim();
        var last = (bookChat.last_name.value || "").trim();
        var name = [first, last].filter(Boolean).join(" ");
        var phone = bookChat.phone ? (bookChat.phone.value || "").trim() : "";
        var email = bookChat.email ? (bookChat.email.value || "").trim() : "";
        var smsConsent = !!(bookChat.sms_consent && bookChat.sms_consent.checked);
        if (!name) {
          bookChat.first_name.focus();
          return;
        }
        var kind = root.getAttribute("data-patient-type") === "EXISTING PATIENT" ? "existing" : "new";
        var officeId = bookChat.dataset.pickedOfficeKey || pickedOfficeId();
        if (!officeId) {
          say(lang === "es" ? "Elija la oficina." : "Choose the office.");
          var pick = document.querySelector("[data-chat-office]");
          if (pick) pick.focus();
          return;
        }
        var officeName = OFFICE_NAMES[officeId] || bookChat.dataset.pickedOffice || "";
        if (bookChat.elements && bookChat.elements.namedItem("office")) bookChat.elements.namedItem("office").value = officeId;
        var emergency = (root.getAttribute("data-context") || "").indexOf("emergency") >= 0;
        var note = emergency
          ? ((lang === "es" ? "Necesito un examen enfocado en mi emergencia en " : "I need a focused exam on my emergency at ") + officeName + ".")
          : ((lang === "es" ? "Quisiera pedir una cita en " : "I would like to request an appointment at ") + officeName + ".");
        if (isChange) {
          var asked = bookChat.message ? (bookChat.message.value || "").trim() : "";
          var changeLog = document.querySelector("[data-book-log]");
          if (asked && answerLocally(changeLog, asked, bookChat.message)) return;
          kind = "existing";
          var detail = asked;
          note = (lang === "es" ? "Quisiera modificar mi cita en " : "I would like to modify my appointment at ") + officeName + ".";
          if (detail) note += " " + detail;
          note = bookContactNote(note, name, phone, email, lang, smsConsent);
        } else {
          var requestField = document.querySelector("[data-slot-request]");
          var pickedLine = (bookChat.dataset.picked || (requestField ? requestField.value : "") || "").trim();
          if (pickedLine) note = pickedLine;
          var extra = bookChat.message ? (bookChat.message.value || "").trim() : "";
          if (extra) note = note.replace(/\.$/, "") + ". " + extra;
          note = bookContactNote(note, name, phone, email, lang, smsConsent);
        }
        var topic = isChange ? "change" : (emergency ? "emergency-limited-exam" : "book");
        var relayNote = note;
        if (emergency) {
          relayNote = "Emergency / Limited Exam request. Please schedule a 30-minute Limited Exam + PA. " + note;
        }
        var text = "[topic: " + topic + " | lang: " + lang + "] " + relayNote;
        if (!endpoint || typeof CascadeChat === "undefined") {
          applyChatAvailability(false);
          return;
        }
        var slotPicked = !isChange && !!bookChat.dataset.pickedStart;
        var needContact = !isChange && !phone && !email;
        var hold = "";
        if (slotPicked && needContact) hold = bookSecureContactMessage(lang);
        else if (slotPicked) hold = bookHoldMessage(lang);
        if (needContact) bookChat.dataset.needContact = "1";
        else delete bookChat.dataset.needContact;
        bookChat.dataset.sending = "1";
        showBookChat();
        var log = document.querySelector("[data-book-log]") || bookChat.querySelector(".ask-log");
        if (log) log.hidden = false;
        if (log) {
          var shownNote = bookChat.querySelector("[data-appointment-no-sms]")
            ? note.replace(/, (?:SMS consent|Consentimiento SMS): no$/, "")
            : note;
          CascadeChat.bubble(log, "user", shownNote);
        }
        if (hold && log) CascadeChat.bubble(log, "emma", hold);
        else if (!isChange && log) {
          if (!emergency) {
            CascadeChat.bubble(
              log,
              "emma",
              lang === "es"
                ? "¿Le gustaría uno de los horarios que aparecen en esta página?"
                : "Would you like one of the openings listed on this page?"
            );
          }
          if (needContact) CascadeChat.bubble(log, "emma", bookNeedContactMessage(lang));
        }
        say("");
        var waitLabel = slotPicked
          ? bookSecureWaitLabel(lang)
          : (lang === "es" ? "La oficina está escribiendo" : "The office is typing");
        var typing = log ? CascadeChat.typing(log, waitLabel, slotPicked ? waitLabel : "") : null;
        saveBookChatState();
        CascadeChat.send(kind, name, text).then(function () {
          delete bookChat.dataset.sending;
          if (slotPicked) {
            bookChat.dataset.slotSent = note;
            try {
              sessionStorage.setItem("cascade-slot-sent", (bookChat.dataset.pickedOfficeKey || "") + "|" + (bookChat.dataset.pickedStart || ""));
              sessionStorage.setItem("cascade-slot-chat", JSON.stringify({note: note, hold: hold, name: name}));
            } catch (error) {}
          }
          CascadeChat.setSink(function (reply) {
            if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
            typing = null;
            if (log) CascadeChat.bubble(log, "emma", reply.text);
            else say(reply.text);
            saveBookChatState();
          });
          CascadeChat.startPolling();
          saveBookChatState();
        }).catch(function () {
          delete bookChat.dataset.sending;
          if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
          var card = document.querySelector(".request-compact");
          if (card) {
            card.classList.remove("is-chatting");
            if (slotPicked) card.classList.add("is-picking");
          }
          bookChat.hidden = false;
          var replyForm = document.querySelector("[data-book-reply]");
          if (replyForm) replyForm.hidden = true;
          var pickedBanner = document.querySelector("[data-slot-picked]");
          if (pickedBanner && slotPicked) pickedBanner.hidden = false;
          applyChatAvailability(false);
        });
      });
      var reply = document.querySelector("[data-book-reply]");
      if (reply) {
        reply.addEventListener("submit", function (event) {
          event.preventDefault();
          var message = (reply.message.value || "").trim();
          if (!message) {
            reply.message.focus();
            return;
          }
          var log = document.querySelector("[data-book-log]");
          if (answerLocally(log, message, reply.message)) return;
          if (typeof CascadeChat === "undefined") return;
          var first = bookChat.first_name ? (bookChat.first_name.value || "").trim() : "";
          var last = bookChat.last_name ? (bookChat.last_name.value || "").trim() : "";
          var name = [first, last].filter(Boolean).join(" ");
          var outbound = message;
          if (bookChat.dataset.needContact) {
            var contact = extractContact(message);
            if (contact.phone && bookChat.phone) bookChat.phone.value = contact.phone;
            if (contact.email && bookChat.email) bookChat.email.value = contact.email;
            if (contact.phone || contact.email) {
              delete bookChat.dataset.needContact;
              outbound = bookContactNote(message, name, contact.phone, contact.email, lang, !!(bookChat.sms_consent && bookChat.sms_consent.checked));
            }
          }
          if (log) CascadeChat.bubble(log, "user", message);
          reply.message.value = "";
          var typing = log ? CascadeChat.typing(log, lang === "es" ? "La oficina está escribiendo" : "The office is typing") : null;
          saveBookChatState();
          var bookRoot = document.querySelector("[data-emma][data-context]");
          var bookContext = bookRoot ? (bookRoot.getAttribute("data-context") || "") : "";
          var bookTopic = bookContext.indexOf("emergency") >= 0 ? "emergency-limited-exam" : "book";
          if (bookTopic === "emergency-limited-exam" && outbound.indexOf("Limited Exam") < 0) {
            outbound = "Emergency / Limited Exam request. Please schedule a 30-minute Limited Exam + PA. " + outbound;
          }
          CascadeChat.send("new", name, "[topic: " + bookTopic + " | lang: " + lang + "] " + outbound).then(function () {
            CascadeChat.setSink(function (replyMsg) {
              if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
              typing = null;
              if (log) CascadeChat.bubble(log, "emma", replyMsg.text);
              if (bookChat.dataset.needContact && log) {
                CascadeChat.bubble(log, "emma", bookNeedContactMessage(lang));
              }
              saveBookChatState();
            });
            CascadeChat.startPolling();
            saveBookChatState();
          }).catch(function () {
            if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
            applyChatAvailability(false);
          });
        });
      }
    }
    var officeForm = root.querySelector("[data-emma-office-form]");
    if (officeForm) {
      launchers.forEach(function (btn) {
        if (!btn.hasAttribute("data-emma-pick")) return;
        btn.addEventListener("click", function () {
          root.querySelectorAll("[data-ask-type-prompt]").forEach(function (node) {
            node.hidden = true;
          });
        });
      });
      officeForm.addEventListener("submit", function (event) {
        if (needsPatientType()) {
          event.preventDefault();
          showTypePrompt();
        }
      });
    }
  });
  (function initBookChatPersist() {
    var form = document.querySelector("[data-book-chat]");
    if (!form) return;
    window.__cascadeBookChatRestored = restoreBookChatState();
    document.querySelectorAll("[data-chat-clear]").forEach(function (btn) {
      btn.addEventListener("click", function () { resetBookChat(); });
    });
    form.addEventListener("input", saveBookChatState);
    var replyPersist = document.querySelector("[data-book-reply]");
    if (replyPersist) replyPersist.addEventListener("input", saveBookChatState);
    var logPersist = document.querySelector("[data-book-log]");
    if (logPersist && window.MutationObserver) {
      new MutationObserver(function () { saveBookChatState(); }).observe(logPersist, {childList: true, subtree: true});
    }
    document.addEventListener("cascade-office", function () {
      saveBookChatState();
    });
  })();
  (function loadSlots() {
    var box = document.querySelector("[data-slots]");
    if (!box) return;
    var lang = document.documentElement.lang === "es" ? "es" : "en";
    var locale = lang === "es" ? "es-US" : "en-US";
    var endpoint = (typeof SLOTS_ENDPOINT === "string" ? SLOTS_ENDPOINT : "").trim();
    var loading = box.querySelector("[data-slots-loading]");
    var skel = box.querySelector("[data-slots-skel]");
    var staticList = box.querySelector("[data-slots-static]");
    var empty = box.querySelector("[data-slots-empty]");
    var none = box.querySelector("[data-slots-none]");
    var live = box.querySelector("[data-slots-live]");
    var sampleEl = box.querySelector("[data-slots-sample]");
    var updatedEl = box.querySelector("[data-slots-updated]");
    var form = document.querySelector("[data-book-chat]");
    var officePick = form && form.elements ? form.elements.namedItem("office") : null;
    if (!officePick) officePick = document.querySelector('.book-office-first select[name="office"]');
    var params = new URLSearchParams(location.search);
    var host = location.hostname;
    var mocking = (host === "localhost" || host === "127.0.0.1" || host === "[::1]") && params.get("mockslots") === "1";
    var slots = [];
    var haveData = false;
    var liveFresh = false;
    var pulling = false;
    var REFRESH_MS = 60000;
    var FETCH_MS = 45000;
    var RETRY_LIMIT = 3;
    var RETRY_DEFAULT = 5;
    var RETRY_CAP = 15;
    var CACHE_MS = 30 * 60 * 1000;
    var CACHE_KEY = "cascade-open-slots";
    var OFFICES = {"payson": "Payson", "springville": "Springville", "spanish fork": "Spanish Fork"};
    var OFFICE_ORDER = ["Payson", "Spanish Fork", "Springville"];
    var gapText = box.getAttribute("data-slots-gap") || "No openings this week";
    var SEARCH_MS = 1000;
    var searchStarted = Date.now();
    var revealed = false;

    // Shape adapter. Confirmed feed:
    // {slots:[{office:"Payson"|"Springville"|"Spanish Fork", start:ISO, provider_type:"hygienist"}], updated:ISO}
    // Each start is a 60-minute new-patient cleaning. No headquarters office.
    function adaptSlots(payload) {
      if (!payload || typeof payload !== "object" || !Array.isArray(payload.slots)) return null;
      var now = Date.now();
      var next = [];
      payload.slots.forEach(function (item) {
        if (!item || typeof item !== "object") return;
        var office = OFFICES[String(item.office || "").trim().toLowerCase()];
        var start = String(item.start || "").trim();
        var when = new Date(start).getTime();
        if (!office || !start || isNaN(when) || when <= now) return;
        if (item.provider_type !== "hygienist") return;
        next.push({office: office, start: start, provider_type: "hygienist"});
      });
      next.sort(function (a, b) { return a.start < b.start ? -1 : a.start > b.start ? 1 : 0; });
      return {slots: next, updated: payload.updated ? String(payload.updated) : ""};
    }

    function officeId(name) {
      var key = String(name || "").toLowerCase().replace(/&/g, " and ").replace(/[^a-z0-9]+/g, "_").replace(/^_|_$/g, "");
      if (key === "spanishfork") return "spanish_fork";
      return key;
    }

    function slotHref(slot) {
      var next = new URLSearchParams(location.search);
      next.set("office", officeId(slot.office));
      next.set("start", slot.start);
      return location.pathname + "?" + next.toString();
    }

    function formatWhen(slot) {
      var parsed = new Date(slot.start);
      if (lang !== "en") {
        return new Intl.DateTimeFormat(locale, {
          timeZone: "America/Denver",
          weekday: "short",
          month: "short",
          day: "numeric",
          hour: "numeric",
          minute: "2-digit"
        }).format(parsed);
      }
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        weekday: "short",
        month: "short",
        day: "numeric",
        hour: "numeric",
        minute: "2-digit"
      }).formatToParts(parsed).forEach(function (part) {
        if (part.type !== "literal") map[part.type] = part.value;
      });
      return map.weekday + " " + map.month + " " + map.day + ", " + map.hour + ":" + map.minute + " " + map.dayPeriod;
    }

    function formatLine(slot) {
      return slot.office + ", " + formatDay(slot.start) + ", " + formatTime(slot.start);
    }

    function paintUpdated(iso) {
      if (!updatedEl) return;
      var parsed = new Date(iso);
      if (!iso || isNaN(parsed.getTime())) {
        updatedEl.hidden = true;
        return;
      }
      var clock = new Intl.DateTimeFormat(locale, {
        timeZone: "America/Denver",
        hour: "numeric",
        minute: "2-digit"
      }).format(parsed);
      updatedEl.hidden = false;
      updatedEl.textContent = (lang === "es" ? "Actualizado " : "Updated ") + clock;
    }

    function denverParts(iso) {
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        weekday: "short",
        month: "short",
        day: "numeric",
        year: "numeric",
        hour: "numeric",
        minute: "2-digit",
        hourCycle: "h23"
      }).formatToParts(new Date(iso)).forEach(function (part) {
        if (part.type !== "literal") map[part.type] = part.value;
      });
      return map;
    }

    function formatTime(iso) {
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        hour: "numeric",
        minute: "2-digit"
      }).formatToParts(new Date(iso)).forEach(function (part) {
        if (part.type !== "literal") map[part.type] = part.value;
      });
      return map.hour + ":" + map.minute + " " + map.dayPeriod;
    }

    function formatDay(iso) {
      if (lang === "es") {
        return new Intl.DateTimeFormat("es-US", {
          timeZone: "America/Denver",
          weekday: "short",
          day: "numeric",
          month: "short"
        }).format(new Date(iso)).replace(/\./g, "").replace(/,/g, "").replace(/\sde\s/g, " ");
      }
      var map = denverParts(iso);
      return map.weekday + " " + map.month + " " + map.day;
    }

    function requestSentence(name, start) {
      if (lang === "es") {
        var date = new Intl.DateTimeFormat("es-US", {
          timeZone: "America/Denver",
          weekday: "long",
          day: "numeric",
          month: "long"
        }).format(new Date(start)).replace(",", "");
        return "Quisiera pedir una cita en " + name + " el " + date + " a las " + formatTime(start) + ".";
      }
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        weekday: "long",
        month: "short",
        day: "numeric",
        hour: "numeric",
        minute: "2-digit"
      }).formatToParts(new Date(start)).forEach(function (part) {
        if (part.type !== "literal") map[part.type] = part.value;
      });
      return "I would like to request an appointment at " + name + " on " + map.weekday + ", " + map.month + " " + map.day + " at " + map.hour + ":" + map.minute + " " + map.dayPeriod + ".";
    }

    function pickedConfirm(name, start) {
      if (lang === "es") {
        var parts = {};
        new Intl.DateTimeFormat("es-US", {
          timeZone: "America/Denver",
          weekday: "long",
          day: "numeric",
          month: "short"
        }).formatToParts(new Date(start)).forEach(function (part) {
          if (part.type !== "literal") parts[part.type] = part.value.replace(/\./g, "");
        });
        return "Usted eligió: " + name + ", " + parts.weekday + ", " + parts.day + " " + parts.month + ", " + formatTime(start);
      }
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        weekday: "long",
        month: "short",
        day: "numeric",
        hour: "numeric",
        minute: "2-digit"
      }).formatToParts(new Date(start)).forEach(function (part) {
        if (part.type !== "literal") map[part.type] = part.value;
      });
      return "You picked: " + name + ", " + map.weekday + ", " + map.month + " " + map.day + ", " + map.hour + ":" + map.minute + " " + map.dayPeriod;
    }

    function showPickedBanner(line, confirmText) {
      var banner = document.querySelector("[data-slot-picked]");
      if (!banner) return;
      banner.hidden = false;
      var field = banner.querySelector("[data-slot-request]");
      if (field) field.value = line || "";
      var shown = banner.querySelector("[data-slot-picked-line]");
      if (shown) shown.textContent = confirmText || line || "";
    }

    function cardFor(slot) {
      var link = document.createElement("a");
      link.className = "slots-card";
      link.href = slotHref(slot);
      link.textContent = formatTime(slot.start);
      link.setAttribute("aria-label", formatLine(slot));
      return link;
    }

    function hideList() {
      if (loading) loading.hidden = true;
      if (skel) skel.hidden = true;
      if (staticList) {
        staticList.hidden = true;
        staticList.textContent = "";
      }
    }

    function setLive(on) {
      liveFresh = !!on;
      if (!live) return;
      live.hidden = !liveFresh;
    }

    function showEmpty() {
      haveData = false;
      slots = [];
      hideList();
      setLive(false);
      if (none) none.hidden = true;
      if (empty) empty.hidden = false;
    }

    function showLoading() {
      if (haveData && revealed) return;
      if (empty) empty.hidden = true;
      if (none) none.hidden = true;
      setLive(false);
      if (staticList) staticList.hidden = true;
      if (loading) loading.hidden = false;
      if (skel) skel.hidden = false;
    }

    function showList() {
      if (loading) loading.hidden = true;
      if (skel) skel.hidden = true;
      if (empty) empty.hidden = true;
      setLive(liveFresh);
      if (sampleEl) sampleEl.hidden = !mocking;
      if (staticList) staticList.hidden = false;
    }

    function columnOffices() {
      var id = document.documentElement.getAttribute("data-office") || "";
      if (!id) return OFFICE_ORDER;
      var lookup = id === "spanish_fork" ? "spanish fork" : id;
      var name = OFFICES[lookup] || "";
      return name ? [name] : OFFICE_ORDER;
    }

    function renderStatic() {
      if (!staticList) return;
      staticList.textContent = "";
      var columns = columnOffices();
      var any = slots.some(function (slot) { return columns.indexOf(slot.office) >= 0; });
      if (!slots.length) {
        if (none) none.hidden = false;
        return;
      }
      if (none) none.hidden = true;
      if (!any && columns.length === OFFICE_ORDER.length) return;
      var days = [];
      var byDay = {};
      slots.forEach(function (slot) {
        var parts = denverParts(slot.start);
        var key = parts.year + "-" + parts.month + "-" + parts.day;
        if (!byDay[key]) {
          byDay[key] = {label: formatDay(slot.start), offices: {}};
          days.push(key);
        }
        if (!byDay[key].offices[slot.office]) byDay[key].offices[slot.office] = [];
        byDay[key].offices[slot.office].push(slot);
      });
      var table = document.createElement("table");
      table.className = "slots-table";
      if (columns.length === 1) table.classList.add("is-one-office");
      var head = document.createElement("thead");
      var headRow = document.createElement("tr");
      var dayHead = document.createElement("th");
      dayHead.scope = "col";
      var dayLabel = document.createElement("span");
      dayLabel.className = "sr";
      dayLabel.textContent = lang === "es" ? "Día" : "Day";
      dayHead.appendChild(dayLabel);
      headRow.appendChild(dayHead);
      columns.forEach(function (office) {
        var th = document.createElement("th");
        th.scope = "col";
        th.textContent = office;
        headRow.appendChild(th);
      });
      head.appendChild(headRow);
      table.appendChild(head);
      var body = document.createElement("tbody");
      days.forEach(function (key) {
        var day = byDay[key];
        var row = document.createElement("tr");
        var label = document.createElement("th");
        label.scope = "row";
        label.textContent = day.label;
        row.appendChild(label);
        columns.forEach(function (office) {
          var cell = document.createElement("td");
          var mine = day.offices[office] || [];
          if (!mine.length) {
            cell.className = "slots-dash";
            cell.textContent = "–";
          } else {
            mine.forEach(function (slot) {
              cell.appendChild(cardFor(slot));
            });
          }
          row.appendChild(cell);
        });
        body.appendChild(row);
      });
      table.appendChild(body);
      staticList.appendChild(table);
    }

    document.addEventListener("cascade-office", function () {
      if (haveData) renderStatic();
    });

    function signature(list) {
      return list.map(function (slot) { return slot.office + "|" + slot.start; }).join("\n");
    }

    function dropPassed() {
      var now = Date.now();
      var kept = [];
      slots.forEach(function (slot) {
        if (new Date(slot.start).getTime() > now) kept.push(slot);
      });
      if (kept.length === slots.length) return false;
      slots = kept;
      return true;
    }

    function readCache() {
      try {
        var data = JSON.parse(localStorage.getItem(CACHE_KEY) || "null");
        if (!data || !data.saved || !Array.isArray(data.slots)) return null;
        if (Date.now() - data.saved > CACHE_MS) {
          localStorage.removeItem(CACHE_KEY);
          return null;
        }
        return adaptSlots({slots: data.slots, updated: data.updated || ""});
      } catch (error) {
        return null;
      }
    }

    function writeCache(feed) {
      if (mocking) return;
      try {
        localStorage.setItem(CACHE_KEY, JSON.stringify({
          saved: Date.now(),
          updated: feed.updated || "",
          slots: feed.slots
        }));
      } catch (error) {}
    }

    function apply(feed, fromLive) {
      if (!feed) {
        if (!haveData) showEmpty();
        return;
      }
      haveData = true;
      setLive(!!fromLive && !mocking);
      paintUpdated(feed.updated);
      var prev = signature(slots);
      var nextSig = signature(feed.slots);
      if (prev && prev === nextSig) {
        paintUpdated(feed.updated);
        showList();
        return;
      }
      slots = feed.slots;
      showList();
      renderStatic();
    }

    function shiftFuture(iso) {
      var start = new Date(iso);
      var week = 7 * 24 * 60 * 60 * 1000;
      var guard = 0;
      while (start.getTime() <= Date.now() && guard < 520) {
        start = new Date(start.getTime() + week);
        guard += 1;
      }
      if (start.getTime() === new Date(iso).getTime()) return iso;
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        year: "numeric",
        month: "2-digit",
        day: "2-digit",
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
        hourCycle: "h23"
      }).formatToParts(start).forEach(function (part) { map[part.type] = part.value; });
      var hour = map.hour === "24" ? "00" : map.hour;
      var wall = Date.UTC(Number(map.year), Number(map.month) - 1, Number(map.day), Number(hour), Number(map.minute), Number(map.second));
      var offsetMin = Math.round((wall - start.getTime()) / 60000);
      var sign = offsetMin <= 0 ? "-" : "+";
      var abs = Math.abs(offsetMin);
      var off = sign + String(Math.floor(abs / 60)).padStart(2, "0") + ":" + String(abs % 60).padStart(2, "0");
      return map.year + "-" + map.month + "-" + map.day + "T" + hour + ":" + map.minute + ":" + map.second + off;
    }

    function mockPayload() {
      var raw = [
        ["Payson", "2026-12-21T14:00:00-07:00"],
        ["Spanish Fork", "2026-12-21T11:00:00-07:00"],
        ["Spanish Fork", "2026-12-21T15:00:00-07:00"],
        ["Springville", "2026-12-21T08:00:00-07:00"],
        ["Springville", "2026-12-21T10:00:00-07:00"],
        ["Springville", "2026-12-21T14:00:00-07:00"],
        ["Springville", "2026-12-21T15:00:00-07:00"],
        ["Springville", "2026-12-21T16:00:00-07:00"],
        ["Payson", "2026-12-22T07:00:00-07:00"],
        ["Payson", "2026-12-22T08:00:00-07:00"],
        ["Payson", "2026-12-22T09:00:00-07:00"],
        ["Payson", "2026-12-22T10:00:00-07:00"],
        ["Payson", "2026-12-22T11:00:00-07:00"],
        ["Spanish Fork", "2026-12-22T13:00:00-07:00"],
        ["Spanish Fork", "2026-12-22T14:00:00-07:00"],
        ["Spanish Fork", "2026-12-22T15:00:00-07:00"],
        ["Spanish Fork", "2026-12-22T16:00:00-07:00"],
        ["Springville", "2026-12-29T11:00:00-07:00"]
      ];
      var week = 7 * 24 * 60 * 60 * 1000;
      var shift = 0;
      while (new Date(raw[0][1]).getTime() + shift <= Date.now() && shift < 520 * week) shift += week;
      return {
        slots: raw.map(function (item) {
          return {
            office: item[0],
            start: shift ? new Date(new Date(item[1]).getTime() + shift).toISOString() : item[1],
            provider_type: "hygienist"
          };
        }),
        updated: new Date().toISOString()
      };
    }

    function retryWait(response) {
      var seconds = RETRY_DEFAULT;
      var raw = response && response.headers ? response.headers.get("Retry-After") : "";
      if (raw) {
        var asNumber = parseInt(raw, 10);
        if (String(asNumber) === String(raw).trim()) seconds = asNumber;
        else {
          var when = Date.parse(raw);
          if (!isNaN(when)) seconds = Math.ceil((when - Date.now()) / 1000);
        }
      }
      if (isNaN(seconds) || seconds < 0) seconds = RETRY_DEFAULT;
      if (seconds > RETRY_CAP) seconds = RETRY_CAP;
      return seconds * 1000;
    }

    function fetchOnce() {
      var controller = new AbortController();
      var timer = window.setTimeout(function () { controller.abort(); }, FETCH_MS);
      return fetch(endpoint, {signal: controller.signal, headers: {Accept: "application/json"}})
        .then(function (response) {
          window.clearTimeout(timer);
          if (!response.ok) {
            var error = new Error("status");
            error.wait = retryWait(response);
            throw error;
          }
          return response.json();
        })
        .then(function (data) {
          var feed = adaptSlots(data);
          if (!feed) {
            var shape = new Error("shape");
            shape.wait = RETRY_DEFAULT * 1000;
            throw shape;
          }
          return feed;
        })
        .catch(function (error) {
          window.clearTimeout(timer);
          if (!error.wait) error.wait = RETRY_DEFAULT * 1000;
          throw error;
        });
    }

    function reveal(feed, fromLive) {
      var wait = Math.max(0, SEARCH_MS - (Date.now() - searchStarted));
      window.setTimeout(function () {
        revealed = true;
        apply(feed, fromLive);
      }, wait);
    }

    function accept(feed, fromLive) {
      writeCache(feed);
      if (!revealed) reveal(feed, fromLive);
      else apply(feed, fromLive);
    }

    function pull() {
      if (mocking) {
        var sample = adaptSlots(mockPayload());
        if (sample) accept(sample, false);
        return;
      }
      if (!endpoint) {
        if (!haveData) showEmpty();
        return;
      }
      if (document.hidden || pulling) return;
      pulling = true;
      if (!haveData) showLoading();
      var failures = 0;
      function giveUp() {
        pulling = false;
        setLive(false);
        if (!haveData) showEmpty();
      }
      function attempt() {
        fetchOnce().then(function (feed) {
          pulling = false;
          accept(feed, true);
        }).catch(function (error) {
          failures += 1;
          if (failures > RETRY_LIMIT) {
            giveUp();
            return;
          }
          window.setTimeout(attempt, error.wait || (RETRY_DEFAULT * 1000));
        });
      }
      attempt();
    }

    if (officePick && officePick.options && params.get("office")) {
      var wanted = params.get("office");
      Array.prototype.forEach.call(officePick.options, function (opt) {
        if (opt.value === wanted) officePick.value = wanted;
      });
    }

    function carriedLine() {
      var about = (params.get("about") || "").trim();
      if (about === "This page has moved" || about === "Esta página se movió") about = "";
      var start = params.get("start") || "";
      var officeKey = params.get("office") || "";
      if (!officeKey && (about || start)) {
        officeKey = document.documentElement.getAttribute("data-office") || "";
      }
      var name = "";
      if (officeKey) {
        var lookup = officeKey === "spanish_fork" ? "spanish fork" : officeKey;
        name = OFFICES[lookup] || "";
      }
      var line = "";
      if (name && start && !isNaN(new Date(start).getTime())) {
        line = requestSentence(name, start);
        if (about) line = line.replace(/\.$/, "") + (lang === "es" ? ", sobre " : ", about ") + about + ".";
      } else if (about && name) {
        line = lang === "es"
          ? "Quisiera pedir una cita en " + name + " sobre " + about + "."
          : "I would like to request an appointment at " + name + " about " + about + ".";
      } else if (about) {
        line = lang === "es"
          ? "Quisiera pedir una cita sobre " + about + "."
          : "I would like to request an appointment about " + about + ".";
      } else if (params.get("office") && name) {
        line = lang === "es"
          ? "Quisiera pedir una cita en " + name + "."
          : "I would like to request an appointment at " + name + ".";
      }
      return line;
    }

    function scrollRequest() {
      var target = document.querySelector(".request-compact") || form;
      if (!target) return;
      window.requestAnimationFrame(function () {
        var header = document.querySelector(".site-header");
        var headerH = header ? Math.ceil(header.getBoundingClientRect().height) : 0;
        var top = target.getBoundingClientRect().top + window.scrollY - headerH - 12;
        window.scrollTo({top: Math.max(0, top), behavior: "smooth"});
      });
    }

    function pickSlot(officeKey, start) {
      var lookup = officeKey === "spanish_fork" ? "spanish fork" : officeKey;
      var officeName = OFFICES[lookup] || "";
      if (!officeName || !start || isNaN(new Date(start).getTime())) return;
      var line = requestSentence(officeName, start);
      showPickedBanner(line, pickedConfirm(officeName, start));
      var hidden = document.querySelector('[name="requested_start"]');
      if (hidden) hidden.value = start;
      if (form) {
        form.dataset.picked = line;
        form.dataset.pickedOffice = officeName;
        form.dataset.pickedOfficeKey = officeKey;
        form.dataset.pickedStart = start;
        delete form.dataset.slotSent;
        delete form.dataset.sending;
      }
      var card = document.querySelector(".request-compact");
      var alreadyChatting = !!(card && card.classList.contains("is-chatting"));
      if (card && !alreadyChatting) {
        card.classList.add("is-picking");
        card.classList.remove("is-chatting");
      }
      if (OFFICE_IDS.indexOf(officeKey) >= 0) applyOffice(officeKey, true);
      var first = form && form.first_name ? (form.first_name.value || "").trim() : "";
      var last = form && form.last_name ? (form.last_name.value || "").trim() : "";
      var cardNow = card;
      if (alreadyChatting && form && first && last) {
        var reply = document.querySelector("[data-book-reply]");
        var log = document.querySelector("[data-book-log]");
        var follow = line;
        if (log && typeof CascadeChat !== "undefined") CascadeChat.bubble(log, "user", follow);
        var typingNow = log && typeof CascadeChat !== "undefined"
          ? CascadeChat.typing(log, bookSecureWaitLabel(lang), bookSecureWaitLabel(lang))
          : null;
        if (typeof CascadeChat !== "undefined") {
          var followRoot = document.querySelector("[data-emma][data-context]");
          var followContext = followRoot ? (followRoot.getAttribute("data-context") || "") : "";
          var followTopic = followContext.indexOf("emergency") >= 0 ? "emergency-limited-exam" : "book";
          CascadeChat.send("new", [first, last].join(" "), "[topic: " + followTopic + " | lang: " + lang + "] " + follow).then(function () {
            CascadeChat.setSink(function (replyMsg) {
              if (typingNow && typingNow.parentNode) typingNow.parentNode.removeChild(typingNow);
              typingNow = null;
              if (log) CascadeChat.bubble(log, "emma", replyMsg.text);
            });
            CascadeChat.startPolling();
          }).catch(function () {
            if (typingNow && typingNow.parentNode) typingNow.parentNode.removeChild(typingNow);
            applyChatAvailability(false);
          });
        }
        if (reply && reply.message) reply.message.focus();
        scrollRequest();
        return;
      }
      if (form && first && last && !form.dataset.sending && !form.dataset.slotSent) {
        if (typeof form.requestSubmit === "function") form.requestSubmit();
        else form.dispatchEvent(new Event("submit", { cancelable: true, bubbles: true }));
        return;
      }
      scrollRequest();
      saveBookChatState();
      probeChat().then(function (ok) {
        applyChatAvailability(ok);
        if (ok && form && form.first_name && !form.hidden) form.first_name.focus();
      });
    }

    function restoreSentChat(officeKey, start) {
      var lookup = officeKey === "spanish_fork" ? "spanish fork" : officeKey;
      var officeName = OFFICES[lookup] || "";
      var log = document.querySelector("[data-book-log]");
      var saved = null;
      try { saved = JSON.parse(sessionStorage.getItem("cascade-slot-chat") || "null"); } catch (error) { saved = null; }
      showBookChat();
      if (form) {
        form.dataset.slotSent = "1";
        form.dataset.pickedOfficeKey = officeKey;
        form.dataset.pickedStart = start;
        if (officeName) form.dataset.pickedOffice = officeName;
      }
      if (log && typeof CascadeChat !== "undefined") {
        var note = saved && saved.note ? saved.note : (officeName ? requestSentence(officeName, start) : "");
        if (note) CascadeChat.bubble(log, "user", note);
        CascadeChat.bubble(log, "emma", (saved && saved.hold) || bookHoldMessage(lang));
        CascadeChat.setSink(function (reply) {
          if (log) CascadeChat.bubble(log, "emma", reply.text);
          scrollRequest();
        });
        CascadeChat.startPolling();
      }
      scrollRequest();
    }

    function applyPick() {
      var start = params.get("start") || "";
      var officeKey = params.get("office") || "";
      if (start && officeKey) {
        var sent = "";
        try { sent = sessionStorage.getItem("cascade-slot-sent") || ""; } catch (error) { sent = ""; }
        if (sent === officeKey + "|" + start) {
          restoreSentChat(officeKey, start);
          return;
        }
        pickSlot(officeKey, start);
        return;
      }
      var line = carriedLine();
      if (!line) return;
      showPickedBanner(line, line);
      var hidden = document.querySelector('[name="requested_start"]');
      if (hidden) hidden.value = start;
      if (form) form.dataset.picked = line;
    }
    if (!window.__cascadeBookChatRestored) applyPick();
    document.addEventListener("click", function (event) {
      var link = event.target.closest && event.target.closest(".slots-table a.slots-card");
      if (!link) return;
      event.preventDefault();
      var next = new URL(link.href, location.href);
      var officeKey = next.searchParams.get("office") || "";
      var start = next.searchParams.get("start") || "";
      history.replaceState(null, "", next.pathname + next.search + next.hash);
      params = new URLSearchParams(location.search);
      pickSlot(officeKey, start);
    });
    document.addEventListener("click", function (event) {
      var change = event.target.closest && event.target.closest("[data-slot-change]");
      if (!change) return;
      event.preventDefault();
      params.delete("office");
      params.delete("start");
      params.delete("about");
      var next = params.toString();
      history.replaceState(null, "", location.pathname + (next ? "?" + next : "") + location.hash);
      var banner = document.querySelector("[data-slot-picked]");
      if (banner) {
        banner.hidden = true;
        var field = banner.querySelector("[data-slot-request]");
        if (field) field.value = "";
        var shown = banner.querySelector("[data-slot-picked-line]");
        if (shown) shown.textContent = "";
      }
      var hidden = document.querySelector('[name="requested_start"]');
      if (hidden) hidden.value = "";
      if (form) {
        delete form.dataset.picked;
        delete form.dataset.pickedOffice;
        delete form.dataset.pickedOfficeKey;
        delete form.dataset.pickedStart;
      }
      var card = document.querySelector(".request-compact");
      if (card) card.classList.remove("is-picking");
      if (box && box.scrollIntoView) {
        var header = document.querySelector(".site-header");
        var headerH = header ? Math.ceil(header.getBoundingClientRect().height) : 0;
        var top = box.getBoundingClientRect().top + window.scrollY - headerH - 12;
        window.scrollTo({top: Math.max(0, top), behavior: "smooth"});
      }
    });
    if (endpoint || mocking) {
      window.setInterval(function () {
        if (!document.hidden) pull();
      }, REFRESH_MS);
      document.addEventListener("visibilitychange", function () {
        if (!document.hidden) pull();
      });
      window.setInterval(function () {
        if (!haveData) return;
        if (dropPassed()) renderStatic();
      }, REFRESH_MS);
    }
    showLoading();
    var remembered = readCache();
    if (remembered) {
      window.setTimeout(function () {
        if (!revealed) {
          revealed = true;
          apply(remembered, false);
        }
      }, SEARCH_MS);
    }
    pull();
  })();
  (function loadCompactOpenings() {
    var widgets = document.querySelectorAll("[data-next-openings]");
    if (!widgets.length) return;
    var lang = document.documentElement.lang === "es" ? "es" : "en";
    var locale = lang === "es" ? "es-US" : "en-US";
    var endpoint = (typeof SLOTS_ENDPOINT === "string" ? SLOTS_ENDPOINT : "").trim();
    var params = new URLSearchParams(location.search);
    var host = location.hostname;
    var mocking = (host === "localhost" || host === "127.0.0.1" || host === "[::1]") && params.get("mockslots") === "1";
    var NAMES = {"payson": "Payson", "springville": "Springville", "spanish fork": "Spanish Fork"};
    var ORDER = [
      {id: "payson", name: "Payson"},
      {id: "springville", name: "Springville"},
      {id: "spanish_fork", name: "Spanish Fork"}
    ];
    var gap = lang === "es" ? "No hay citas esta semana" : "No openings this week";

    function adapt(payload) {
      if (!payload || !Array.isArray(payload.slots)) return null;
      var now = Date.now();
      var next = [];
      payload.slots.forEach(function (item) {
        if (!item) return;
        var office = NAMES[String(item.office || "").trim().toLowerCase()];
        var start = String(item.start || "").trim();
        var when = new Date(start).getTime();
        if (!office || !start || isNaN(when) || when <= now) return;
        if (item.provider_type && item.provider_type !== "hygienist") return;
        next.push({office: office, start: start});
      });
      next.sort(function (a, b) { return a.start < b.start ? -1 : a.start > b.start ? 1 : 0; });
      return next;
    }

    function formatWhen(start) {
      var parsed = new Date(start);
      if (lang !== "en") {
        return new Intl.DateTimeFormat(locale, {
          timeZone: "America/Denver",
          weekday: "short",
          month: "short",
          day: "numeric",
          hour: "numeric",
          minute: "2-digit"
        }).format(parsed);
      }
      var map = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Denver",
        weekday: "short",
        month: "short",
        day: "numeric",
        hour: "numeric",
        minute: "2-digit"
      }).formatToParts(parsed).forEach(function (part) {
        if (part.type !== "literal") map[part.type] = part.value;
      });
      return map.weekday + " " + map.month + " " + map.day + ", " + map.hour + ":" + map.minute + " " + map.dayPeriod;
    }

    function paint(slots, fromLive) {
      widgets.forEach(function (widget) {
        var list = widget.querySelector("[data-next-list]");
        var status = widget.querySelector("[data-next-status]");
        var empty = widget.querySelector("[data-next-empty]");
        if (!list) return;
        var only = widget.getAttribute("data-opening-office") || "";
        var limit = parseInt(widget.getAttribute("data-next-limit") || "2", 10);
        if (!limit || limit < 1) limit = 2;
        var book = widget.getAttribute("data-book") || "";
        var offices = ORDER.filter(function (office) { return !only || office.id === only; });
        list.textContent = "";
        var any = false;
        offices.forEach(function (office) {
          var card = document.createElement("article");
          card.className = "next-office";
          var heading = document.createElement("h3");
          heading.textContent = office.name;
          card.appendChild(heading);
          var mine = [];
          slots.forEach(function (slot) {
            if (slot.office === office.name) mine.push(slot);
          });
          mine = mine.slice(0, limit);
          if (!mine.length) {
            var blank = document.createElement("p");
            blank.className = "next-gap";
            blank.textContent = gap;
            card.appendChild(blank);
          } else {
            any = true;
            var times = document.createElement("ul");
            times.className = "next-times";
            mine.forEach(function (slot) {
              var item = document.createElement("li");
              var link = document.createElement("a");
              var when = formatWhen(slot.start);
              link.className = "next-time";
              link.href = book + "?office=" + encodeURIComponent(office.id) + "&start=" + encodeURIComponent(slot.start);
              link.textContent = when;
              link.setAttribute("aria-label", office.name + ", " + when);
              item.appendChild(link);
              times.appendChild(item);
            });
            card.appendChild(times);
          }
          list.appendChild(card);
        });
        list.hidden = false;
        if (empty) empty.hidden = true;
        if (status) {
          status.hidden = !mocking;
          if (mocking) status.textContent = lang === "es" ? "Muestra" : "Sample";
        }
        var live = widget.querySelector("[data-next-live]");
        if (live) live.hidden = !fromLive;
      });
    }

    function showEmpty() {
      widgets.forEach(function (widget) {
        var status = widget.querySelector("[data-next-status]");
        var empty = widget.querySelector("[data-next-empty]");
        var list = widget.querySelector("[data-next-list]");
        var live = widget.querySelector("[data-next-live]");
        if (status) status.hidden = true;
        if (list) list.hidden = true;
        if (empty) empty.hidden = false;
        if (live) live.hidden = true;
      });
    }

    function shiftFuture(iso) {
      var start = new Date(iso);
      var week = 7 * 24 * 60 * 60 * 1000;
      var guard = 0;
      while (start.getTime() <= Date.now() && guard < 80) {
        start = new Date(start.getTime() + week);
        guard += 1;
      }
      return start.toISOString();
    }

    var SEARCH_MS = 1000;
    var searchStarted = Date.now();
    function afterSearch(fn) {
      var wait = Math.max(0, SEARCH_MS - (Date.now() - searchStarted));
      window.setTimeout(fn, wait);
    }

    if (mocking) {
      afterSearch(function () {
        paint(adapt({slots: [
          {office: "Payson", start: shiftFuture("2026-12-17T15:00:00Z"), provider_type: "hygienist"},
          {office: "Springville", start: shiftFuture("2026-12-17T16:00:00Z"), provider_type: "hygienist"},
          {office: "Spanish Fork", start: shiftFuture("2026-12-18T15:00:00Z"), provider_type: "hygienist"}
        ]}) || [], false);
      });
      return;
    }
    if (!endpoint) {
      afterSearch(showEmpty);
      return;
    }
    var controller = new AbortController();
    var timer = window.setTimeout(function () { controller.abort(); }, 45000);
    fetch(endpoint, {signal: controller.signal, headers: {Accept: "application/json"}})
      .then(function (response) {
        window.clearTimeout(timer);
        if (!response.ok) throw new Error("status");
        return response.json();
      })
      .then(function (data) {
        var slots = adapt(data);
        if (!slots) throw new Error("shape");
        afterSearch(function () {
          if (!slots.length) showEmpty();
          else paint(slots, true);
        });
      })
      .catch(function () {
        window.clearTimeout(timer);
        afterSearch(showEmpty);
      });
  })();
  document.querySelectorAll("[data-print-form]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      window.print();
    });
  });
  document.querySelectorAll("[data-fill-form]").forEach(function (link) {
    link.addEventListener("click", function (event) {
      var id = (link.getAttribute("href") || "").replace(/^#/, "");
      var target = (id && document.getElementById(id)) || document.getElementById("online-form");
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({behavior: "smooth", block: "start"});
      var field = target.querySelector("input, select, textarea");
      if (field && typeof field.focus === "function") field.focus({preventScroll: true});
    });
  });
  (function initItemPicker() {
    document.querySelectorAll("[data-item-picker]").forEach(function (root) {
      var tabs = Array.prototype.slice.call(root.querySelectorAll("[data-picker-tab]"));
      var panel = root.querySelector("[data-picker-panel]");
      if (!tabs.length || !panel) return;
      function select(index, focus) {
        tabs.forEach(function (tab, i) {
          var on = i === index;
          tab.setAttribute("aria-selected", on ? "true" : "false");
          tab.tabIndex = on ? 0 : -1;
        });
        root.querySelectorAll("[data-picker-detail]").forEach(function (detail) {
          detail.hidden = detail.getAttribute("data-picker-detail") !== String(index);
        });
        panel.setAttribute("aria-labelledby", tabs[index].id);
        if (focus) tabs[index].focus();
      }
      tabs.forEach(function (tab, index) {
        tab.addEventListener("click", function () { select(index, false); });
        tab.addEventListener("keydown", function (event) {
          var next = index;
          if (event.key === "ArrowRight" || event.key === "ArrowDown") next = (index + 1) % tabs.length;
          else if (event.key === "ArrowLeft" || event.key === "ArrowUp") next = (index - 1 + tabs.length) % tabs.length;
          else if (event.key === "Home") next = 0;
          else if (event.key === "End") next = tabs.length - 1;
          else return;
          event.preventDefault();
          select(next, true);
        });
      });
      select(0, false);
    });
  })();
  document.addEventListener("click", function (event) {
    var btn = event.target.closest && event.target.closest(".yt-facade");
    if (!btn) return;
    var id = btn.getAttribute("data-yt");
    if (!id) return;
    var frame = document.createElement("iframe");
    frame.className = "yt-frame";
    frame.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0";
    frame.title = btn.getAttribute("aria-label") || "Video";
    frame.allow = "autoplay; encrypted-media; picture-in-picture";
    frame.setAttribute("allowfullscreen", "");
    btn.replaceWith(frame);
  });
})();
