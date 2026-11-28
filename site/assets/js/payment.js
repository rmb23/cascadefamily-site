// PAYMENT_PORTAL_URL
// Interim processor: CPTeller, the payment link published on www.cascadefamily.com.
// Replace this one string with Open Dental's Payment Portal URL when it exists.
var PAYMENT_PORTAL_URL = "https://secure.cpteller.com/terminal/portal/?op=1hR6iz21BJHF";
document.querySelectorAll("[data-payment-portal]").forEach(function (node) {
  node.href = PAYMENT_PORTAL_URL;
});
