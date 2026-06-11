let patients = [];
let selectedIndex = null;

// Charts
let hrChart = null;
let bpChart = null;

document.addEventListener("DOMContentLoaded", () => {
    loadPatients();
    loadAlerts();

    setInterval(() => {
        loadPatients();
        loadAlerts();
    }, 3000);
});


// =========================
// LOAD PATIENTS
// =========================
async function loadPatients() {
    try {
        let res = await fetch("/patients");
        patients = await res.json();

        let html = "";

        patients.forEach((p, i) => {
            let status = (p.risk_level || "").toUpperCase();

            let color =
                status === "EMERGENCY" ? "critical" :
                status === "HIGH" ? "high" :
                status === "MEDIUM" ? "medium" :
                "stable";

            let active = (i === selectedIndex) ? "active" : "";

            html += `
                <div class="patient ${color} ${active}" onclick="showVitals(${i})">
                    <b>${p.name}</b><br>
                    <small>Status: ${status}</small>
                </div>
            `;
        });

        document.getElementById("patientList").innerHTML = html;

    } catch (err) {
        console.log("Patient load error:", err);
    }
}


// =========================
// AI RISK ENGINE (NEW)
// =========================
function calculateRisk(data) {
    let score = 0;

    if (data.heart_rate > 120) score += 2;
    if (data.bp_sys > 160) score += 2;
    if (data.spo2 < 90) score += 3;
    if (data.temperature > 38) score += 1;

    let level =
        score >= 7 ? "EMERGENCY" :
        score >= 5 ? "HIGH" :
        score >= 3 ? "MEDIUM" :
        "STABLE";

    return { score, level };
}


// =========================
// SHOW VITALS + AI + CHARTS
// =========================
function showVitals(i) {

    selectedIndex = i;
    loadPatients();

    let p = patients[i];

    fetch(`/vitals/${p.id}`)
        .then(res => res.json())
        .then(data => {

            // =====================
            // AI ANALYSIS
            // =====================
            let ai = calculateRisk(data);

            document.getElementById("vitalsBox").innerHTML = `
                <div>❤️ Heart Rate: <b>${data.heart_rate ?? "-"}</b></div>
                <div>🩸 BP: <b>${data.bp_sys ?? "-"}</b></div>
                <div>🫁 SpO₂: <b>${data.spo2 ?? "-"}</b></div>
                <div>🌡 Temperature: <b>${data.temperature ?? "-"}</b></div>

                <br>

                <div>🤖 AI Risk Score: <b>${ai.score}</b></div>
                <div>🚨 AI Risk Level: <b>${ai.level}</b></div>
            `;

            // =====================
            // AUTO EMERGENCY ALERT
            // =====================
            if (ai.level === "EMERGENCY") {
                console.log("EMERGENCY ALERT:", p.name);
            }

            // =====================
            // FAKE TREND DATA (SIMULATION)
            // =====================
            let labels = ["T1", "T2", "T3", "T4", "T5"];

            let hrData = [
                data.heart_rate - 6,
                data.heart_rate - 3,
                data.heart_rate,
                data.heart_rate + 2,
                data.heart_rate + 5
            ];

            let bpData = [
                data.bp_sys - 5,
                data.bp_sys - 2,
                data.bp_sys,
                data.bp_sys + 3,
                data.bp_sys + 6
            ];

            // =====================
            // DESTROY OLD CHARTS
            // =====================
            if (hrChart) hrChart.destroy();
            if (bpChart) bpChart.destroy();

            // =====================
            // HEART RATE CHART
            // =====================
            hrChart = new Chart(document.getElementById("hrChart"), {
                type: "line",
                data: {
                    labels: labels,
                    datasets: [{
                        label: "Heart Rate Trend",
                        data: hrData,
                        borderColor: "#ef4444",
                        tension: 0.4,
                        fill: false
                    }]
                }
            });

            // =====================
            // BP CHART
            // =====================
            bpChart = new Chart(document.getElementById("bpChart"), {
                type: "line",
                data: {
                    labels: labels,
                    datasets: [{
                        label: "BP Trend",
                        data: bpData,
                        borderColor: "#3b82f6",
                        tension: 0.4,
                        fill: false
                    }]
                }
            });

        })
        .catch(err => {
            console.log("Vitals error:", err);
        });
}


// =========================
// ALERT SYSTEM
// =========================
async function loadAlerts() {
    try {
        let res = await fetch("/alerts");
        let data = await res.json();

        let box = document.getElementById("alertBox");

        box.innerHTML = Array.isArray(data) && data.length
            ? data.map(a => `<div class="alert">⚠ ${a}</div>`).join("")
            : "<div class='vital'>No alerts</div>";

    } catch (err) {
        console.log("Alert error:", err);
    }
}