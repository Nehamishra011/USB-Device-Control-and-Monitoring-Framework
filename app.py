from flask import Flask, render_template, jsonify, request

from database import (
    initialize_database,
    get_events,
    get_blocked_devices,
    block_device,
    unblock_device
)

from usb_monitor import start_monitor


app = Flask(__name__)

initialize_database()
start_monitor()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/events")
def events():
    return jsonify(get_events())


@app.route("/api/blocked")
def blocked():
    return jsonify(get_blocked_devices())


@app.route("/api/block", methods=["POST"])
def block():

    data = request.get_json()

    device_id = data.get("device_id")
    device_name = data.get("device_name", "Unknown Device")

    if not device_id:
        return jsonify({
            "success": False,
            "message": "Device ID is required"
        }), 400

    result = block_device(
        device_id,
        device_name
    )

    if result:

        return jsonify({
            "success": True,
            "message": "Device added to blocked list"
        })

    return jsonify({
        "success": False,
        "message": "Device is already blocked"
    })


@app.route("/api/unblock", methods=["POST"])
def unblock():

    data = request.get_json()

    device_id = data.get("device_id")

    if not device_id:
        return jsonify({
            "success": False,
            "message": "Device ID is required"
        }), 400

    unblock_device(device_id)

    return jsonify({
        "success": True,
        "message": "Device removed from blocked list"
    })


if __name__ == "__main__":

    print("--------------------------------")
    print("USB Device Control Framework")
    print("--------------------------------")
    print("Dashboard: http://127.0.0.1:5000")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )