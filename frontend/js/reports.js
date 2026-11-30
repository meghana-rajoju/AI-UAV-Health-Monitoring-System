fetch("http://127.0.0.1:5000/summary")
    .then(response => response.json())
    .then(data => {

        document.getElementById("report-drones").innerText =
            data.total_drones;

        document.getElementById("report-records").innerText =
            data.total_records;

        document.getElementById("report-anomalies").innerText =
            data.total_anomalies;

        document.getElementById("report-health").innerText =
            data.average_health_score;

    })
    .catch(error => {
        console.error(error);
    });