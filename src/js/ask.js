(function () {
  var root = document.querySelector("[data-ask]");
  var chat = document.querySelector("[data-ask-chat]");
  var phones = document.querySelector("[data-ask-phones]");
  if (!root || !chat || !phones) return;
  var hinted = new URLSearchParams(location.search).get("topic");
  if (hinted) chat.setAttribute("data-topic", hinted);
  var endpoint = (typeof CHAT_ENDPOINT === "string" ? CHAT_ENDPOINT : "").trim().replace(/\/$/, "");
  function showOffline() {
    chat.hidden = true;
    phones.hidden = false;
  }
  if (!endpoint) {
    showOffline();
    return;
  }
  var log = chat.querySelector(".ask-log");
  var sessionId = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : ("s-" + Date.now());
  function add(kind, text) {
    var item = document.createElement("p");
    item.className = "ask-bubble " + kind;
    item.textContent = text;
    log.appendChild(item);
  }
  var controller = new AbortController();
  var timer = setTimeout(function () { controller.abort(); }, 8000);
  fetch(endpoint + "/start", {
    method: "GET",
    headers: { Accept: "application/json" },
    signal: controller.signal
  }).then(function (response) {
    clearTimeout(timer);
    if (!response.ok) throw new Error("status");
  }).then(function () {
    phones.hidden = true;
    chat.hidden = false;
  }).catch(function () {
    clearTimeout(timer);
    showOffline();
  });
  chat.addEventListener("submit", function (event) {
    event.preventDefault();
    var message = (chat.message.value || "").trim();
    if (!message) return;
    var first = (chat.first_name.value || "").trim();
    var last = (chat.last_name.value || "").trim();
    var name = [first, last].filter(Boolean).join(" ");
    var contact = (chat.contact && chat.contact.value) || "text";
    add("user", message);
    chat.message.value = "";
    var body = {
      name: name,
      message: message,
      page: location.pathname,
      lang: document.documentElement.lang === "es" ? "es" : "en",
      session_id: sessionId,
      topic: chat.getAttribute("data-topic") || "ask",
      contact: contact
    };
    var sendController = new AbortController();
    var sendTimer = setTimeout(function () { sendController.abort(); }, 8000);
    fetch(endpoint + "/message", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(body),
      signal: sendController.signal
    }).then(function (response) {
      clearTimeout(sendTimer);
      if (!response.ok) throw new Error("status");
      return response.json().catch(function () { return {}; });
    }).then(function (data) {
      if (data && typeof data.reply === "string") add("emma", data.reply);
    }).catch(function () {
      clearTimeout(sendTimer);
      if (log) log.textContent = "";
      showOffline();
    });
  });
})();
