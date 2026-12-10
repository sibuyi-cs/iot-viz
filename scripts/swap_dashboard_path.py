"""Swap the poll /desk teaching path for MQTT in and WebSocket out."""
import docx

PATH = r"C:\Users\student\Desktop\IoT-viz\Short Learning Programme.docx"

SWAPS = {
    "Node-RED is a flow-based programming tool built on Node.js. It is widely used for IoT glue logic: receive messages, transform them, route them, and expose simple HTTP/WebSocket dashboards.":
    "Node-RED is a flow-based programming tool built on Node.js. It is widely used for IoT glue logic: receive MQTT uplinks, transform them, and push each reading to a separate dashboard over a WebSocket.",
    "global.set('latest', payload) for the HTML poll API.":
    "Keep the latest flattened reading in flow context, then send it to the separate dashboard on the WebSocket.",
    "For the core programme, latest-value store + HTTP endpoint is enough.":
    "For the core programme, Node-RED receives the uplink on MQTT and sends that reading to the separate dashboard over a WebSocket.",
    "Expose data for Module 11:":
    "Send each reading to the separate dashboard:",
    "HTTP in GET /api/latest → read global latest → HTTP response (JSON).":
    "WebSocket out on /ws/readings broadcasts the flattened JSON to every open dashboard.",
    "Optional WebSocket out for push updates.":
    "The dashboard is separate HTML, CSS and JavaScript. Node-RED does not serve the page.",
    "Keep CORS in mind if the HTML is opened from another origin; simplest teaching path is to serve HTML from Node-RED ( GET /desk ) so same host/port is used.":
    "Open the dashboard from its own server, for example http://127.0.0.1:8090/desk.html. The page connects to ws://127.0.0.1:1880/ws/readings. Do not open the file with file://.",
    "Debug shows a flat reading object; /api/latest returns JSON; alarms flip when thresholds are crossed.":
    "Debug shows a flat reading object; the WebSocket delivers that JSON to the dashboard; the alarm is on when temperature is at or above 28°C.",
    "fetch for HTTP APIs.":
    "A WebSocket client that receives readings pushed by Node-RED.",
    "setInterval to poll every 2 seconds.":
    "A WebSocket onmessage handler that updates the page when a reading arrives.",
    "fetch('/api/latest')":
    "new WebSocket('ws://127.0.0.1:1880/ws/readings')",
    "Handle errors (API down) and empty state ( waiting: true ).":
    "Show a visible error if the socket closes, and show waiting until the first reading arrives.",
    "Same data contract as Node-RED ( /api/latest ).":
    "Same fields Node-RED sends on the WebSocket: deviceName, tempC, humidityPct, batteryPct, counter, rssi, snr, sf, frequencyHz, fPort, receivedAt and alarm.",
    "Or Node-RED Dashboard chart nodes as an alternative track. Avoid heavy chart CDNs if offline labs are expected.":
    "Draw the axes on the canvas: temperature in °C on the y-axis and time on the x-axis. Avoid heavy chart CDNs if offline labs are expected.",
    "Polling every 1–3 seconds is fine for class size. WebSockets are optional enrichment. Always handle fetch failures with a visible error string.":
    "Node-RED pushes each MQTT reading over the WebSocket. The page does not poll. If the socket closes, show the error and reconnect. A packet older than 3 minutes is stale even if the number looks fine.",
    "Node-RED serves GET /desk as HTML (Template node).":
    "Keep the dashboard in its own folder (desk.html, desk.css and desk.js). Node-RED does not serve it.",
    "Page calls GET /api/latest on the same host.":
    "Node-RED subscribes to v3/lab-app@ttn/devices/soil-node-01/up, flattens uplink_message.decoded_payload, and sends the reading on /ws/readings.",
    "Deploy flow; open http://<host>:1880/desk .":
    "Open the separate page, for example http://127.0.0.1:8090/desk.html. It connects to ws://127.0.0.1:1880/ws/readings.",
    "Alternative: open HTML as a file and fight CORS — avoid this in class.":
    "For The Things Stack, set the MQTT broker to eu1.cloud.thethings.network, port 8883, TLS on. Username lab-app@ttn. Keep the API key in the broker credential, not in the flow or the page.",
    "HTTP GET — simple request/response; easy to debug.":
    "WebSocket — the dashboard path. Node-RED pushes each reading as JSON text.",
    "WebSocket — push updates; more moving parts. Document API examples in the learner handout.":
    "GET /api/latest — optional check of the last stored reading. The dashboard does not poll it.",
    "/desk shows live TTN-sourced values, indicates stale data after the node stops, and shows an alarm when thresholds fire.":
    "The separate dashboard shows live TTN-sourced values over the WebSocket, indicates stale data after the node stops, and shows an alarm when the temperature is at or above 28°C.",
    "Serve and poll on the same origin. Compare numbers: OLED ≈ TTN decoded ≈ Node-RED ≈ HTML. If they disagree, find the first layer that diverges.":
    "The dashboard stays a separate page and receives readings on the WebSocket. Compare numbers: OLED ≈ TTN decoded ≈ Node-RED ≈ HTML. If they disagree, find the first layer that diverges.",
    "HTML/CSS/JS source (or Node-RED template).":
    "Separate HTML, CSS and JavaScript for the dashboard (not a Node-RED template).",
    "Evidence: MQTT connected; decode/normalise function; /api/latest or equivalent; readable flow design.":
    "Evidence: MQTT connected; decode/normalise function; WebSocket /ws/readings carrying the reading; readable flow design.",
    "Task: Flatten payload; validate; expose /api/latest ; optional alarm.":
    "Task: Flatten the uplink; validate; push the reading on /ws/readings; alarm at or above 28°C.",
    "Task: Build /desk page with live values, stale and alarm states.":
    "Task: Build the separate dashboard page with live WebSocket values, stale and alarm states.",
    "Focus: Node-RED, MQTT, JSON normalisation, API for the dashboard.":
    "Focus: Node-RED, MQTT, JSON normalisation, WebSocket feed to the separate dashboard.",
}

doc = docx.Document(PATH)
found = {old: 0 for old in SWAPS}
for paragraph in doc.paragraphs:
    text = paragraph.text
    if text in SWAPS:
        paragraph.text = SWAPS[text]
        found[text] += 1

missing = [old for old, count in found.items() if count == 0]
print("REPLACED", sum(found.values()))
print("MISSING", len(missing))
for old in missing:
    print("MISS:", old[:120])
doc.save(PATH)
