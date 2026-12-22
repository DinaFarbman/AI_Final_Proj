document.addEventListener("DOMContentLoaded", async () => {
  const response = await fetch("/chathistory");
  if (!response.ok) throw new Error("Could not load session data");

  const data = await response.json();
  const container = document.getElementById("previous-request");
  const request = data.client_initial_request;

  if (request) {
    const form = document.querySelector("form");
    const clearButton = form.querySelector('button[formaction="/clear-session"]');

    if (request.message) {
      document.getElementById("message").value = request.message[0];
    }
    if (request.size) {
      document.getElementById("size").value = request.size[0];
    }
    for (const [field, values] of Object.entries(request)) {
      for (const value of values) {
        const input = form.querySelector(`[name="${field}"][value="${value}"]`);
        if (input) input.checked = true;
      }
    }

    for (const control of form.elements) {
      if (control !== clearButton) control.disabled = true;
    }

    container.textContent = "Submitted request:";
    for (const [field, values] of Object.entries(request)) {
      const row = document.createElement("p");
      row.textContent = `${field}: ${values.join(", ")}`;
      container.appendChild(row);
    }
  }
});