/* Guided new-patient preview. Does not send, store, or log answers.
   Sex was added at Robert's request on Dec 15, 2026. The paper form has no sex field.
   It exists only to hide Health History Q4 when Male is chosen. */
(function () {
  var root = document.getElementById("np-app");
  if (!root || document.documentElement.lang !== "en") return;
  var data = { allergies: {} };
  var index = 0;
  var CONDITIONS = [
    "Heart problems", "Blood disorders", "High Blood Pressure", "Angina/Chest Pain",
    "Heart Attack (when?)", "Stroke (when?)", "Require antibiotic premedication", "Rheumatic Fever",
    "Prosthetic heart valves", "Pacemaker", "Artificial joints (when?)", "Bruise easily",
    "Hepatitis or liver disease (Type?)", "HIV or AIDS", "Cancer (type?)", "Asthma (last attack?)",
    "Diabetes (type?)", "Tuberculosis (when?)", "Kidney Disease", "Fainting or Seizures",
    "Tobacco/Vape products", "Alcohol (how often?)", "Recreational drugs (i.e. narcotics)",
    "Take Medications for Osteoporosis", "Click in jaw/TMJ/Neck pain", "Migraine/ Headaches",
    "Snoring, Sleep Apnea, or use CPAP", "Cold sores/ Mouth Ulcers", "Dry Mouth, typical w/ medications",
    "Regular Sinus Problems", "Other"
  ];
  var INTRO = "Thank you for selecting us to provide for your oral health needs. We promise our best in providing you with Excellence, Value, and Care in dentistry. We hope to be an office that you love and would refer your family and friends to. Please let us know if there is anything we can do to improve your experience.";
  var WARRANTY = "We guarantee all of our work and will replace anything resulting from technique or material error at no cost to you if you maintain regular 6 month maintenance visits and complete all necessary work. Not doing these things will jeopardize the success of the work we perform. We offer this because we use the best materials and techniques available.";
  var PRIVACY = "We are committed to keeping all of your information private and will not discuss or share personal information except with those authorized by you. Your email is kept private. We fully comply with all provisions of HIPAA.";
  var CONSENT = "You authorize the doctors and/or the staff at Cascade Family Dental with General Consent to Proceed and perform those procedures agreed upon and within the standard of care on you (or at your request, to your minor child or ward). We commit to informing you about all procedures. We encourage you to diligently ask us if you have any questions about any procedures or their necessity, for we want you completely comfortable through the entire process.";
  var PAY = [
    "You agree to be responsible for your own dental bill and to keep us updated of your current insurance information.",
    "We will bill your insurance as a courtesy; however, you are ultimately responsible for all services performed and charges received whether covered or not.",
    ["All copayments are due at time of service.", true],
    "We accept cash, credit cards, and checks. We offer 4 and 12 month payment plans, some at 0% interest OAC.",
    ["We charge $75 for all missed appointments w/o 24 hr notice or if appointment does not go forward because of inability to pay at time of service.", true],
    "You agree to pay $30 in late fees and interest charges assessed if your account becomes past due. If your account must be turned over to collections, you agree to pay up to a 40% collection fee and any legal fees incurred on any unpaid balance in accordance with Utah Code Annotated, sec 12-1-11."
  ];
  var CERT = "I hereby certify that my answers to the foregoing questions are accurate. Since a change in my medical conditions or medications can affect dental treatment, I agree to take the responsibility to notify the dentist of any changes at any subsequent appointment.";
  var STEPS = [
    { id: "intro", section: "Start", kind: "static", label: "Welcome", html: INTRO },
    { id: "referral", section: "Referral Information", kind: "boxes", label: "What brought you to visit us?" },
    { id: "legal", section: "Patient Information", kind: "text", label: "Legal Name" },
    { id: "preferred", section: "Patient Information", kind: "text", label: "Preferred Name", optional: true },
    { id: "birth", section: "Patient Information", kind: "date", label: "Birth date" },
    { id: "sex", section: "Patient Information", kind: "choice", label: "Sex", options: ["Male", "Female"] },
    { id: "ssn", section: "Patient Information", kind: "ssn", label: "SS#" },
    { id: "status", section: "Patient Information", kind: "choice", label: "Status", options: ["Married", "Single", "Child", "Widowed", "Divorced", "Foster Child"] },
    { id: "rp_name", section: "Responsible Party", kind: "text", label: "Name" },
    { id: "rp_rel", section: "Responsible Party", kind: "text", label: "Relationship" },
    { id: "rp_address", section: "Responsible Party", kind: "text", label: "Address" },
    { id: "rp_city", section: "Responsible Party", kind: "text", label: "City" },
    { id: "rp_state", section: "Responsible Party", kind: "text", label: "State" },
    { id: "rp_zip", section: "Responsible Party", kind: "text", label: "Zip code" },
    { id: "rp_cell", section: "Responsible Party", kind: "phone", label: "Wireless Phone (for txt reminders)" },
    { id: "rp_phone2", section: "Responsible Party", kind: "phone", label: "2nd Phone (optional)", optional: true },
    { id: "sms_consent", section: "Responsible Party", kind: "sms", label: "Text messages (optional)", optional: true },
    { id: "rp_email", section: "Responsible Party", kind: "email", label: "Family Email" },
    { id: "rp_emergency", section: "Responsible Party", kind: "text", label: "Emergency Contact" },
    { id: "rp_emergency_rel", section: "Responsible Party", kind: "text", label: "Relationship" },
    { id: "rp_emergency_phone", section: "Responsible Party", kind: "phone", label: "Phone" },
    { id: "ins_choice", section: "Insurance Information", kind: "choice", label: "Insurance information", options: ["I'll bring my card", "Fill in insurance"] },
    { id: "ins_name", section: "Insurance Information", kind: "text", label: "Subscriber's Name", when: function () { return data.ins_choice === "Fill in insurance"; } },
    { id: "ins_carrier", section: "Insurance Information", kind: "text", label: "Insurance Carrier", when: function () { return data.ins_choice === "Fill in insurance"; } },
    { id: "ins_id", section: "Insurance Information", kind: "text", label: "SS/Subscriber ID#", when: function () { return data.ins_choice === "Fill in insurance"; } },
    { id: "ins_birth", section: "Insurance Information", kind: "date", label: "Subscriber's Birthday", when: function () { return data.ins_choice === "Fill in insurance"; } },
    { id: "ins_employer", section: "Insurance Information", kind: "text", label: "Employer", when: function () { return data.ins_choice === "Fill in insurance"; } },
    { id: "policies", section: "Our Commitment", kind: "policies", label: "Our Commitment to Each Other" },
    { id: "q1", section: "Health History", kind: "yn", label: "1. Have you been under a physician's care or had any health problems in recent years?" },
    { id: "q1_explain", section: "Health History", kind: "text", label: "If yes, explain", when: function () { return data.q1 === "Yes"; } },
    { id: "q1_phys", section: "Health History", kind: "text", label: "Physician's name", when: function () { return data.q1 === "Yes"; } },
    { id: "q1_phone", section: "Health History", kind: "phone", label: "Phone", when: function () { return data.q1 === "Yes"; } },
    { id: "q2", section: "Health History", kind: "area", label: "2. Please list name and purpose of any medications you currently take" },
    { id: "q3", section: "Health History", kind: "yn", label: "3. Have any allergies?" },
    { id: "q3_all", section: "Health History", kind: "allergies", label: "Allergies", when: function () { return data.q3 === "Yes"; } },
    { id: "q4", section: "Health History", kind: "yn", label: "4. Are you pregnant or trying to get pregnant?", when: function () { return data.sex !== "Male"; } },
    { id: "q4_due", section: "Health History", kind: "date", label: "Due date", when: function () { return data.sex !== "Male" && data.q4 === "Yes"; } },
    { id: "q5", section: "Health History", kind: "yn", label: "5. Do you have any dental pain now?" },
    { id: "q6", section: "Health History", kind: "yn", label: "6. Does the dental treatment make you nervous?" },
    { id: "q7", section: "Health History", kind: "yn", label: "7. Are you interested in cosmetic procedures (bleaching, veneers)?" },
    { id: "q8", section: "Health History", kind: "yn", label: "8. Are you interested in Botox (therapeutic or cosmetic)?" },
    { id: "q9", section: "Health History", kind: "yn", label: "9. Do you have a history of gum disease?" },
    { id: "q10", section: "Health History", kind: "yn", label: "10. Do you want missing teeth replaced?" },
    { id: "q11", section: "Health History", kind: "text", label: "11. When was your last dental visit?" },
    { id: "q12", section: "Health History", kind: "area", label: "12. Other information the dentist should know", optional: true },
    { id: "conditions", section: "Conditions", kind: "grid", label: "Do you have or have you had any of the following?" },
    { id: "sign", section: "Signature", kind: "sign", label: "Signature" }
  ];
  if (!data.conditions) data.conditions = {};
  var today = new Date();
  data.sign_date = today.getFullYear() + "-" + String(today.getMonth() + 1).padStart(2, "0") + "-" + String(today.getDate()).padStart(2, "0");

  function visible() {
    return STEPS.filter(function (step) { return !step.when || step.when(); });
  }
  function extraOf(name) {
    var match = name.match(/\(([^)]+)\)/);
    if (!match) return "";
    var words = match[1].replace("?", "").split(" ");
    return words.map(function (word) { return word.charAt(0).toUpperCase() + word.slice(1); }).join(" ") + "?";
  }
  function answerText(step) {
    if (step.kind === "static" || step.kind === "policies") return "Read";
    if (step.kind === "boxes") {
      var detail = data.ref_detail ? " — " + data.ref_detail : "";
      return (data.referral || "") + detail;
    }
    if (step.kind === "allergies") {
      return ["Latex", "Antibiotics", "Metal", "Local Anesthetic"].filter(function (name) { return data.allergies[name]; }).concat(data.allergies.other ? ["Other: " + data.allergies.other] : []).join(", ");
    }
    if (step.kind === "grid") return "Conditions reviewed";
    if (step.kind === "sign") return data.sign_name || (data.sign_drawn ? "Drawn signature" : "");
    if (step.kind === "sms") return data.sms_consent ? "Yes" : "No";
    if (step.kind === "ssn") return data.ssn ? "•".repeat(String(data.ssn).length) : "";
    return data[step.id] || "";
  }
  function needed(step) {
    if (step.optional) return false;
    if (step.kind === "static" || step.kind === "policies" || step.kind === "grid" || step.kind === "allergies" || step.kind === "sms") return false;
    if (step.kind === "boxes") {
      if (!data.referral) return true;
      if (data.referral === "Location") return false;
      return !data.ref_detail;
    }
    if (step.kind === "sign") return !(data.sign_name || data.sign_drawn) || !data.sign_date || !data.sign_rel;
    return !data[step.id];
  }

  var done = document.getElementById("np-done");
  var current = document.getElementById("np-current");
  var progress = document.getElementById("np-progress");
  var nextBtn = document.getElementById("np-next");
  var backBtn = document.getElementById("np-back");
  var result = document.getElementById("np-result");
  var paperHost = document.getElementById("np-thumb");
  var sheet = document.getElementById("np-sheet");
  var sheetHost = document.getElementById("np-sheet-host");

  function paint() {
    var steps = visible();
    var step = steps[index];
    var sections = [];
    steps.forEach(function (item) { if (sections.indexOf(item.section) < 0) sections.push(item.section); });
    var sectionIndex = sections.indexOf(step.section) + 1;
    progress.textContent = step.section + " · " + sectionIndex + " of " + sections.length;
    done.innerHTML = "";
    steps.forEach(function (item, itemIndex) {
      if (itemIndex >= index) return;
      var text = answerText(item);
      if (!text) return;
      var button = document.createElement("button");
      button.type = "button";
      button.className = "np-sum hit";
      button.innerHTML = "<span>" + item.label + "</span> <b></b>";
      button.querySelector("b").textContent = text;
      button.addEventListener("click", function () { index = itemIndex; paint(); });
      done.appendChild(button);
    });
    current.innerHTML = "";
    var title = document.createElement("h1");
    title.className = "np-q";
    title.id = "np-q";
    title.textContent = step.kind === "q4" ? step.label : step.label;
    if (step.id === "q4") title.textContent = "4. Are you pregnant or trying to get pregnant?";
    current.appendChild(title);
    if (step.kind === "static") {
      var para = document.createElement("p");
      para.className = "np-static";
      para.textContent = step.html;
      current.appendChild(para);
    } else if (step.kind === "policies") {
      var block = document.createElement("div");
      block.className = "np-static";
      block.innerHTML = "<h2>Warranty</h2><p></p><h2>Privacy Policy</h2><p></p><h2>Consent to Procedures</h2><p></p><h2>Payment Policy</h2>";
      var ps = block.querySelectorAll("p");
      ps[0].textContent = WARRANTY;
      ps[1].textContent = PRIVACY;
      ps[2].textContent = CONSENT;
      PAY.forEach(function (line) {
        var item = document.createElement("p");
        if (Array.isArray(line)) { item.className = "np-red"; item.textContent = line[0]; }
        else item.textContent = line;
        block.appendChild(item);
      });
      current.appendChild(block);
    } else if (step.kind === "boxes") {
      var boxes = document.createElement("div");
      boxes.className = "np-boxes";
      ["Referral", "Location", "Advertisement", "Other"].forEach(function (option) {
        if (data.referral && data.referral !== option) return;
        var button = document.createElement("button");
        button.type = "button";
        button.className = "np-box hit" + (data.referral === option ? " is-on" : "");
        button.textContent = option;
        button.addEventListener("click", function () {
          data.referral = option;
          if (option === "Location") data.ref_detail = "";
          paint();
        });
        boxes.appendChild(button);
      });
      current.appendChild(boxes);
      if (data.referral && data.referral !== "Location") {
        var follow = document.createElement("label");
        follow.className = "np-static";
        var prompt = data.referral === "Referral" ? "who?" : data.referral === "Advertisement" ? "which one?" : "please describe";
        follow.appendChild(document.createTextNode(prompt));
        var input = document.createElement("input");
        input.className = "np-input";
        input.value = data.ref_detail || "";
        input.addEventListener("input", function () { data.ref_detail = input.value; paintPaper(); });
        follow.appendChild(input);
        current.appendChild(follow);
      }
      if (data.referral) {
        var change = document.createElement("button");
        change.type = "button";
        change.className = "text-link hit np-change";
        change.textContent = "Change";
        change.addEventListener("click", function () { data.referral = ""; data.ref_detail = ""; paint(); });
        current.appendChild(change);
      }
    } else if (step.kind === "choice") {
      var choices = document.createElement("div");
      choices.className = "np-boxes";
      step.options.forEach(function (option) {
        var button = document.createElement("button");
        button.type = "button";
        button.className = "np-box hit" + (data[step.id] === option ? " is-on" : "");
        button.textContent = option;
        button.addEventListener("click", function () {
          data[step.id] = option;
          if (step.id === "sex" && option === "Male") { data.q4 = ""; data.q4_due = ""; }
          paint();
        });
        choices.appendChild(button);
      });
      current.appendChild(choices);
    } else if (step.kind === "yn") {
      var row = document.createElement("div");
      row.className = "np-yn";
      ["Yes", "No"].forEach(function (option) {
        var button = document.createElement("button");
        button.type = "button";
        button.className = "hit" + (data[step.id] === option ? " is-on" : "");
        button.textContent = option;
        button.addEventListener("click", function () { data[step.id] = option; paint(); });
        row.appendChild(button);
      });
      current.appendChild(row);
    } else if (step.kind === "allergies") {
      var group = document.createElement("div");
      group.className = "np-boxes";
      ["Latex", "Antibiotics", "Metal", "Local Anesthetic"].forEach(function (name) {
        var button = document.createElement("button");
        button.type = "button";
        button.className = "np-box hit" + (data.allergies[name] ? " is-on" : "");
        button.textContent = name;
        button.addEventListener("click", function () { data.allergies[name] = !data.allergies[name]; paint(); });
        group.appendChild(button);
      });
      var other = document.createElement("label");
      other.textContent = "Other (explain)";
      var otherInput = document.createElement("input");
      otherInput.className = "np-input";
      otherInput.value = data.allergies.other || "";
      otherInput.addEventListener("input", function () { data.allergies.other = otherInput.value; paintPaper(); });
      other.appendChild(otherInput);
      current.appendChild(group);
      current.appendChild(other);
    } else if (step.kind === "grid") {
      var grid = document.createElement("div");
      grid.className = "np-grid";
      CONDITIONS.forEach(function (name) {
        var cell = document.createElement("div");
        cell.className = "np-cond";
        var label = document.createElement("p");
        label.textContent = name;
        cell.appendChild(label);
        var yn = document.createElement("div");
        yn.className = "np-yn";
        ["Yes", "No"].forEach(function (option) {
          var button = document.createElement("button");
          button.type = "button";
          button.className = "hit" + (data.conditions[name] === option ? " is-on" : "");
          button.textContent = option;
          button.addEventListener("click", function () { data.conditions[name] = option; paint(); });
          yn.appendChild(button);
        });
        cell.appendChild(yn);
        var extra = extraOf(name);
        if (extra && data.conditions[name] === "Yes") {
          var extraInput = document.createElement("input");
          extraInput.className = "np-input";
          extraInput.placeholder = extra;
          extraInput.value = data.conditions[name + "_extra"] || "";
          extraInput.addEventListener("input", function () { data.conditions[name + "_extra"] = extraInput.value; paintPaper(); });
          cell.appendChild(extraInput);
        }
        grid.appendChild(cell);
      });
      current.appendChild(grid);
    } else if (step.kind === "sms") {
      var sms = document.createElement("label");
      sms.className = "sms-consent np-static";
      var smsBox = document.createElement("input");
      smsBox.type = "checkbox";
      smsBox.name = "sms_consent";
      smsBox.value = "yes";
      smsBox.checked = !!data.sms_consent;
      smsBox.addEventListener("change", function () { data.sms_consent = smsBox.checked; paintPaper(); });
      var smsText = document.createElement("span");
      smsText.innerHTML = 'I agree to receive text messages from Cascade Family Dental, including appointment reminders, verification links, care follow-ups and account notifications. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of any purchase or service. See our <a href="../../sms-terms/index.html">SMS Terms</a> and <a href="../../privacy-policy/index.html">Privacy Policy</a>.';
      sms.appendChild(smsBox);
      sms.appendChild(smsText);
      current.appendChild(sms);
    } else if (step.kind === "sign") {
      var sign = document.createElement("div");
      sign.className = "np-sign np-static";
      var cert = document.createElement("p");
      cert.textContent = CERT;
      sign.appendChild(cert);
      var nameLabel = document.createElement("label");
      nameLabel.textContent = "Signature (Patient, legal guardian or authorized agent of patient)";
      var nameInput = document.createElement("input");
      nameInput.className = "np-input";
      nameInput.value = data.sign_name || "";
      nameInput.addEventListener("input", function () { data.sign_name = nameInput.value; paintPaper(); });
      nameLabel.appendChild(nameInput);
      var canvas = document.createElement("canvas");
      canvas.className = "np-pad";
      canvas.width = 640;
      canvas.height = 160;
      var ctx = canvas.getContext("2d");
      ctx.strokeStyle = "#2a2623";
      ctx.lineWidth = 2;
      var drawing = false;
      function point(event) {
        var rect = canvas.getBoundingClientRect();
        var src = event.touches ? event.touches[0] : event;
        return { x: (src.clientX - rect.left) * canvas.width / rect.width, y: (src.clientY - rect.top) * canvas.height / rect.height };
      }
      function start(event) { drawing = true; var p = point(event); ctx.beginPath(); ctx.moveTo(p.x, p.y); }
      function move(event) { if (!drawing) return; var p = point(event); ctx.lineTo(p.x, p.y); ctx.stroke(); data.sign_drawn = canvas.toDataURL(); paintPaper(); }
      canvas.addEventListener("pointerdown", start);
      canvas.addEventListener("pointermove", move);
      canvas.addEventListener("pointerup", function () { drawing = false; });
      var dateLabel = document.createElement("label");
      dateLabel.textContent = "Date";
      var dateInput = document.createElement("input");
      dateInput.type = "date";
      dateInput.className = "np-input";
      dateInput.value = data.sign_date;
      dateInput.addEventListener("input", function () { data.sign_date = dateInput.value; paintPaper(); });
      dateLabel.appendChild(dateInput);
      var relLabel = document.createElement("label");
      relLabel.textContent = "Relationship to Patient";
      var relInput = document.createElement("input");
      relInput.className = "np-input";
      relInput.value = data.sign_rel || "";
      relInput.addEventListener("input", function () { data.sign_rel = relInput.value; paintPaper(); });
      relLabel.appendChild(relInput);
      sign.appendChild(nameLabel);
      sign.appendChild(canvas);
      sign.appendChild(dateLabel);
      sign.appendChild(relLabel);
      current.appendChild(sign);
    } else {
      var field = document.createElement("label");
      field.className = "np-static";
      var control = document.createElement(step.kind === "area" ? "textarea" : "input");
      control.className = "np-input";
      if (step.kind === "date") control.type = "date";
      else if (step.kind === "phone") control.type = "tel";
      else if (step.kind === "email") control.type = "email";
      else if (step.kind === "ssn") { control.type = "password"; control.autocomplete = "off"; control.setAttribute("inputmode", "numeric"); }
      else if (step.kind !== "area") control.type = "text";
      control.autocomplete = "off";
      control.setAttribute("aria-labelledby", "np-q");
      control.value = data[step.id] || "";
      control.addEventListener("input", function () { data[step.id] = control.value; paintPaper(); });
      field.appendChild(control);
      current.appendChild(field);
      control.focus();
    }
    var stepsNow = visible();
    nextBtn.textContent = index >= stepsNow.length - 1 ? "Finish" : "Next";
    backBtn.disabled = index === 0;
    paintPaper();
  }

  function line(label, value, hot) {
    var row = document.createElement("p");
    row.dataset.hl = label;
    if (hot) row.className = "is-hot";
    var strong = document.createElement("b");
    strong.textContent = label + ": ";
    var span = document.createElement("span");
    span.className = value ? "filled" : "";
    span.textContent = value || "";
    row.appendChild(strong);
    row.appendChild(span);
    return row;
  }
  function tick(on) {
    var mark = document.createElement("span");
    mark.className = "tick" + (on ? " on" : "");
    return mark;
  }
  function paintPaper() {
    var step = visible()[index];
    var paper = document.createElement("div");
    paper.className = "np-paper";
    paper.id = "np-paper";
    var logo = document.createElement("img");
    logo.className = "logo";
    logo.alt = "";
    logo.src = root.getAttribute("data-logo");
    paper.appendChild(logo);
    paper.appendChild(line("Intro", "Read", step.id === "intro"));
    var referral = document.createElement("p");
    ["Referral", "Location", "Advertisement", "Other"].forEach(function (option) {
      referral.appendChild(tick(data.referral === option));
      referral.appendChild(document.createTextNode(option + " "));
    });
    if (data.ref_detail) {
      var detail = document.createElement("span");
      detail.className = "filled";
      detail.textContent = data.ref_detail;
      referral.appendChild(detail);
    }
    paper.appendChild(referral);
    var fields = [
      ["Patient Information", ""],
      ["Legal Name", "legal"], ["Preferred Name", "preferred"], ["Birth date", "birth"], ["Sex", "sex"],
      ["SS#", "ssn"], ["Status", "status"],
      ["Responsible Party", ""],
      ["Name", "rp_name"], ["Relationship", "rp_rel"], ["Address", "rp_address"], ["City", "rp_city"],
      ["State", "rp_state"], ["Zip code", "rp_zip"], ["Wireless Phone", "rp_cell"], ["2nd Phone", "rp_phone2"],
      ["SMS consent", "sms_consent"],
      ["Family Email", "rp_email"], ["Emergency Contact", "rp_emergency"], ["Relationship", "rp_emergency_rel"],
      ["Phone", "rp_emergency_phone"],
      ["Insurance Information", ""],
      ["Subscriber's Name", "ins_name"], ["Insurance Carrier", "ins_carrier"], ["SS/Subscriber ID#", "ins_id"],
      ["Subscriber's Birthday", "ins_birth"], ["Employer", "ins_employer"],
      ["Health History", ""],
      ["Physician care", "q1"], ["If yes, explain", "q1_explain"], ["Physician's name", "q1_phys"], ["Phone", "q1_phone"],
      ["Medications", "q2"], ["Allergies", "q3"], ["Pregnant", "q4"], ["Due date", "q4_due"],
      ["Dental pain", "q5"], ["Nervous", "q6"], ["Cosmetic interest", "q7"], ["Botox interest", "q8"],
      ["Gum disease", "q9"], ["Replace missing teeth", "q10"], ["Last dental visit", "q11"], ["Other information", "q12"]
    ];
    fields.forEach(function (pair) {
      if (!pair[1]) {
        var heading = document.createElement("h3");
        heading.textContent = pair[0];
        paper.appendChild(heading);
        return;
      }
      var value = data[pair[1]] || "";
      if (pair[1] === "ssn" && value) value = "•".repeat(String(data.ssn).length);
      if (pair[1] === "q4" && data.sex === "Male") value = "";
      if (pair[1] === "sms_consent") value = data.sms_consent ? "Yes" : "No";
      paper.appendChild(line(pair[0], value, step && step.id === pair[1]));
    });
    ["Latex", "Antibiotics", "Metal", "Local Anesthetic"].forEach(function (name) {
      var item = document.createElement("p");
      item.appendChild(tick(!!data.allergies[name]));
      item.appendChild(document.createTextNode(name));
      paper.appendChild(item);
    });
    if (data.allergies.other) paper.appendChild(line("Other allergy", data.allergies.other, step && step.id === "q3_all"));
    CONDITIONS.forEach(function (name) {
      var item = document.createElement("p");
      if (step && step.id === "conditions") item.className = "is-hot";
      item.appendChild(tick(data.conditions[name] === "Yes"));
      item.appendChild(document.createTextNode(name + " " + (data.conditions[name] || "")));
      if (data.conditions[name + "_extra"]) {
        var extra = document.createElement("span");
        extra.className = "filled";
        extra.textContent = " " + data.conditions[name + "_extra"];
        item.appendChild(extra);
      }
      paper.appendChild(item);
    });
    [0, 1].forEach(function () {
      var block = document.createElement("div");
      block.className = "sig";
      block.appendChild(line("Signature", data.sign_name || "", step && step.id === "sign"));
      if (data.sign_drawn) {
        var image = document.createElement("img");
        image.src = data.sign_drawn;
        image.alt = "";
        block.appendChild(image);
      }
      block.appendChild(line("Date", data.sign_date || "", false));
      block.appendChild(line("Relationship to Patient", data.sign_rel || "", false));
      paper.appendChild(block);
    });
    var enlarged = sheet.open;
    paperHost.innerHTML = "";
    if (!enlarged) paperHost.appendChild(paper);
    else {
      sheetHost.innerHTML = "";
      sheetHost.appendChild(paper);
    }
  }

  function go(delta) {
    var steps = visible();
    if (delta > 0 && needed(steps[index])) {
      var field = current.querySelector("input, textarea");
      if (field) field.focus();
      return;
    }
    if (delta > 0 && index >= steps.length - 1) {
      result.hidden = false;
      result.textContent = "Prototype only. Nothing was sent.";
      return;
    }
    index = Math.max(0, Math.min(steps.length - 1, index + delta));
    result.hidden = true;
    paint();
  }
  nextBtn.addEventListener("click", function () { go(1); });
  backBtn.addEventListener("click", function () { go(-1); });
  current.addEventListener("keydown", function (event) {
    if (event.key === "Enter" && event.target.tagName !== "TEXTAREA") {
      event.preventDefault();
      go(1);
    }
  });
  function openSheet() {
    if (typeof sheet.showModal === "function") sheet.showModal();
    paint();
  }
  document.getElementById("np-open").addEventListener("click", openSheet);
  paperHost.addEventListener("click", openSheet);
  paperHost.addEventListener("keydown", function (event) { if (event.key === "Enter") openSheet(); });
  document.getElementById("np-close").addEventListener("click", function () { sheet.close(); paint(); });
  sheet.addEventListener("close", function () { paint(); });
  paint();
})();
