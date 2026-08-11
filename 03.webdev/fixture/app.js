// DOM layer: renders SERVERS into the table. Loaded after logic.js.

function renderRows(rows) {
  const tbody = document.querySelector("#servers tbody");
  tbody.innerHTML = "";
  for (const s of rows) {
    const tr = document.createElement("tr");
    for (const cell of [s.name, s.region, String(s.uptimeDays), formatMemory(s.memoryMB)]) {
      const td = document.createElement("td");
      td.textContent = cell;
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }
}

document.addEventListener("DOMContentLoaded", () => renderRows(SERVERS));
