// ALDRISE lightweight enhancements: 1-click code copy & static contact form handler
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("pre").forEach((pre) => {
    const code = pre.querySelector("code");
    if (!code) return;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.textContent = "Copy";
    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(code.innerText.trim());
        btn.textContent = "Copied";
        setTimeout(() => { btn.textContent = "Copy"; }, 1600);
      } catch (_) {
        btn.textContent = "Select & copy";
      }
    });
    pre.appendChild(btn);
  });

  const form = document.getElementById("aldrise-contact-form");
  if (form) {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const first = (form.querySelector('[name="first_name"]')?.value || "").trim();
      const last  = (form.querySelector('[name="last_name"]')?.value || "").trim();
      const email = (form.querySelector('[name="email"]')?.value || "").trim();
      const msg   = (form.querySelector('[name="message"]')?.value || "").trim();
      const status = document.getElementById("contact-form-status");
      const endpoint = (form.getAttribute("data-endpoint") || "").trim();

      if (endpoint) {
        try {
          const res = await fetch(endpoint, {
            method: "POST",
            headers: { "Content-Type": "application/json", "Accept": "application/json" },
            body: JSON.stringify({ name: `${first} ${last}`.trim(), email, message: msg })
          });
          if (res.ok) {
            form.reset();
            if (status) status.textContent = "Thank you — your message has been sent to contact@aldrise.com.";
            return;
          }
        } catch (_) {}
      }

      const fullName = `${first} ${last}`.trim();
      const subject = encodeURIComponent(`ALDRISE Inquiry from ${fullName}`);
      const body = encodeURIComponent(`From: ${fullName} <${email}>\n\n${msg}`);
      window.location.href = `mailto:contact@aldrise.com?subject=${subject}&body=${body}`;
      if (status) {
        status.innerHTML = 'Opened your email client addressed to <a href="mailto:contact@aldrise.com">contact@aldrise.com</a>.';
      }
    });
  }
});
