(function () {
  var root = document.querySelector("[data-ask]");
  var chat = document.querySelector("[data-ask-chat]");
  var phones = document.querySelector("[data-ask-phones]");
  if (!root || !chat || !phones || typeof CascadeChat === "undefined") return;
  var hinted = new URLSearchParams(location.search).get("topic");
  if (hinted) chat.setAttribute("data-topic", hinted);
  var lang = document.documentElement.lang === "es" ? "es" : "en";
  var log = chat.querySelector(".ask-log");
  var typing = null;
  function showOffline() {
    chat.hidden = true;
    phones.hidden = false;
    if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
    typing = null;
  }
  function patientType() {
    var topic = chat.getAttribute("data-topic") || "ask";
    var picked = root.getAttribute("data-patient-type") || "";
    if (topic === "account" || topic === "change" || picked === "EXISTING PATIENT") return "existing";
    return "new";
  }
  CascadeChat.online().then(function (ok) {
    if (!ok) {
      showOffline();
      return;
    }
    phones.hidden = true;
    chat.hidden = false;
  });
  chat.addEventListener("submit", function (event) {
    event.preventDefault();
    var message = (chat.message.value || "").trim();
    if (!message) return;
    var first = (chat.first_name && chat.first_name.value || "").trim();
    var last = (chat.last_name && chat.last_name.value || "").trim();
    var name = [first, last].filter(Boolean).join(" ");
    if (typeof CascadeChat.localAnswer === "function" && CascadeChat.localAnswer(message)) {
      if (CascadeChat.stopListening) CascadeChat.stopListening();
      CascadeChat.bubble(log, "user", message);
      chat.message.value = "";
      CascadeChat.bubble(log, "emma", CascadeChat.localAnswer(message));
      return;
    }
    if (!name) {
      if (chat.first_name) chat.first_name.focus();
      return;
    }
    var topic = chat.getAttribute("data-topic") || "ask";
    CascadeChat.bubble(log, "user", message);
    chat.message.value = "";
    if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
    typing = CascadeChat.typing(log, lang === "es" ? "La oficina está escribiendo" : "The office is typing");
    var text = "[topic: " + topic + " | lang: " + lang + "] " + message;
    CascadeChat.send(patientType(), name, text).then(function () {
      CascadeChat.setSink(function (reply) {
        if (typing && typing.parentNode) typing.parentNode.removeChild(typing);
        typing = null;
        CascadeChat.bubble(log, "emma", reply.text);
      });
      CascadeChat.startPolling();
    }).catch(function () {
      showOffline();
    });
  });
})();
