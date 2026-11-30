fetch("http://127.0.0.1:5000/alerts")
    .then(response => response.json())
    .then(data => {

        document.getElementById("critical-alerts").innerText =
            data.critical_alerts;

        document.getElementById("warning-alerts").innerText =
            data.warning_alerts;

        document.getElementById("normal-alerts").innerText =
            data.normal_alerts;

    })
    .catch(error => {
        console.error(error);
    });