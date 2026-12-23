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
     document.getElementById("followup-form").hidden = false;

    server_responses = data.test_responses;
    if (server_responses.length > 0) {
      const responseContainer = document.getElementById("server-responses");
      responseContainer.textContent = "Suggested design:";
      for (const response of server_responses) {
        if (response.additional_requirement) {
          const requirementText = document.createElement("p");
          requirementText.textContent = `Additional requirement: ${response.additional_requirement}`;
          responseContainer.appendChild(requirementText);
        }
        const responseText = document.createElement("p");        
        responseText.textContent = response.response;
        img = document.createElement("img");
        img.src = response.imagelink;
        img.alt = "Design suggestion";
        img.style.maxWidth = "300px";
        responseContainer.appendChild(responseText);
        responseContainer.appendChild(img);
      }
    }
    
  }
});