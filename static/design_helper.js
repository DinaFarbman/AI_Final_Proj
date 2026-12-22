document.addEventListener("DOMContentLoaded", async () => {
  const response = await fetch("/chathistory");
  if (!response.ok) throw new Error("Could not load session data");

  const data = await response.json();
  const container = document.getElementById("previous-request");
  const request = data.client_initial_request;

  if (request) {
    for (const [field, values] of Object.entries(request)) {
      const row = document.createElement("p");
      row.textContent = `${field}: ${values.join(", ")}`;
      container.appendChild(row);
    }
  }
});