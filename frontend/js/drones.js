fetch("http://127.0.0.1:5000/drones")
    .then(response => response.json())
    .then(data => {

        let tableBody =
            document.getElementById("drone-table-body");

        data.forEach(drone => {

            let row = `
                <tr>
                    <td>${drone.drone_id}</td>
                    <td>${drone.battery}</td>
                    <td>${drone.health_score}</td>
                    <td>${drone.risk_level}</td>
                </tr>
            `;

            tableBody.innerHTML += row;
        });

    })
    .catch(error => console.error(error));