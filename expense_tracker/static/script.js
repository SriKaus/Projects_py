const API_URL = "http://127.0.0.1:5000";

async function fetchExpenses() {
  const res = await fetch(`${API_URL}/expenses`);
  const data = await res.json();
  const tbody = document.querySelector("#expensesTable tbody");
  tbody.innerHTML = "";
  data.forEach(exp => {
    const row = `<tr><td>${exp[0]}</td><td>${exp[1]}</td><td>₹${exp[2]}</td><td>${exp[3]}</td><td>${exp[4]}</td></tr>`;
    tbody.innerHTML += row;
  });
}

async function addExpense() {
  const category = document.getElementById("category").value;
  const amount = document.getElementById("amount").value;
  const description = document.getElementById("description").value;
  const date = document.getElementById("date").value;

  const res = await fetch(`${API_URL}/expenses`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ category, amount, description, date })
  });

  const result = await res.json();
  alert(result.message);
  fetchExpenses();
}

fetchExpenses(); // Load on page load
