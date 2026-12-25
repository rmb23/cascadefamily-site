// Emma relay. GET /start is only an online check.
// POST /start returns {session}. POST /message sends {session, message}. GET /poll reads Emma's replies.
var CHAT_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/chat/cbc";
// Ned's openings feed. GET returns
// {"slots":[{"office":"Payson"|"Springville"|"Spanish Fork","start":"ISO","provider_type":"hygienist"}],"updated":"ISO"}
// Each start is a 60-minute new-patient cleaning. The response is cached for about 120 seconds.
// 503 {"error":"od_not_connected"} while Open Dental is disconnected.
var SLOTS_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/slots/open";
// Personal office-chat topics. Anything else is treated as general information.
var OFFICE_TOPICS = {
  personal: [
    "appointment", "my chart", "my record", "records", "billing", "balance", "my bill",
    "payment", "statement", "claim", "prescription", "x-ray", "xray", "treatment",
    "cita", "expediente", "factura", "saldo", "pago", "receta", "radiografia", "tratamiento"
  ]
};
var CascadeChat = (function () {
  var KEY = "cascade-emma-session";
  var TTL = 24 * 60 * 60 * 1000;
  var IDLE = 15 * 60 * 1000;
  var POLL = 1000;
  var SPEAK_KEY = "cascade-chat-speak";
  var session = "";
  var after = 0;
  var timer = null;
  var sink = null;
  var lastActivity = 0;
  var seenReply = {};

  function endpoint() {
    return (typeof CHAT_ENDPOINT === "string" ? CHAT_ENDPOINT : "").trim().replace(/\/$/, "");
  }
  function mocking() {
    var host = location.hostname;
    if (host !== "localhost" && host !== "127.0.0.1" && host !== "[::1]") return false;
    try {
      return new URLSearchParams(location.search).get("mockchat") === "1";
    } catch (error) {
      return false;
    }
  }
  var mockReply = "";
  function fail(status) {
    var error = new Error("status");
    error.status = status || 0;
    return error;
  }
  function request(url, options) {
    var controller = new AbortController();
    var timerId = setTimeout(function () { controller.abort(); }, 15000);
    var opts = options || {};
    opts.signal = controller.signal;
    opts.headers = opts.headers || { Accept: "application/json" };
    return fetch(url, opts).then(function (response) {
      clearTimeout(timerId);
      if (response.status === 401) throw fail(401);
      if (!response.ok) throw fail(response.status);
      return response.json().catch(function () { return {}; });
    }).catch(function (error) {
      clearTimeout(timerId);
      throw error;
    });
  }
  function readStore() {
    try {
      var data = JSON.parse(sessionStorage.getItem(KEY) || "null");
      if (!data || !data.session || !data.saved) return null;
      if (Date.now() - data.saved > TTL) {
        sessionStorage.removeItem(KEY);
        return null;
      }
      return data;
    } catch (error) {
      return null;
    }
  }
  function writeStore(patientType, name) {
    try {
      var previous = readStore() || {};
      sessionStorage.setItem(KEY, JSON.stringify({
        session: session,
        after: after,
        saved: Date.now(),
        patientType: patientType || previous.patientType || "new",
        name: name || previous.name || ""
      }));
    } catch (error) {}
  }
  function clearStore() {
    session = "";
    after = 0;
    seenReply = {};
    try { sessionStorage.removeItem(KEY); } catch (error) {}
  }
  function restore() {
    var data = readStore();
    if (!data) return false;
    session = data.session;
    after = data.after || 0;
    return true;
  }
  function online() {
    if (mocking()) return Promise.resolve(true);
    var base = endpoint();
    if (!base) return Promise.resolve(false);
    return request(base + "/start", { method: "GET" }).then(function () {
      return true;
    }).catch(function () {
      return false;
    });
  }
  function start(patientType, name) {
    var base = endpoint();
    if (!base) return Promise.reject(fail(0));
    var who = (name || "").replace(/\s+/g, " ").trim().slice(0, 80);
    return request(base + "/start", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({
        patient_type: patientType === "existing" ? "existing" : "new",
        name: who,
        page: location.pathname
      })
    }).then(function (data) {
      if (!data || !data.session) throw fail(0);
      session = String(data.session);
      after = 0;
      writeStore(patientType, who);
      return session;
    });
  }
  function ensure(patientType, name) {
    if (session) return Promise.resolve(session);
    if (restore()) return Promise.resolve(session);
    return start(patientType, name);
  }
  function postMessage(text) {
    return request(endpoint() + "/message", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ session: session, message: String(text || "").slice(0, 2000) })
    }).then(function (data) {
      if ((after === 0 || after == null || after === "") && data && data.ts != null) after = data.ts;
      writeStore();
      return data || {};
    });
  }
  function send(patientType, name, text) {
    if (mocking()) {
      session = session || "mock-session";
      var es = document.documentElement.lang === "es";
      var who = String(name || "").trim();
      if (sessionStorage.getItem("cascade-mock-replied") === "1") {
        mockReply = es ? "Gracias. Ya tengo eso." : "Thanks. I have that.";
      } else {
        mockReply = who
          ? (es ? "Gracias, " + who + ". ¿Qué teléfono y correo debe usar la oficina?" : "Thanks, " + who + ". What phone number and email should the office use?")
          : (es ? "Puedo ayudar con esa solicitud. ¿Cuál es su nombre, teléfono y correo?" : "I can help with that request. What is your name, phone number, and email?");
        try { sessionStorage.setItem("cascade-mock-replied", "1"); } catch (error) {}
      }
      writeStore(patientType, who);
      return Promise.resolve({ ts: Date.now() });
    }
    var tried = false;
    function go() {
      return ensure(patientType, name).then(function () {
        return postMessage(text);
      }).catch(function (error) {
        if (error && error.status === 401 && !tried) {
          tried = true;
          clearStore();
          return start(patientType, name).then(function () { return postMessage(text); });
        }
        throw error;
      });
    }
    lastActivity = Date.now();
    return go();
  }
  function later(next, prev) {
    if (prev === 0 || prev == null || prev === "") return true;
    var a = Number(next);
    var b = Number(prev);
    if (!isNaN(a) && !isNaN(b)) return a > b;
    return String(next) > String(prev);
  }
  function deliver(replies) {
    if (!sink || !replies) return;
    replies.forEach(function (reply) {
      if (!reply || typeof reply.text !== "string") return;
      if (reply.ts != null) {
        var key = String(reply.ts);
        if (seenReply[key]) return;
        seenReply[key] = true;
        if (later(reply.ts, after)) after = reply.ts;
      }
      sink(reply);
    });
    if (replies.length) writeStore();
  }
  function pollOnce(retried) {
    if (mocking()) {
      if (mockReply) {
        var reply = mockReply;
        mockReply = "";
        deliver([{ text: reply, ts: Date.now() }]);
      }
      return Promise.resolve();
    }
    if (!session) return Promise.resolve();
    var url = endpoint() + "/poll?session=" + encodeURIComponent(session) + "&after=" + encodeURIComponent(after || 0);
    return request(url, { method: "GET" }).then(function (data) {
      deliver((data && data.replies) || []);
    }).catch(function (error) {
      if (!(error && error.status === 401) || retried) throw error;
      var stored = readStore();
      clearStore();
      if (!stored || !stored.name) throw error;
      return start(stored.patientType || "new", stored.name).then(function () {
        return pollOnce(true);
      });
    });
  }
  function stop() {
    if (timer) clearInterval(timer);
    timer = null;
  }
  function startPolling() {
    lastActivity = Date.now();
    if (timer || !session) return;
    timer = setInterval(function () {
      if (Date.now() - lastActivity > IDLE) {
        stop();
        return;
      }
      pollOnce().catch(function () {});
    }, POLL);
    pollOnce().catch(function () {});
  }
  function setSink(fn) {
    sink = fn;
    if (fn && (session || restore())) startPolling();
    if (!fn) stop();
  }
  function pageLang() {
    return document.documentElement.lang === "es" ? "es" : "en";
  }
  function fold(text) {
    return String(text || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/[¿?¡!.,;:'"()]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }
  // Facts copied from the site, not invented.
  // Hours: content.py HOURS short strings (standard = Payson and Springville; spanish-fork differs).
  // Addresses, phones, landmarks: content.py OFFICES.
  // What to bring: FAQ "What should I bring?" / "¿Qué debo traer?" in render_faq.
  // How to request: first-visit step in render_home / render_new_patients, plus the book page.
  var HOURS_EN = "Payson and Springville: Mon 8–5, Tue–Thu 7–7, Fri 7–2. Sat–Sun closed. Spanish Fork: Mon 8–5, Tue–Wed 8–7, Thu 7–5, Fri 7–2. Sat–Sun closed.";
  var HOURS_ES = "Payson y Springville: Lun 8–17, mar–jue 7–19, vie 7–14. Sáb–dom cerrado. Spanish Fork: Lun 8–17, mar–mié 8–19, jue 7–17, vie 7–14. Sáb–dom cerrado.";
  var ADDR_EN = "Payson: 822 Turf Farm Way, Suite 1, Payson, UT 84651. (801) 465-4490. Next to Walmart, Starbucks.\nSpanish Fork: 1265 N. Canyon Creek Parkway, Spanish Fork, UT 84660. (801) 794-5428. Across the street from Walmart.\nSpringville: 1795 W. 500 S., Suite B2, Springville, UT 84663. (801) 491-6920. Next to Walmart, Starbucks.";
  var ADDR_ES = "Payson: 822 Turf Farm Way, Suite 1, Payson, UT 84651. (801) 465-4490. Junto a Walmart y Starbucks.\nSpanish Fork: 1265 N. Canyon Creek Parkway, Spanish Fork, UT 84660. (801) 794-5428. Al otro lado de la calle de Walmart.\nSpringville: 1795 W. 500 S., Suite B2, Springville, UT 84663. (801) 491-6920. Junto a Walmart y Starbucks.";
  var BRING_EN = "A photo ID, your insurance card if you have one, a list of medicines, and the new-patient forms if you filled them out. You can send those forms online. They are emailed to our team.";
  var BRING_ES = "Una identificación con foto, su tarjeta del seguro si tiene una, una lista de medicamentos, y los formularios de paciente nuevo si los llenó. Puede enviar esos formularios en línea. Se mandan por correo a nuestro equipo.";
  var BOOK_EN = "Request a time on the appointment page, or tap an opening. Chat with our office to secure it. The request does not book the visit by itself. <https://cascadefamily.com/visit/chat/book/|Request an appointment>";
  var BOOK_ES = "Pida una hora en la página de citas, o toque un horario disponible. Chatee con nuestra oficina para asegurarlo. La solicitud no reserva la visita por sí sola. <https://cascadefamily.com/es/visita/chat/reservar/|Pedir una cita>";
  var CHANGE_Q = /\b(cancel|change|modify|reschedule|move my|cambiar|cancelar|modificar|reprogramar)\b/;
  function asksHours(q) {
    if (/\b(after hours|fuera de horario)\b/.test(q)) return false;
    var clear = /\b(office hours|business hours|opening hours|hours of operation|what are your hours|when are you open|when do you open|when do you close|what time do you|how late are you|a que hora abren|a que hora cierran|cuando abren|cuando cierran|hasta que hora|hora de atencion|horario de la oficina|horario de atencion|estan abiertos|estan abiertas)\b/.test(q);
    var loose = /\b(your hours|horario|horarios)\b/.test(q);
    if (CHANGE_Q.test(q) || /\b(mi cita|my appointment)\b/.test(q)) return clear;
    return clear || loose;
  }
  function asksAddress(q) {
    if (/\b(my address|mi direccion|email address|my phone|mi telefono)\b/.test(q)) return false;
    if (/\b(address|addresses|office location|where are you|where is the office|where are the offices|where are you located|phone number|your phone|your number)\b/.test(q)) return true;
    return /\b(direccion|direcciones|donde estan|donde queda|donde quedan|ubicacion|numero de telefono|su telefono|telefono de la oficina|cual es su telefono|cual es el telefono|los telefonos)\b/.test(q);
  }
  function asksBring(q) {
    if (/\b(what should i bring|what do i bring|what to bring|what do i need to bring|what should i take)\b/.test(q)) return true;
    if (/\bbring\b/.test(q) && /\bfirst (visit|appointment)\b/.test(q)) return true;
    return /\b(que debo traer|que traigo|que tengo que traer|que debo llevar|que llevar|que necesito traer|traer a la primera|para la primera visita)\b/.test(q);
  }
  function asksHowToBook(q) {
    if (CHANGE_Q.test(q)) return false;
    var howEn = /\b(how (do|can|to)|how to|where do i|where can i)\b/.test(q)
      && /\b(request|book|schedule|make|get)\b/.test(q)
      && /\b(appointment|visit)\b/.test(q);
    var howEs = /\b(como|donde)\b/.test(q)
      && /\b(pido|pide|pedir|solicito|solicita|solicitar|reservo|reserva|reservar|hago|hacer|programo|programar|agendo|agendar)\b/.test(q)
      && /\b(cita|visita)\b/.test(q);
    return howEn || howEs;
  }
  function localAnswer(text) {
    var q = fold(text);
    if (!q) return "";
    var es = pageLang() === "es";
    if (asksBring(q)) return es ? BRING_ES : BRING_EN;
    if (asksAddress(q)) return es ? ADDR_ES : ADDR_EN;
    if (asksHours(q)) return es ? HOURS_ES : HOURS_EN;
    if (asksHowToBook(q)) return es ? BOOK_ES : BOOK_EN;
    return "";
  }
  function decodeEntities(text) {
    return String(text || "").replace(/&(#x[0-9a-fA-F]+|#\d+|amp|lt|gt|quot|apos|nbsp);/gi, function (all, body) {
      var lower = String(body).toLowerCase();
      if (lower === "amp") return "&";
      if (lower === "lt") return "<";
      if (lower === "gt") return ">";
      if (lower === "quot") return "\"";
      if (lower === "apos") return "'";
      if (lower === "nbsp") return "\u00a0";
      var hex = lower.charAt(1) === "x";
      var code = hex ? parseInt(body.slice(2), 16) : parseInt(body.slice(1), 10);
      if (!isFinite(code) || code < 0 || code > 0x10FFFF || (code >= 0xD800 && code <= 0xDFFF)) return all;
      try { return String.fromCodePoint(code); } catch (error) { return all; }
    });
  }
  function indexOfLink(source, from) {
    var start = from;
    while (start < source.length) {
      var at = source.indexOf("<http", start);
      if (at < 0) return -1;
      if (/^<(https?:\/\/[^|>\s]+)(?:\|([^>]*))?>/.test(source.slice(at))) return at;
      start = at + 1;
    }
    return -1;
  }
  function indexOfBold(source, from) {
    var start = from;
    while (start < source.length) {
      var at = source.indexOf("*", start);
      if (at < 0) return -1;
      var close = source.indexOf("*", at + 1);
      if (close > at + 1 && source.slice(at + 1, close).indexOf("\n") < 0) return at;
      start = at + 1;
    }
    return -1;
  }
  function linkFrom(source, at) {
    return /^<(https?:\/\/[^|>\s]+)(?:\|([^>]*))?>/.exec(source.slice(at));
  }
  function appendLink(parent, href, label) {
    var link = document.createElement("a");
    link.href = href;
    appendParts(link, (label || href).replace(/\s+/g, " ").trim() || href);
    try {
      var absolute = new URL(href, location.origin);
      if (absolute.origin !== location.origin) {
        link.target = "_blank";
        link.rel = "noopener noreferrer";
      }
    } catch (error) {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    parent.appendChild(link);
  }
  function appendParts(parent, source) {
    var i = 0;
    while (i < source.length) {
      var linkAt = indexOfLink(source, i);
      var boldAt = indexOfBold(source, i);
      var next = -1;
      var kind = "";
      if (linkAt >= 0 && (boldAt < 0 || linkAt <= boldAt)) {
        next = linkAt;
        kind = "link";
      } else if (boldAt >= 0) {
        next = boldAt;
        kind = "bold";
      }
      if (next < 0) {
        parent.appendChild(document.createTextNode(source.slice(i)));
        return;
      }
      if (next > i) parent.appendChild(document.createTextNode(source.slice(i, next)));
      if (kind === "link") {
        var match = linkFrom(source, next);
        appendLink(parent, match[1], match[2] || match[1]);
        i = next + match[0].length;
      } else {
        var close = source.indexOf("*", next + 1);
        var strong = document.createElement("strong");
        appendParts(strong, source.slice(next + 1, close));
        parent.appendChild(strong);
        i = close + 1;
      }
    }
  }
  function appendRich(parent, text) {
    appendParts(parent, decodeEntities(text));
    if (!parent.lastChild || parent.lastChild.nodeType !== 3) {
      parent.appendChild(document.createTextNode(""));
    }
  }
  function slackToPlain(text) {
    return decodeEntities(text)
      .replace(/<(https?:\/\/[^|>\s]+)(?:\|([^>]*))?>/g, function (_all, url, label) {
        var name = (label || "").replace(/\s+/g, " ").trim();
        return name || url;
      })
      .replace(/\*([^*\n]+)\*/g, "$1");
  }
  var WAIT_MS = 20000;
  var OFFICE_PHONES = [
    { name: "Payson", phone: "(801) 465-4490", tel: "+18014654490" },
    { name: "Spanish Fork", phone: "(801) 794-5428", tel: "+18017945428" },
    { name: "Springville", phone: "(801) 491-6920", tel: "+18014916920" }
  ];
  function waitPhoneBlock() {
    var es = pageLang() === "es";
    var box = document.createElement("div");
    box.className = "chat-wait-phones";
    box.setAttribute("data-chat-wait", "phones");
    var lead = document.createElement("p");
    lead.textContent = es ? "O llame a una oficina." : "Or call an office.";
    box.appendChild(lead);
    OFFICE_PHONES.forEach(function (office) {
      var line = document.createElement("p");
      var link = document.createElement("a");
      link.href = "tel:" + office.tel;
      link.textContent = office.name + " · " + office.phone;
      line.appendChild(link);
      box.appendChild(line);
    });
    return box;
  }
  function armWaitPhones(item) {
    var timer = setTimeout(function () {
      if (!item.isConnected || item.querySelector("[data-chat-wait]")) return;
      item.appendChild(waitPhoneBlock());
    }, WAIT_MS);
    if (!window.MutationObserver || !item.parentNode) return;
    var obs = new MutationObserver(function () {
      if (!item.isConnected) {
        clearTimeout(timer);
        obs.disconnect();
      }
    });
    obs.observe(item.parentNode, { childList: true });
  }
  function speakOn() {
    try { return sessionStorage.getItem(SPEAK_KEY) === "1"; } catch (error) { return false; }
  }
  function setSpeakOn(on) {
    try { sessionStorage.setItem(SPEAK_KEY, on ? "1" : "0"); } catch (error) {}
  }
  function voiceLang() {
    return pageLang() === "es" ? "es-US" : "en-US";
  }
  function pickVoice(lang) {
    if (!window.speechSynthesis || !window.speechSynthesis.getVoices) return null;
    var voices = window.speechSynthesis.getVoices() || [];
    var want = lang.toLowerCase();
    var prefix = want.slice(0, 2);
    var exact = null;
    var regional = null;
    for (var i = 0; i < voices.length; i++) {
      var id = String(voices[i].lang || "").toLowerCase().replace("_", "-");
      if (id === want) exact = exact || voices[i];
      else if (id === prefix || id.indexOf(prefix + "-") === 0) regional = regional || voices[i];
    }
    return exact || regional;
  }
  function speakOffice(text) {
    if (!speakOn() || !window.speechSynthesis) return;
    var plain = slackToPlain(text).replace(/\s+/g, " ").trim();
    if (!plain) return;
    var utter = new SpeechSynthesisUtterance(plain);
    utter.lang = voiceLang();
    var voice = pickVoice(utter.lang);
    if (voice) utter.voice = voice;
    try {
      window.speechSynthesis.resume();
      window.speechSynthesis.speak(utter);
    } catch (error) {}
  }
  function stopSpeaking() {
    if (!window.speechSynthesis) return;
    try { window.speechSynthesis.cancel(); } catch (error) {}
  }
  var listening = [];
  function stopListening() {
    listening.splice(0).forEach(function (rec) {
      try { rec.stop(); } catch (error) {}
    });
  }
  function syncSpeakButtons(root) {
    var on = speakOn();
    (root || document).querySelectorAll("[data-chat-speak]").forEach(function (button) {
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }
  function bindSpeech(root) {
    var scope = root || document;
    var Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    scope.querySelectorAll("[data-chat-mic]").forEach(function (button) {
      if (button.getAttribute("data-speech-bound")) return;
      button.setAttribute("data-speech-bound", "1");
      var form = button.closest("form");
      var input = form && form.querySelector("textarea[name=message]");
      var note = form && form.querySelector("[data-speech-note]");
      if (!Recognition || !input) {
        button.hidden = true;
        if (note) note.hidden = true;
        return;
      }
      button.addEventListener("click", function () {
        var current = button._cascadeRec;
        if (current) {
          try { current.stop(); } catch (error) {}
          return;
        }
        var rec = new Recognition();
        button._cascadeRec = rec;
        listening.push(rec);
        rec.lang = voiceLang();
        rec.interimResults = true;
        rec.continuous = false;
        rec.maxAlternatives = 1;
        button.setAttribute("aria-pressed", "true");
        rec.onresult = function (event) {
          var said = "";
          for (var i = 0; i < event.results.length; i++) {
            said += event.results[i][0].transcript;
          }
          input.value = said.replace(/\s+/g, " ").trim();
        };
        function finish() {
          button._cascadeRec = null;
          var at = listening.indexOf(rec);
          if (at >= 0) listening.splice(at, 1);
          button.setAttribute("aria-pressed", "false");
        }
        rec.onerror = finish;
        rec.onend = function () {
          finish();
          input.focus();
        };
        try {
          rec.start();
        } catch (error) {
          finish();
        }
      });
    });
    scope.querySelectorAll("[data-chat-speak]").forEach(function (button) {
      if (button.getAttribute("data-speech-bound")) return;
      button.setAttribute("data-speech-bound", "1");
      button.addEventListener("click", function () {
        var on = !speakOn();
        setSpeakOn(on);
        syncSpeakButtons(document);
        if (!on) {
          stopSpeaking();
          return;
        }
        if (!window.speechSynthesis) return;
        var primer = new SpeechSynthesisUtterance(" ");
        primer.volume = 0;
        primer.lang = voiceLang();
        try {
          window.speechSynthesis.resume();
          window.speechSynthesis.speak(primer);
        } catch (error) {}
      });
    });
    syncSpeakButtons(scope);
    scope.querySelectorAll("dialog").forEach(function (dialog) {
      if (dialog.getAttribute("data-speech-close")) return;
      dialog.setAttribute("data-speech-close", "1");
      dialog.addEventListener("close", stopListening);
    });
  }
  function bubble(log, kind, text) {
    var item = document.createElement("p");
    item.className = "ask-bubble " + kind;
    if (kind === "emma") {
      var who = document.createElement("span");
      who.className = "emma-name";
      who.textContent = pageLang() === "es" ? "Oficina" : "Office";
      item.appendChild(who);
      appendRich(item, text);
      if (text) speakOffice(text);
    } else {
      item.appendChild(document.createTextNode(text));
    }
    log.appendChild(item);
    return item;
  }
  function typing(log, label, caption) {
    var item = bubble(log, "emma", "");
    item.classList.add("is-typing");
    if (item.lastChild && item.lastChild.nodeType === 3) item.removeChild(item.lastChild);
    if (caption) {
      var note = document.createElement("span");
      note.className = "chat-typing-caption";
      note.textContent = caption;
      item.appendChild(note);
    }
    var row = document.createElement("span");
    row.className = "chat-typing";
    row.setAttribute("aria-hidden", "true");
    for (var i = 0; i < 3; i++) row.appendChild(document.createElement("span"));
    item.appendChild(row);
    if (label) item.setAttribute("aria-label", label);
    if (item.scrollIntoView) item.scrollIntoView({ block: "nearest" });
    return item;
  }
  function reset() {
    stop();
    sink = null;
    mockReply = "";
    clearStore();
    try { sessionStorage.removeItem("cascade-mock-replied"); } catch (error) {}
  }
  return {
    online: online,
    send: send,
    setSink: setSink,
    startPolling: startPolling,
    stop: stop,
    reset: reset,
    restore: restore,
    bubble: bubble,
    typing: typing,
    localAnswer: localAnswer,
    bindSpeech: bindSpeech,
    stopListening: stopListening,
    speakOn: speakOn
  };
})();
// Headquarters teledental room. Online when start <= Denver time < close.
var TELEDENTAL_HOURS = {
  tz: "America/Denver",
  days: {
    Mon: [8 * 60, 17 * 60],
    Tue: [8 * 60, 17 * 60],
    Wed: [8 * 60, 17 * 60],
    Thu: [8 * 60, 17 * 60],
    Fri: [8 * 60, 14 * 60]
  }
};
