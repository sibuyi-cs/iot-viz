"""Build the MQTT to WebSocket flow. The dashboard is not part of this flow."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

READING = r"""
let body = msg.payload;
if (Buffer.isBuffer(body)) body = body.toString("utf8");
if (typeof body === "string") {
    try { body = JSON.parse(body); }
    catch (err) {
        node.warn("Ignored a payload that was not JSON");
        return null;
    }
}
if (!body || typeof body !== "object") return null;

if (body.type === "hello") {
    const latest = flow.get("latest");
    if (!latest) return null;
    msg.payload = latest;
    return msg;
}

if (body.uplink_message) {
    const up = body.uplink_message;
    const decoded = up.decoded_payload || {};
    const rx = (up.rx_metadata && up.rx_metadata[0]) || {};
    const ids = body.end_device_ids || {};
    const lora = up.settings && up.settings.data_rate && up.settings.data_rate.lora;
    body = {
        deviceName: ids.device_id,
        devEui: ids.dev_eui,
        tempC: decoded.tempC,
        humidityPct: decoded.humidityPct,
        batteryPct: decoded.batteryPct,
        counter: decoded.counter != null ? decoded.counter : up.f_cnt,
        rssi: rx.rssi,
        snr: rx.snr,
        sf: lora ? lora.spreading_factor : undefined,
        frequencyHz: up.settings ? Number(up.settings.frequency) : undefined,
        fPort: up.f_port,
        receivedAt: up.received_at || body.received_at,
        alarm: decoded.alarm
    };
}

const tempC = Number(body.tempC);
const humidityPct = Number(body.humidityPct);
const batteryPct = Number(body.batteryPct);
if (!Number.isFinite(tempC) || !Number.isFinite(humidityPct) || !Number.isFinite(batteryPct)) {
    node.warn("Reading needs numeric tempC, humidityPct and batteryPct");
    return null;
}

const previous = flow.get("latest") || {};
const receivedAt = body.receivedAt && !Number.isNaN(Date.parse(body.receivedAt))
    ? new Date(body.receivedAt).toISOString()
    : new Date().toISOString();
const reading = {
    deviceName: body.deviceName || previous.deviceName || "soil-node-01",
    devEui: body.devEui || previous.devEui || "70B3D57ED0000001",
    tempC: Math.round(tempC * 100) / 100,
    humidityPct: Math.round(humidityPct * 10) / 10,
    batteryPct: Math.round(batteryPct),
    counter: Number.isFinite(Number(body.counter)) ? Number(body.counter) : Number(previous.counter || 0) + 1,
    rssi: Number.isFinite(Number(body.rssi)) ? Number(body.rssi) : (previous.rssi != null ? previous.rssi : -48),
    snr: Number.isFinite(Number(body.snr)) ? Number(body.snr) : (previous.snr != null ? previous.snr : 9.5),
    sf: Number.isFinite(Number(body.sf)) ? Number(body.sf) : (previous.sf != null ? previous.sf : 7),
    frequencyHz: Number.isFinite(Number(body.frequencyHz)) ? Number(body.frequencyHz) : (previous.frequencyHz != null ? previous.frequencyHz : 868100000),
    fPort: Number.isFinite(Number(body.fPort)) ? Number(body.fPort) : (previous.fPort != null ? previous.fPort : 2),
    receivedAt: receivedAt,
    alarm: Boolean(body.alarm) || tempC >= 28
};
flow.set("latest", reading);
msg.payload = reading;
return msg;
""".strip()

LATEST = r"""
const latest = flow.get("latest");
if (!latest) {
    msg.statusCode = 404;
    msg.payload = { error: "No reading yet" };
    return msg;
}
msg.statusCode = 200;
msg.payload = latest;
return msg;
""".strip()


def node(identity, ntype, **fields):
    fields["id"] = identity
    fields["type"] = ntype
    return fields


flow = [
    node("tab-desk-ws", "tab", label="MQTT to desk", disabled=False, info=(
        "MQTT uplink in, WebSocket out to the separate dashboard. "
        "The page lives in the dashboard folder and is not served by this flow."
    )),
    node("broker-local", "mqtt-broker",
         name="Local Mosquitto", broker="127.0.0.1", port=1883, tls="",
         clientid="", autoConnect=True, usetls=False, protocolVersion=4,
         keepalive=60, cleansession=True, autoUnsubscribe=True,
         birthTopic="", birthQos="0", birthRetain="false", birthPayload="", birthMsg={},
         closeTopic="", closeQos="0", closeRetain="false", closePayload="", closeMsg={},
         willTopic="", willQos="0", willRetain="false", willPayload="", willMsg={},
         userProps="", sessionExpiry=""),
    node("ws-listen", "websocket-listener", path="/ws/readings", wholemsg="false"),
    node("note-path", "comment", z="tab-desk-ws", name="MQTT in, WebSocket out",
         info=(
             "Subscribe: v3/lab-app@ttn/devices/soil-node-01/up. "
             "This broker is 127.0.0.1:1883 for a local Mosquitto. "
             "For The Things Stack, change the broker to eu1.cloud.thethings.network, "
             "port 8883, TLS on. Username lab-app@ttn. Put the API key in the broker credential, not in the flow. "
             "The dashboard is a separate page. It listens on ws://127.0.0.1:1880/ws/readings."
         ),
         x=240, y=40, wires=[]),
    node("mqtt-in", "mqtt in", z="tab-desk-ws", name="TTN uplink",
         topic="v3/lab-app@ttn/devices/soil-node-01/up", qos="0", datatype="auto-detect",
         broker="broker-local", nl=False, rap=True, rh=0, inputs=0,
         x=190, y=140, wires=[["fn-reading"]]),
    node("ws-in", "websocket in", z="tab-desk-ws", name="Dashboard hello",
         server="ws-listen", client="", x=200, y=220, wires=[["fn-reading"]]),
    node("fn-reading", "function", z="tab-desk-ws", name="Flatten uplink",
         func=READING, outputs=1, timeout=0, noerr=0, initialize="", finalize="", libs=[],
         x=460, y=180, wires=[["json-out", "debug-reading"]]),
    node("json-out", "json", z="tab-desk-ws", name="", property="payload", action="", pretty=False,
         x=680, y=140, wires=[["ws-out"]]),
    node("ws-out", "websocket out", z="tab-desk-ws", name="Broadcast /ws/readings",
         server="ws-listen", client="", x=900, y=140, wires=[]),
    node("debug-reading", "debug", z="tab-desk-ws", name="reading",
         active=True, tosidebar=True, console=False, tostatus=False,
         complete="payload", targetType="msg", statusVal="", statusType="auto",
         x=680, y=220, wires=[]),
    node("get-latest", "http in", z="tab-desk-ws", name="GET /api/latest",
         url="/api/latest", method="get", upload=False, swaggerDoc="",
         x=180, y=320, wires=[["fn-latest"]]),
    node("fn-latest", "function", z="tab-desk-ws", name="Latest reading",
         func=LATEST, outputs=1, timeout=0, noerr=0, initialize="", finalize="", libs=[],
         x=430, y=320, wires=[["http-latest-out"]]),
    node("http-latest-out", "http response", z="tab-desk-ws", name="Latest JSON",
         statusCode="", headers={}, x=660, y=320, wires=[]),
]

(ROOT / "flows.json").write_text(json.dumps(flow, indent=2), encoding="utf-8")
print("nodes", len(flow))
