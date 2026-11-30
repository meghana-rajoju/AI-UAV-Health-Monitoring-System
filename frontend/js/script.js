fetch("http://127.0.0.1:5000/summary")
    .then(response => response.json())
    .then(data => {

        document.getElementById("total-drones").innerText =
            data.total_drones;

        document.getElementById("total-anomalies").innerText =
            data.total_anomalies;

        document.getElementById("avg-health").innerText =
            data.average_health_score;

        document.getElementById("total-records").innerText =
            data.total_records;

        document.getElementById("high-risk").innerText =
            Math.floor(data.total_anomalies * 0.3);

    })
    .catch(error => {
        console.error(error);
    });