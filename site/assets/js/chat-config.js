// Emma relay. /start, /message, and /poll return 503 {error:"slack_not_connected"}
// until the Slack secrets are set. The widget then shows the offline fallback.
var CHAT_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/chat/relay";
// Ned's openings feed. GET returns
// {"slots":[{"office":"Payson"|"Springville"|"Spanish Fork","start":"ISO","provider_type":"hygienist"}],"updated":"ISO"}
// Each start is a 60-minute new-patient cleaning. The response is cached for about 120 seconds.
// 503 {"error":"od_not_connected"} while Open Dental is disconnected.
var SLOTS_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/slots/open";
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
