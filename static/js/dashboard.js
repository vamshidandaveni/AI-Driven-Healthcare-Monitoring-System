// -------------------------------
// Protect Dashboard
// -------------------------------
if (localStorage.getItem("loggedIn") !== "true") {
    window.location.href = "/";
}

// Welcome message
const userEmail = localStorage.getItem("userEmail");
if (userEmail) {
    document.getElementById("welcome-text").innerText =
        "Welcome 👋 " + userEmail;
}

// -------------------------------
// Fetch Health Data
// -------------------------------
async function fetchHealthData() {
    try {
        const response = await fetch("/predict");
        const data = await response.json();

        document.getElementById("heart-rate").innerText = data.vitals.heart_rate;
        document.getElementById("spo2").innerText = data.vitals.spo2;
        document.getElementById("steps").innerText = data.vitals.steps;
        document.getElementById("sleep").innerText = data.vitals.sleep_hours;

        const riskEl = document.getElementById("risk-level");
        riskEl.innerText = data.risk_level;
        riskEl.className = "";

        if (data.risk_level === "LOW") riskEl.classList.add("low");
        if (data.risk_level === "MODERATE") riskEl.classList.add("moderate");
        if (data.risk_level === "HIGH") riskEl.classList.add("high");

        document.getElementById("risk-score").innerText = data.risk_score;
        document.getElementById("ai-text").innerText = data.ai_explanation;

    } catch (error) {
        document.getElementById("ai-text").innerText =
            "Unable to fetch health data.";
    }
}

// Initial load + auto refresh
fetchHealthData();
setInterval(fetchHealthData, 5000);
