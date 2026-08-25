async function loadEvents() {

    const response = await fetch("/api/events");

    const events = await response.json();

    const table = document.getElementById("eventsTable");

    table.innerHTML = "";

    let connected = 0;

    events.forEach(event => {

        if (event.event_type === "CONNECTED") {
            connected++;
        }

        const row = document.createElement("tr");

        row.innerHTML = `
            <td class="${event.event_type === "CONNECTED"
                ? "connected"
                : "disconnected"}">
                ${event.event_type}
            </td>

            <td>
                ${event.device_name || "-"}
            </td>

            <td>
                ${event.device_id || "-"}
            </td>

            <td>
                ${event.drive_letter || "-"}
            </td>

            <td>
                ${event.timestamp}
            </td>
        `;

        table.appendChild(row);
    });

    document.getElementById("totalEvents").textContent =
        events.length;

    document.getElementById("connectedDevices").textContent =
        connected;
}


async function loadBlocked() {

    const response = await fetch("/api/blocked");

    const devices = await response.json();

    const table = document.getElementById("blockedTable");

    table.innerHTML = "";

    devices.forEach(device => {

        const row = document.createElement("tr");

        row.innerHTML = `
            <td>
                ${device.device_name}
            </td>

            <td>
                ${device.device_id}
            </td>

            <td>
                ${device.blocked_at}
            </td>

            <td>
                <button
                    class="unblock"
                    onclick="unblockDevice('${device.device_id}')">
                    Unblock
                </button>
            </td>
        `;

        table.appendChild(row);
    });

    document.getElementById("blockedDevices").textContent =
        devices.length;
}


async function unblockDevice(deviceId) {

    const response = await fetch("/api/unblock", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            device_id: deviceId
        })

    });

    const result = await response.json();

    alert(result.message);

    loadBlocked();
}


function refreshDashboard() {

    loadEvents();
    loadBlocked();

}


refreshDashboard();

setInterval(refreshDashboard, 3000);