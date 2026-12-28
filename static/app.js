let chart;
document.getElementById("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const result = document.getElementById("result");
  try {
    const res = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(new FormData(event.target))),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error);
    result.textContent = `Estimated recovery: ${data.recovery_days} days`;
    chart?.destroy();
    chart = new Chart(document.getElementById("chart"), {
      type: "bar",
      data: {
        labels: [1, 2, 3, 4, 5].map((s) => `Severity ${s}`),
        datasets: [{ label: "Estimated days", data: data.by_severity }],
      },
    });
  } catch (error) {
    result.textContent = error.message;
  }
});
