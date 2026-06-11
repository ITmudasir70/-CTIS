document.addEventListener("DOMContentLoaded", startLiveUpdates);

// ==========================
// LOAD ALERTS
// ==========================
async function loadAlerts() {
    try {
        let res = await fetch("/alerts");
        let data = await res.json();

        let html = "";

        // SAFE CHECK
        let alerts = Array.isArray(data) ? data : (data.alerts || []);

        alerts.forEach(a => {
            html += `<div class="alert">⚠ ${a}</div>`;
        });

        document.getElementById("alertBox").innerHTML = html;

    } catch (err) {
        console.log("Alerts error:", err);
    }
}

// ==========================
// AUTO REFRESH SYSTEM
// ==========================
function startLiveUpdates() {

    // initial load (safe check)
    if (typeof loadPatients === "function") {
        loadPatients();
    }

    loadAlerts();

    setInterval(() => {
        if (typeof loadPatients === "function") {
            loadPatients();
        }
        loadAlerts();
    }, 3000);
}