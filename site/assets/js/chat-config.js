// Emma relay. /start, /message, and /poll return 503 {error:"slack_not_connected"}
// until the Slack secrets are set. The widget then shows the offline fallback.
var CHAT_ENDPOINT = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/chat/relay";
// Leave empty until Ned's read-only slots function exists.
// The booking page then shows the fallback line instead of invented times.
var SLOTS_ENDPOINT = "";
// Headquarters teledental room. Online when start <= Denver time < close.
// Edit these lists to change how "Message the Office" sorts a request.
// A personal match, the account checkbox, or no match at all asks for verification.
// A routine match with no personal match sends as a general question.
var MESSAGE_CATEGORIES = {
  routine: [
    "hours", "what time", "opening time", "closing time", "directions", "how to get there",
    "where are you", "where is the office", "location", "parking", "services",
    "what do you offer", "insurance accepted", "accept insurance", "do you take",
    "do you accept", "medicaid", "new patient form", "forms available", "paperwork",
    "horario", "hora de apertura", "hora de cierre", "direcciones", "como llegar",
    "donde estan", "ubicacion", "estacionamiento", "servicios", "aceptan seguro",
    "aceptan medicaid", "formularios", "formulario de paciente"
  ],
  personal: [
    "my appointment", "appointment", "book", "schedule", "reschedule", "cancel",
    "my chart", "my record", "records", "billing", "balance", "my bill", "payment",
    "pay", "statement", "claim", "my insurance", "insurance claim", "prescription",
    "medication", "medications", "meds", "medicine", "x-ray", "xray", "x ray",
    "treatment", "date of birth", "birthday", "dob", "my address", "change my address",
    "ssn", "social security", "my account",
    "mi cita", "cita", "reservar", "reagendar", "cancelar", "mi expediente",
    "expediente", "mi cuenta", "factura", "saldo", "pago", "estado de cuenta",
    "reclamo", "mi seguro", "receta", "medicamento", "medicamentos", "radiografia",
    "tratamiento", "fecha de nacimiento", "mi direccion", "seguro social"
  ]
};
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
