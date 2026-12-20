// Emma relay. GET /start is only an online check.
// POST /start returns {session}. POST /message sends {session, message}. GET /poll reads Emma's replies.
var CHAT_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/chat/relay";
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
  var POLL = 4000;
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
  function bubble(log, kind, text) {
    var item = document.createElement("p");
    item.className = "ask-bubble " + kind;
    if (kind === "emma") {
      var who = document.createElement("span");
      who.className = "emma-name";
      who.textContent = document.documentElement.lang === "es" ? "Oficina" : "Office";
      item.appendChild(who);
    }
    item.appendChild(document.createTextNode(text));
    log.appendChild(item);
    return item;
  }
  function typing(log, label) {
    var item = bubble(log, "emma", "");
    item.classList.add("is-typing");
    var dots = item.lastChild;
    dots.textContent = "…";
    if (label) item.setAttribute("aria-label", label);
    return item;
  }
  return {
    online: online,
    send: send,
    setSink: setSink,
    startPolling: startPolling,
    stop: stop,
    restore: restore,
    bubble: bubble,
    typing: typing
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
