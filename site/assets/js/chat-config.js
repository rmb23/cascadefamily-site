// Emma relay. /start, /message, and /poll return 503 {error:"slack_not_connected"}
// until the Slack secrets are set. The widget then shows the offline fallback.
var CHAT_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/chat/relay";
// Leave empty until Ned's read-only slots function exists.
// The booking page then shows the fallback line instead of invented times.
var SLOTS_ENDPOINT = "";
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
