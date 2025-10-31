document.getElementById("analyze").addEventListener("click", async () => {
  const jobDesc = document.getElementById("job").value;
  if (!jobDesc.trim()) {
    alert("Please enter a job description!");
    return;
  }

  const res = await fetch("/rank", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ job_description: jobDesc }),
  });
  const data = await res.json();

  const resultsDiv = document.getElementById("results");
  resultsDiv.innerHTML = "<h3>🏆 Ranked Applicants:</h3>";

  data.forEach((r) => {
    const item = document.createElement("div");
    item.className = "card";
    item.innerHTML = `
      <strong>${r.name}</strong> — ${r.skills}<br>
      Experience: ${r.experience} years<br>
      <b>Match Score:</b> ${r.match_score}%
    `;
    resultsDiv.appendChild(item);
  });
});
