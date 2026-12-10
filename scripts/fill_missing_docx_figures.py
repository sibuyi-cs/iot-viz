"""Draw the figures still marked '(Insert image here)' in IoT.docx and insert them."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt, RGBColor
from docx.text.paragraph import Paragraph
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "docx-figures"
DOC = Path(r"E:\CS SIBUYI\IoT.docx")
BACKUP = Path(r"E:\CS SIBUYI\IoT-before-missing-figures.docx")

W, H = 1600, 900
INK = (17, 24, 39)
MUTED = (75, 85, 99)
TEAL = (15, 118, 110)
TEAL_S = (204, 251, 241)
WHITE = (255, 255, 255)
LINE = (203, 213, 225)
AMBER = (180, 83, 9)
AMBER_S = (254, 243, 199)
RED = (190, 18, 60)
RED_S = (255, 228, 230)
BLUE = (3, 105, 161)
SKY = (224, 242, 254)
SLATE = (51, 65, 85)
BG = (247, 245, 240)
NAVY = (15, 23, 42)

W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
MC_NS = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
FIG_RE = re.compile(r"\[(Figure [^\]]+)\]\(Insert image here\)")


def font(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(rf"C:\Windows\Fonts\{name}", size)


def mono(size, bold=False):
    name = "consolab.ttf" if bold else "consola.ttf"
    return ImageFont.truetype(rf"C:\Windows\Fonts\{name}", size)


def canvas(title):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((40, 28), title, font=font(30, True), fill=INK)
    return im, d


def save(im, key):
    OUT.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^A-Za-z0-9]+", "-", key.split("—")[0]).strip("-").lower()
    path = OUT / f"{slug}.png"
    im.save(path, "PNG")
    return path


def box(d, xy, fill, outline, r=14, w=2):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=w)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def bullets(d, items, x, y, max_w, size=22, color=INK, gap=10):
    f = font(size)
    for item in items:
        lines = wrap(d, item, f, max_w - 28)
        d.ellipse((x, y + 8, x + 10, y + 18), fill=TEAL)
        for i, line in enumerate(lines):
            d.text((x + 22, y + i * (size + 6)), line, font=f, fill=color)
        y += len(lines) * (size + 6) + gap
    return y


def table(d, headers, rows, x, y, col_w, row_h=46, header_fill=TEAL):
    f_h, f = font(18, True), font(18)
    for c, h in enumerate(headers):
        box(d, (x + c * col_w, y, x + (c + 1) * col_w - 6, y + row_h), header_fill, header_fill, r=8)
        d.text((x + c * col_w + 12, y + 10), h, font=f_h, fill=WHITE)
    for r, row in enumerate(rows):
        yy = y + (r + 1) * (row_h + 4)
        fill = WHITE if r % 2 == 0 else (240, 253, 250)
        for c, cell in enumerate(row):
            box(d, (x + c * col_w, yy, x + (c + 1) * col_w - 6, yy + row_h), fill, LINE, r=8, w=1)
            d.text((x + c * col_w + 12, yy + 11), str(cell), font=f, fill=INK)
    return y + (len(rows) + 1) * (row_h + 4)


def nodes(d, labels, y=430, colors=None):
    n = len(labels)
    gap = 36
    width = (1480 - gap * (n - 1)) / n
    x = 60
    colors = colors or [TEAL] * n
    for i, label in enumerate(labels):
        fill = [TEAL_S, SKY, (226, 232, 240), AMBER_S, (237, 233, 254), RED_S][i % 6]
        outline = colors[i % len(colors)]
        box(d, (x, y, x + width, y + 120), fill, outline, r=16)
        lines = label.split("\n")
        f = font(20, True)
        total = len(lines) * 26
        yy = y + (120 - total) / 2
        for line in lines:
            tw = d.textlength(line, font=f)
            d.text((x + (width - tw) / 2, yy), line, font=f, fill=INK)
            yy += 26
        if i < n - 1:
            d.line((x + width, y + 60, x + width + gap, y + 60), fill=TEAL, width=4)
            d.polygon(
                [(x + width + gap - 2, y + 60), (x + width + gap - 14, y + 52), (x + width + gap - 14, y + 68)],
                fill=TEAL,
            )
        x += width + gap


def oled(d, lines, x=180, y=220, w=520, h=300):
    box(d, (x, y, x + w, y + h), NAVY, (56, 189, 248), r=18, w=3)
    f = mono(32, True)
    for i, line in enumerate(lines):
        d.text((x + 28, y + 36 + i * 46), line, font=f, fill=(224, 242, 254))


def browser_chrome(d, url, x, y, w, h):
    box(d, (x, y, x + w, y + h), WHITE, LINE, r=16, w=2)
    d.rectangle((x, y, x + w, y + 48), fill=(241, 245, 249))
    d.rounded_rectangle((x + 16, y + 10, x + w - 16, y + 38), radius=8, fill=WHITE, outline=LINE)
    d.text((x + 28, y + 14), url, font=mono(16), fill=MUTED)
    return x + 16, y + 64, w - 32, h - 80


def code_block(d, lines, x, y, w, h):
    box(d, (x, y, x + w, y + h), (15, 23, 42), NAVY, r=12)
    f = mono(20)
    for i, line in enumerate(lines):
        d.text((x + 18, y + 16 + i * 28), line, font=f, fill=(226, 232, 240))


def dashboard(d, state="fresh", x=80, y=140, w=1440, h=700, phone=False):
    url = "http://lab.local/desk"
    ix, iy, iw, ih = browser_chrome(d, url, x, y, w, h)
    d.text((ix, iy), "Soil node 01", font=font(26, True), fill=INK)
    badges = {
        "waiting": ("WAITING", SLATE, (226, 232, 240)),
        "fresh": ("FRESH", TEAL, TEAL_S),
        "stale": ("STALE", AMBER, AMBER_S),
        "alarm": ("ALARM", RED, RED_S),
    }
    label, fg, bgc = badges[state]
    box(d, (ix + iw - 160, iy, ix + iw, iy + 36), bgc, fg, r=10)
    tw = d.textlength(label, font=font(16, True))
    d.text((ix + iw - 80 - tw / 2, iy + 6), label, font=font(16, True), fill=fg)
    tiles = [
        ("Temperature", "31.4 °C" if state == "alarm" else "23.6 °C"),
        ("Humidity", "55.2 %"),
        ("Battery", "87 %"),
        ("Counter", "12"),
    ]
    twid = (iw - 30) / 4
    for i, (k, v) in enumerate(tiles):
        tx = ix + i * (twid + 10)
        box(d, (tx, iy + 56, tx + twid, iy + 170), WHITE, LINE, r=12, w=1)
        d.text((tx + 14, iy + 70), k, font=font(16), fill=MUTED)
        d.text((tx + 14, iy + 104), v, font=font(28, True), fill=RED if state == "alarm" and i == 0 else INK)
    meta = "RSSI −48 dBm    SNR 9.5 dB    SF7    EU868    fPort 2    age 8 s"
    if state == "stale":
        meta = "Last seen 48 min ago — do not treat this temperature as current"
    if state == "waiting":
        meta = "No uplink yet"
    d.text((ix, iy + 190), meta, font=font(18), fill=AMBER if state == "stale" else MUTED)
    # sparkline
    pts = [(ix + i * 28, iy + 300 - (i % 5) * 12) for i in range(18)]
    if len(pts) > 1:
        d.line(pts, fill=TEAL, width=3)


def build_all():
    paths = {}

    def add(title, im):
        paths[title] = save(im, title)

    # 3.3 reuse the existing bench diagram if present
    existing = ROOT / "assets" / "figure-3-3-classroom-bench-layout.png"
    title = "Figure 3.3 — Classroom bench layout: gateway, antenna, Ethernet to switch"
    if existing.exists():
        paths[title] = existing
    else:
        im, d = canvas(title)
        nodes(d, ["Gateway\n+ antenna", "Correct PSU", "Ethernet\nswitch", "LoRa32\na few metres away"])
        bullets(d, ["Fit the antenna before power.", "Do not join-test with the node centimetres from the gateway."], 80, 620, 1400)
        add(title, im)

    im, d = canvas("Figure 6.8 — Calibration table worksheet photo")
    table(
        d,
        ["Reference °C", "Raw reading", "Error", "Notes"],
        [
            ["20.0", "20.4", "+0.4", "Shade, not in sun"],
            ["23.5", "24.1", "+0.6", "Board heat nearby"],
            ["25.0", "24.7", "−0.3", "After 2 min settle"],
            ["Scale", "decidegrees", "×100", "23.56 °C → 2356"],
        ],
        80, 140, 360,
    )
    d.text((80, 480), "Average several samples. Median-filter spikes. Store the offset you will apply before packing.", font=font(22), fill=MUTED)
    add("Figure 6.8 — Calibration table worksheet photo", im)

    im, d = canvas("Figure 6.9 — Payload packing diagram (bytes labelled)")
    d.text((80, 120), "uint8_t payload[7]   ·   fPort 2   ·   big-endian   ·   same numbers as the OLED", font=font(22), fill=MUTED)
    fields = [
        ("0–1", "temp", "int16 ×100", "09 34", "23.56 °C"),
        ("2–3", "humidity", "uint16 ×10", "02 28", "55.2 %"),
        ("4", "battery", "uint8 %", "57", "87 %"),
        ("5–6", "counter", "uint16", "00 0C", "12"),
    ]
    x = 70
    for idx, name, typ, hx, meaning in fields:
        box(d, (x, 220, x + 350, 520), WHITE, TEAL, r=16)
        d.text((x + 20, 250), f"bytes {idx}", font=font(18), fill=TEAL)
        d.text((x + 20, 300), name, font=font(32, True), fill=INK)
        d.text((x + 20, 360), typ, font=font(20), fill=MUTED)
        d.text((x + 20, 420), hx, font=mono(28, True), fill=NAVY)
        d.text((x + 20, 470), meaning, font=font(20), fill=INK)
        x += 375
    d.text((80, 580), "Example frame:  09 34 02 28 57 00 0C", font=mono(26, True), fill=INK)
    d.text((80, 640), "Decoder must use the same scale and endianness. Port 0 is reserved for MAC commands.", font=font(22), fill=MUTED)
    add("Figure 6.9 — Payload packing diagram (bytes labelled)", im)

    im, d = canvas("Figure 7.1 — Firmware flowchart: setup → join → uplink loop")
    nodes(d, ["ttn.begin\npins + OLED", "ttn.join\nOTAA", "read\nsensors", "pack\n7 bytes", "sendBytes\nfPort 2", "wait\nminutes"], y=280)
    d.text((80, 480), "TTN_esp32: uplink only after ttn.isJoined(). On failure show “join fail”, wait, and try again. Do not spin at SF12.", font=font(22), fill=MUTED)
    add("Figure 7.1 — Firmware flowchart: setup → join → uplink loop", im)

    im, d = canvas("Figure 7.2 — Library Manager showing TTN_esp32 installed")
    box(d, (80, 140, 1520, 780), WHITE, LINE, r=12)
    d.rectangle((80, 140, 1520, 200), fill=(30, 41, 59))
    d.text((110, 155), "Arduino IDE  ·  Library Manager", font=font(22, True), fill=WHITE)
    d.text((110, 220), "Search: Adafruit SSD1306", font=font(22), fill=INK)
    box(d, (110, 270, 1480, 390), TEAL_S, TEAL)
    d.text((140, 290), "TTN_esp32", font=font(24, True), fill=INK)
    d.text((140, 330), "Installed  ·  OTAA join and uplinks", font=font(18), fill=MUTED)
    box(d, (110, 410, 1480, 530), WHITE, TEAL, w=1)
    d.text((140, 430), "Adafruit SSD1306", font=font(24, True), fill=INK)
    d.text((140, 470), "Installed  ·  with Adafruit GFX. Wire.h is in the ESP32 core.", font=font(18), fill=MUTED)
    box(d, (110, 550, 1480, 660), WHITE, LINE, w=1)
    d.text((140, 575), "Adafruit GFX Library", font=font(24, True), fill=INK)
    d.text((140, 615), "Installed  ·  required by Adafruit_SSD1306", font=font(18), fill=MUTED)
    add("Figure 7.2 — Library Manager showing TTN_esp32 installed", im)

    im, d = canvas("Figure 7.3 — config.h excerpt with redacted keys")
    code_block(d, [
        "#include <TTN_esp32.h>",
        "TTN_esp32 ttn;",
        "// appEui is the JoinEUI. Never commit a real AppKey.",
        "const char *devEui = \"70B3D57ED0000001\";",
        "const char *appEui = \"0000000000000000\";",
        "const char *appKey = \"••••••••••••••••••••••••••••••••\";",
        "// ttn.begin();",
        "// ttn.join(devEui, appEui, appKey);",
        "// if (ttn.isJoined()) ttn.sendBytes(payload, 7, 2);",
    ], 80, 150, 1440, 560)
    add("Figure 7.3 — config.h excerpt with redacted keys", im)

    im, d = canvas("Figure 7.4 — OLED showing joining then joined")
    oled(d, ["LoRaWAN", "Joining...", "EU868 OTAA"], 120, 220)
    oled(d, ["Joined", "DevAddr", "260Bxxxx"], 860, 220)
    d.text((120, 560), "TTN_esp32: show joining, joined, or join fail. Uplink only after ttn.isJoined(). Antenna on, same frequency plan as the gateway.", font=font(22), fill=MUTED)
    add("Figure 7.4 — OLED showing joining then joined", im)

    im, d = canvas("Figure 7.5 — TTN Live Data join accept")
    rows = [
        ["12:01:02", "Accept join-request", "soil-node-01", "success"],
        ["12:01:03", "Join accept", "downlink scheduled", "RX1"],
        ["12:01:08", "Forward uplink", "fPort 2", "7 bytes"],
    ]
    table(d, ["Time", "Event", "Device", "Detail"], rows, 80, 160, 360, 64)
    d.text((80, 520), "Gateway must already be connected. DevEUI and JoinEUI are identities. AppKey stays off the slide.", font=font(22), fill=MUTED)
    add("Figure 7.5 — TTN Live Data join accept", im)

    im, d = canvas("Figure 7.6 — OLED showing tx counter and temperature")
    oled(d, ["tx 12", "23.6 C", "55.2 %  87%"], 500, 240, 600, 320)
    add("Figure 7.6 — OLED showing tx counter and temperature", im)

    im, d = canvas("Figure 7.7 — Hex dump of uplink payload next to decoded fields")
    code_block(d, ["frm_payload", "09 34 02 28 57 00 0C", "f_port: 2", "f_cnt: 12"], 80, 180, 680, 420)
    box(d, (820, 180, 1520, 600), WHITE, TEAL, r=16)
    d.text((860, 220), "decoded_payload", font=font(22, True), fill=TEAL)
    for i, line in enumerate(["tempC: 23.56", "humidityPct: 55.2", "batteryPct: 87", "counter: 12"]):
        d.text((860, 290 + i * 56), line, font=mono(28), fill=INK)
    add("Figure 7.7 — Hex dump of uplink payload next to decoded fields", im)

    im, d = canvas("Figure 7.8 — Airtime / interval worksheet")
    table(
        d,
        ["SF", "Relative airtime", "Lab interval", "Why"],
        [
            ["SF7", "1×", "3–10 min", "Default when the link is good"],
            ["SF9", "~3×", "longer", "Only if range needs it"],
            ["SF12", "~18×", "rare", "Jams the gateway if looped"],
        ],
        80, 160, 360, 70,
    )
    d.text((80, 520), "Publish a maximum lab rate. Confirmed uplinks and frequent downlinks cost airtime. Class A is the default.", font=font(22), fill=MUTED)
    add("Figure 7.8 — Airtime / interval worksheet", im)

    im, d = canvas("Figure 7.9 — TTN uplink with RSSI and SNR")
    table(
        d,
        ["Field", "Value"],
        [["f_port", "2"], ["frm_payload", "09 34 02 28 57 00 0C"], ["rssi", "−48 dBm"], ["snr", "9.5 dB"], ["data_rate", "SF7BW125"]],
        80, 160, 700, 64,
    )
    add("Figure 7.9 — TTN uplink with RSSI and SNR", im)

    im, d = canvas("Figure 7.10 — Troubleshooting decision tree poster")
    steps = [
        ("No join?", "Antenna on? Region matches gateway and TTN? Keys match? Gateway connected?"),
        ("Join, no uplink?", "fPort not 0. Interval not too fast. Serial return code OK."),
        ("Uplink, no JSON?", "Payload formatter uses the same 7-byte layout."),
        ("JSON, no dashboard?", "MQTT topic, API key, and Node-RED connected status."),
    ]
    y = 130
    for q, a in steps:
        box(d, (80, y, 1520, y + 140), WHITE, TEAL, r=14)
        d.text((110, y + 24), q, font=font(26, True), fill=TEAL)
        d.text((110, y + 72), a, font=font(22), fill=INK)
        y += 160
    add("Figure 7.10 — Troubleshooting decision tree poster", im)

    im, d = canvas("Figure 8.1 — Node-RED editor overview")
    box(d, (60, 130, 1100, 800), WHITE, LINE, r=12)
    d.rectangle((60, 130, 1100, 190), fill=(127, 29, 29))
    d.text((90, 145), "Node-RED", font=font(24, True), fill=WHITE)
    d.text((90, 230), "Palette: inject, function, debug, mqtt, switch, http, template", font=font(20), fill=MUTED)
    nodes(d, ["inject", "function", "debug"], y=420, colors=[TEAL, BLUE, AMBER])
    box(d, (1140, 130, 1560, 800), (30, 41, 59), NAVY, r=12)
    d.text((1170, 160), "Debug", font=font(22, True), fill=WHITE)
    d.text((1170, 220), "{ payload: 23.6 }", font=mono(18), fill=(167, 243, 208))
    add("Figure 8.1 — Node-RED editor overview", im)

    im, d = canvas("Figure 8.2 — Simple three-node flow diagram")
    nodes(d, ["inject\ntimestamp", "function\nbuild reading", "debug\nmsg.payload"], y=360)
    add("Figure 8.2 — Simple three-node flow diagram", im)

    im, d = canvas("Figure 8.3 — Terminal showing Node-RED starting")
    code_block(d, [
        "$ node-red",
        "Welcome to Node-RED",
        "Flows file : /home/lab/.node-red/flows.json",
        "Server now running at http://127.0.0.1:1880/",
        "Started flows",
    ], 80, 180, 1440, 480)
    add("Figure 8.3 — Terminal showing Node-RED starting", im)

    im, d = canvas("Figure 8.4 — Debug sidebar showing a message object")
    code_block(d, [
        "soil-node-01",
        "msg.payload",
        "{",
        "  tempC: 23.56,",
        "  humidityPct: 55.2,",
        "  batteryPct: 87,",
        "  counter: 12",
        "}",
    ], 360, 160, 880, 560)
    add("Figure 8.4 — Debug sidebar showing a message object", im)

    im, d = canvas("Figure 8.5 — Inject → Function → Debug flow")
    nodes(d, ["inject", "function", "debug"], y=360, colors=[TEAL, BLUE, AMBER])
    add("Figure 8.5 — Inject → Function → Debug flow", im)

    sample = [
        "{",
        '  "deviceName": "soil-node-01",',
        '  "tempC": 23.56,',
        '  "humidityPct": 55.2,',
        '  "batteryPct": 87,',
        '  "counter": 12,',
        '  "rssi": -48,',
        '  "snr": 9.5,',
        '  "alarm": false',
        "}",
    ]
    im, d = canvas("Figure 8.6 — Example TTN-like JSON in a Debug view")
    code_block(d, sample, 360, 140, 880, 640)
    add("Figure 8.6 — Example TTN-like JSON in a Debug view", im)

    im, d = canvas("Figure 8.7 — Simulated sensor processing flow")
    nodes(d, ["inject\nsim reading", "function\nscale + alarm", "debug"], y=360)
    d.text((80, 560), "Set alarm if temperature ≥ threshold. Confirm the object before attaching MQTT.", font=font(22), fill=MUTED)
    add("Figure 8.7 — Simulated sensor processing flow", im)

    im, d = canvas("Figure 8.8 — MQTT broker configuration dialog")
    box(d, (200, 150, 1400, 760), WHITE, LINE, r=16)
    d.text((240, 190), "mqtt broker", font=font(28, True), fill=INK)
    for i, (k, v) in enumerate([
        ("Server", "eu1.cloud.thethings.network"),
        ("Port", "8883"),
        ("TLS", "enabled"),
        ("Username", "lab-app@ttn"),
        ("Password", "NNSXS.• • • •  (API key, not the AppKey)"),
    ]):
        d.text((240, 270 + i * 70), k, font=font(20), fill=MUTED)
        d.text((520, 270 + i * 70), v, font=mono(22), fill=INK)
    add("Figure 8.8 — MQTT broker configuration dialog", im)

    im, d = canvas("Figure 8.9 — MQTT in and MQTT out nodes on a flow")
    nodes(d, ["mqtt in\nuplink", "function\nflatten", "debug", "mqtt out\nstatus"], y=360)
    add("Figure 8.9 — MQTT in and MQTT out nodes on a flow", im)

    im, d = canvas("Figure 8.10 — TTN MQTT integration / API key screen")
    box(d, (120, 160, 1480, 700), WHITE, LINE, r=16)
    d.text((160, 200), "MQTT integration  ·  The Things Stack", font=font(28, True), fill=INK)
    d.text((160, 280), "Public address   eu1.cloud.thethings.network:8883", font=font(22), fill=INK)
    d.text((160, 350), "Username         lab-app@ttn", font=font(22), fill=INK)
    d.text((160, 420), "API key          NNSXS.REDACTED", font=font(22), fill=RED)
    d.text((160, 520), "Create a key with the rights this flow needs. Do not paste it into a shared screenshot.", font=font(22), fill=MUTED)
    add("Figure 8.10 — TTN MQTT integration / API key screen", im)

    im, d = canvas("Figure 8.11 — First live TTN uplink in Node-RED Debug")
    code_block(d, ["uplink_message.decoded_payload", "tempC: 23.56", "humidityPct: 55.2"] + sample[1:], 300, 140, 1000, 640)
    add("Figure 8.11 — First live TTN uplink in Node-RED Debug", im)

    im, d = canvas("Figure 9.1 — MQTT in node topic configuration for TTN")
    box(d, (160, 180, 1440, 680), WHITE, LINE, r=16)
    d.text((200, 220), "mqtt in", font=font(28, True), fill=INK)
    d.text((200, 310), "Topic", font=font(20), fill=MUTED)
    d.text((200, 350), "v3/lab-app@ttn/devices/soil-node-01/up", font=mono(24), fill=NAVY)
    d.text((200, 450), "Start with one device topic. Widen with + only after the path is stable.", font=font(22), fill=MUTED)
    d.text((200, 520), "Confirm the topic against the current TTN MQTT documentation for your cluster.", font=font(22), fill=MUTED)
    add("Figure 9.1 — MQTT in node topic configuration for TTN", im)

    im, d = canvas("Figure 9.2 — Successful MQTT connected status in Node-RED")
    box(d, (200, 250, 1400, 520), TEAL_S, TEAL, r=18)
    d.text((250, 310), "connected", font=font(48, True), fill=TEAL)
    d.text((250, 390), "eu1.cloud.thethings.network:8883", font=font(24), fill=INK)
    add("Figure 9.2 — Successful MQTT connected status in Node-RED", im)

    im, d = canvas("Figure 9.3 — Function node mapping TTN JSON to flat fields")
    code_block(d, [
        "const up = msg.payload.uplink_message;",
        "const d = up.decoded_payload;",
        "const rx = up.rx_metadata[0] || {};",
        "msg.payload = {",
        "  deviceName: msg.payload.end_device_ids.device_id,",
        "  tempC: d.tempC, humidityPct: d.humidityPct,",
        "  batteryPct: d.batteryPct, counter: d.counter,",
        "  rssi: rx.rssi, snr: rx.snr,",
        "  receivedAt: up.received_at, alarm: false",
        "};",
        "return msg;",
    ], 80, 140, 1440, 680)
    add("Figure 9.3 — Function node mapping TTN JSON to flat fields", im)

    im, d = canvas("Figure 9.4 — Switch node splitting valid vs invalid readings")
    nodes(d, ["function\nflat object", "switch\nnumber?", "valid", "invalid\ndebug"], y=340)
    add("Figure 9.4 — Switch node splitting valid vs invalid readings", im)

    im, d = canvas("Figure 9.5 — Flow showing filter then process stages")
    nodes(d, ["mqtt in", "filter\nvalid", "process\nalarm", "Supabase\ninsert"], y=360)
    add("Figure 9.5 — Flow showing filter then process stages", im)

    im, d = canvas("Figure 9.6 — Supabase table showing the latest reading")
    d.text((80, 120), "POST  https://PROJECT.supabase.co/rest/v1/readings", font=mono(22), fill=INK)
    d.text((80, 160), "apikey and Authorization live in a Node-RED credential, not in the flow.", font=font(20), fill=MUTED)
    table(
        d,
        ["device_name", "temp_c", "humidity", "battery", "alarm", "received_at"],
        [["soil-node-01", "23.56", "55.2", "87", "false", "12:00:00Z"]],
        50, 240, 245, 70,
    )
    d.text((80, 460), "Table readings. Enable row level security. The service-role key stays on the Node-RED machine.", font=font(22), fill=MUTED)
    add("Figure 9.6 — Supabase table showing the latest reading", im)

    im, d = canvas("Figure 9.7 — Alert branch of the flow")
    nodes(d, ["reading", "switch\ntempC ≥ 28", "alarm true", "debug"], y=340, colors=[TEAL, AMBER, RED, SLATE])
    d.text((80, 540), "Keep the threshold in Node-RED or a config node, not only in the HTML page.", font=font(22), fill=MUTED)
    add("Figure 9.7 — Alert branch of the flow", im)

    im, d = canvas("Figure 9.8 — Clean labelled production-like flow")
    nodes(d, ["TTN uplink", "Flatten", "Validate", "Alarm", "Supabase\ninsert", "GET /api/latest"], y=300)
    d.text((80, 500), "Name every node. A stranger should see the path without opening each one.", font=font(22), fill=MUTED)
    add("Figure 9.8 — Clean labelled production-like flow", im)

    im, d = canvas("Figure 9.9 — HTTP in /api/latest flow")
    nodes(d, ["http in\nGET /api/latest", "Supabase\nnewest row", "http response\nJSON"], y=360)
    add("Figure 9.9 — HTTP in /api/latest flow", im)

    im, d = canvas("Figure 10.1 — Browser showing a simple lab page")
    ix, iy, iw, ih = browser_chrome(d, "http://127.0.0.1:1880/lab", 160, 150, 1280, 640)
    d.text((ix + 20, iy + 20), "IoT lab", font=font(36, True), fill=INK)
    d.text((ix + 20, iy + 80), "Temperature and humidity will appear here.", font=font(22), fill=MUTED)
    add("Figure 10.1 — Browser showing a simple lab page", im)

    im, d = canvas("Figure 10.2 — HTML source next to rendered page")
    code_block(d, ["<h1>IoT lab</h1>", "<p id=\"temp\">23.6 °C</p>", "<p id=\"humid\">55.2 %</p>"], 60, 150, 720, 560)
    ix, iy, iw, ih = browser_chrome(d, "rendered", 840, 150, 700, 560)
    d.text((ix + 20, iy + 30), "IoT lab", font=font(32, True), fill=INK)
    d.text((ix + 20, iy + 100), "23.6 °C", font=font(28), fill=INK)
    d.text((ix + 20, iy + 160), "55.2 %", font=font(28), fill=INK)
    add("Figure 10.2 — HTML source next to rendered page", im)

    im, d = canvas("Figure 10.3 — Annotated HTML skeleton")
    code_block(d, [
        "<!DOCTYPE html>",
        "<html>",
        "  <head><title>Desk</title></head>",
        "  <body>",
        "    <header>Soil node</header>",
        "    <main id=\"tiles\"></main>",
        "    <table id=\"radio\"></table>",
        "    <script src=\"desk.js\"></script>",
        "  </body>",
        "</html>",
    ], 80, 140, 1440, 680)
    add("Figure 10.3 — Annotated HTML skeleton", im)

    im, d = canvas("Figure 10.4 — Static dashboard layout with table")
    dashboard(d, "fresh")
    add("Figure 10.4 — Static dashboard layout with table", im)

    im, d = canvas("Figure 10.5 — Before/after styling of the same HTML")
    box(d, (60, 150, 760, 760), WHITE, LINE, r=12, w=1)
    d.text((90, 180), "Before", font=font(22, True), fill=MUTED)
    d.text((90, 250), "Soil node", font=font(28), fill=INK)
    d.text((90, 310), "23.6 C   55.2%   87%", font=font(22), fill=INK)
    box(d, (820, 150, 1540, 760), TEAL_S, TEAL, r=12)
    d.text((850, 180), "After", font=font(22, True), fill=TEAL)
    d.text((850, 250), "Soil node", font=font(28, True), fill=INK)
    box(d, (850, 320, 1480, 460), WHITE, TEAL, r=12)
    d.text((880, 360), "23.6 °C", font=font(36, True), fill=INK)
    add("Figure 10.5 — Before/after styling of the same HTML", im)

    im, d = canvas("Figure 10.6 — Wireframe of the IoT dashboard")
    box(d, (80, 140, 1520, 800), WHITE, SLATE, r=8, w=2)
    d.rectangle((120, 180, 1480, 250), outline=SLATE, width=2)
    d.text((140, 195), "header  ·  device name  ·  status", font=font(20), fill=MUTED)
    for i in range(4):
        d.rectangle((140 + i * 330, 290, 440 + i * 330, 430), outline=SLATE, width=2)
    d.rectangle((140, 470, 1480, 740), outline=SLATE, width=2)
    d.text((160, 500), "radio table: RSSI, SNR, SF, frequency, counter, age", font=font(20), fill=MUTED)
    add("Figure 10.6 — Wireframe of the IoT dashboard", im)

    im, d = canvas("Figure 10.7 — Same dashboard on desktop and phone")
    dashboard(d, "fresh", x=40, y=130, w=980, h=700)
    box(d, (1080, 180, 1500, 800), NAVY, NAVY, r=28)
    box(d, (1100, 210, 1480, 770), BG, LINE, r=8, w=1)
    d.text((1120, 240), "/desk", font=font(18, True), fill=INK)
    d.text((1120, 300), "23.6 °C", font=font(28, True), fill=INK)
    d.text((1120, 360), "55.2 %", font=font(22), fill=INK)
    d.text((1120, 410), "FRESH", font=font(18, True), fill=TEAL)
    add("Figure 10.7 — Same dashboard on desktop and phone", im)

    im, d = canvas("Figure 10.8 — Browser console logging a JSON reading")
    code_block(d, ["> fetch('/api/latest').then(r => r.json()).then(console.log)", *sample], 80, 150, 1440, 640)
    add("Figure 10.8 — Browser console logging a JSON reading", im)

    im, d = canvas("Figure 10.9 — Code snippet highlighting setInterval polling")
    code_block(d, [
        "async function refresh() {",
        "  try {",
        "    const reading = await fetch('/api/latest').then(r => r.json());",
        "    render(reading);",
        "  } catch (err) {",
        "    showError('API unreachable');",
        "  }",
        "}",
        "setInterval(refresh, 2000);  // 1–3 s is enough in class",
        "refresh();",
    ], 80, 150, 1440, 640)
    add("Figure 10.9 — Code snippet highlighting setInterval polling", im)

    im, d = canvas("Figure 10.10 — Elements with ids used by JavaScript")
    code_block(d, [
        '<span id="temp">',
        '<span id="humidity">',
        '<span id="battery">',
        '<span id="status">',
        '<span id="rssi">',
        '<span id="snr">',
        '<span id="age">',
        '<tbody id="history">',
    ], 200, 150, 1200, 620)
    add("Figure 10.10 — Elements with ids used by JavaScript", im)

    im, d = canvas("Figure 10.11 — Dashboard updating live from API")
    dashboard(d, "fresh")
    d.text((100, 820), "Tiles follow /api/latest. A failed fetch shows an error string, not a blank page.", font=font(20), fill=MUTED)
    add("Figure 10.11 — Dashboard updating live from API", im)

    im, d = canvas("Figure 11.1 — Example finished lab dashboard")
    dashboard(d, "fresh")
    add("Figure 11.1 — Example finished lab dashboard", im)

    im, d = canvas("Figure 11.2 — Annotated dashboard UI with design notes")
    dashboard(d, "fresh", y=120, h=560)
    d.text((80, 800), "Large type for the value. Status colour for fresh / stale / alarm. Units on every tile. Radio facts in a quiet row.", font=font(20), fill=MUTED)
    add("Figure 11.2 — Annotated dashboard UI with design notes", im)

    im, d = canvas("Figure 11.3 — Close-up of reading tiles")
    for i, (k, v, u) in enumerate([("Temperature", "23.6", "°C"), ("Humidity", "55.2", "%"), ("Battery", "87", "%")]):
        x = 80 + i * 500
        box(d, (x, 220, x + 460, 620), WHITE, TEAL, r=20)
        d.text((x + 30, 270), k, font=font(24), fill=MUTED)
        d.text((x + 30, 360), v, font=font(72, True), fill=INK)
        d.text((x + 30, 480), u, font=font(28), fill=TEAL)
    add("Figure 11.3 — Close-up of reading tiles", im)

    im, d = canvas("Figure 11.4 — Status badges: waiting / fresh / stale / alarm")
    for i, (name, fg, bgc, note) in enumerate([
        ("WAITING", SLATE, (226, 232, 240), "No reading yet"),
        ("FRESH", TEAL, TEAL_S, "Within the freshness window"),
        ("STALE", AMBER, AMBER_S, "Last value is too old to trust"),
        ("ALARM", RED, RED_S, "Threshold crossed"),
    ]):
        y = 150 + i * 170
        box(d, (80, y, 420, y + 130), bgc, fg, r=16)
        d.text((110, y + 40), name, font=font(32, True), fill=fg)
        d.text((480, y + 45), note, font=font(28), fill=INK)
    add("Figure 11.4 — Status badges: waiting / fresh / stale / alarm", im)

    im, d = canvas("Figure 11.5 — Recent readings table")
    table(
        d,
        ["Time", "Temp", "Humidity", "RSSI", "SNR"],
        [["12:00", "23.4 °C", "55 %", "−47", "9.2"], ["12:05", "23.6 °C", "55 %", "−48", "9.5"], ["12:10", "23.5 °C", "56 %", "−51", "8.8"]],
        70, 180, 290, 64,
    )
    add("Figure 11.5 — Recent readings table", im)

    im, d = canvas("Figure 11.6 — Temperature sparkline on the dashboard")
    box(d, (80, 180, 1520, 700), WHITE, LINE, r=16)
    d.text((120, 210), "Temperature  ·  last hour", font=font(24, True), fill=INK)
    xs = list(range(140, 1460, 40))
    ys = [520 - ((i * 37) % 180) for i in range(len(xs))]
    d.line(list(zip(xs, ys)), fill=TEAL, width=4)
    add("Figure 11.6 — Temperature sparkline on the dashboard", im)

    im, d = canvas("Figure 11.7 — Network tab showing repeated /api/latest calls")
    table(
        d,
        ["Time", "Request", "Status", "Size"],
        [["0.0 s", "GET /api/latest", "200", "186 B"], ["2.0 s", "GET /api/latest", "200", "186 B"], ["4.0 s", "GET /api/latest", "200", "187 B"], ["6.0 s", "GET /desk", "200", "html"]],
        70, 180, 360, 64,
    )
    d.text((80, 560), "Polling every 1–3 seconds is enough for the class. WebSockets are optional.", font=font(22), fill=MUTED)
    add("Figure 11.7 — Network tab showing repeated /api/latest calls", im)

    im, d = canvas("Figure 11.8 — Node-RED template node serving HTML")
    nodes(d, ["http in\nGET /desk", "template\nHTML", "http response"], y=360)
    add("Figure 11.8 — Node-RED template node serving HTML", im)

    im, d = canvas("Figure 11.9 — Example JSON response from /api/latest")
    code_block(d, ["HTTP/1.1 200", "Content-Type: application/json", ""] + sample, 280, 130, 1040, 680)
    add("Figure 11.9 — Example JSON response from /api/latest", im)

    im, d = canvas("Figure 11.10 — Mobile screenshot of /desk")
    box(d, (560, 80, 1040, 840), NAVY, NAVY, r=36)
    box(d, (584, 120, 1016, 800), BG, LINE, r=8, w=1)
    d.text((620, 160), "soil-node-01", font=font(22, True), fill=INK)
    box(d, (620, 210, 780, 250), TEAL_S, TEAL, r=8)
    d.text((640, 216), "FRESH", font=font(18, True), fill=TEAL)
    d.text((620, 290), "23.6 °C", font=font(40, True), fill=INK)
    d.text((620, 360), "55.2 % humidity", font=font(22), fill=INK)
    d.text((620, 420), "Battery 87 %", font=font(22), fill=INK)
    d.text((620, 500), "RSSI −48   SNR 9.5", font=font(18), fill=MUTED)
    add("Figure 11.10 — Mobile screenshot of /desk", im)

    im, d = canvas("Figure 11.11 — Radio metadata section of the dashboard")
    table(
        d,
        ["RSSI", "SNR", "SF", "Frequency", "fPort", "Counter"],
        [["−48 dBm", "9.5 dB", "SF7", "868.1 MHz", "2", "12"]],
        60, 280, 240, 80,
    )
    add("Figure 11.11 — Radio metadata section of the dashboard", im)

    im, d = canvas("Figure 12.1 — Final architecture diagram with student labels")
    nodes(d, ["ESP32\nsensors", "LoRaWAN\nEU868", "Dragino", "TTN", "MQTT", "Node-RED", "HTML\n/desk"], y=300)
    d.text((70, 500), "Labels to add: frequency plan, fPort 2, 7-byte payload, uplink every few minutes, Class A, OTAA.", font=font(22), fill=MUTED)
    add("Figure 12.1 — Final architecture diagram with student labels", im)

    im, d = canvas("Figure 12.2 — Lab photo: node, gateway, and laptop console")
    nodes(d, ["LoRa32 node\nOLED + sensor", "Dragino\nEthernet", "Laptop\nTTN + Node-RED"], y=320)
    d.text((80, 520), "Bench layout, not a photograph: node a few metres from the gateway, antenna fitted, console showing the same uplink.", font=font(22), fill=MUTED)
    add("Figure 12.2 — Lab photo: node, gateway, and laptop console", im)

    im, d = canvas("Figure 12.3 — TTN Live Data next to Node-RED Debug (same uplink)")
    code_block(d, ["TTN Live Data", "f_cnt 12", "09 34 02 28 57 00 0C", "tempC 23.56"], 60, 160, 700, 520)
    code_block(d, ["Node-RED debug", "counter 12", "tempC 23.56", "humidityPct 55.2"], 840, 160, 700, 520)
    add("Figure 12.3 — TTN Live Data next to Node-RED Debug (same uplink)", im)

    im, d = canvas("Figure 12.4 — Four-way comparison worksheet filled in")
    table(
        d,
        ["Layer", "Temperature", "Humidity", "Counter"],
        [["OLED", "23.6 °C", "55 %", "12"], ["TTN decoded", "23.56 °C", "55.2 %", "12"], ["Node-RED", "23.56 °C", "55.2 %", "12"], ["HTML /desk", "23.6 °C", "55.2 %", "12"]],
        70, 160, 360, 70,
    )
    d.text((80, 560), "If a column disagrees, the bug is in the first layer that diverges.", font=font(22), fill=MUTED)
    add("Figure 12.4 — Four-way comparison worksheet filled in", im)

    im, d = canvas("Figure 12.5 — Timeline of join and two uplinks")
    d.line((120, 420, 1480, 420), fill=SLATE, width=4)
    for x, label in [(200, "Join\nrequest"), (520, "Join\naccept"), (900, "Uplink\nfCnt 1"), (1240, "Uplink\nfCnt 2")]:
        d.ellipse((x - 14, 406, x + 14, 434), fill=TEAL)
        d.text((x - 50, 280), label, font=font(22, True), fill=INK)
    add("Figure 12.5 — Timeline of join and two uplinks", im)

    im, d = canvas("Figure 12.6 — Dashboard in alarm state")
    dashboard(d, "alarm")
    add("Figure 12.6 — Dashboard in alarm state", im)

    im, d = canvas("Figure 12.7 — Status panel highlighting stale device")
    dashboard(d, "stale")
    add("Figure 12.7 — Status panel highlighting stale device", im)

    im, d = canvas("Figure 12.8 — Completed integration test sheet")
    table(
        d,
        ["Check", "Result", "Evidence"],
        [
            ["OTAA join", "Pass", "Live Data accept"],
            ["Uplink decoded", "Pass", "temp 23.56"],
            ["Node-RED debug", "Pass", "same counter"],
            ["Dashboard fresh", "Pass", "/desk"],
            ["Stale after silence", "Pass", "badge changes"],
            ["Alarm threshold", "Pass", "temp ≥ 28"],
        ],
        70, 140, 480, 64,
    )
    add("Figure 12.8 — Completed integration test sheet", im)

    im, d = canvas("Figure 12.9 — Sketch of coverage / obstruction in the lab building")
    box(d, (80, 150, 1520, 780), WHITE, LINE, r=12)
    d.text((120, 180), "Lab plan", font=font(22, True), fill=INK)
    box(d, (160, 280, 420, 460), TEAL_S, TEAL)
    d.text((200, 340), "Gateway\nbench", font=font(22, True), fill=INK)
    box(d, (700, 500, 980, 680), AMBER_S, AMBER)
    d.text((740, 560), "Metal\ncabinet", font=font(22, True), fill=INK)
    box(d, (1100, 300, 1360, 480), SKY, BLUE)
    d.text((1140, 360), "Node\ndesk", font=font(22, True), fill=INK)
    d.line((420, 370, 1100, 390), fill=TEAL, width=3)
    d.text((560, 300), "clear path", font=font(18), fill=TEAL)
    add("Figure 12.9 — Sketch of coverage / obstruction in the lab building", im)

    im, d = canvas("Figure 12.10 — Security checklist poster")
    bullets(d, [
        "AppKey is a secret. Blur it in every screenshot and report.",
        "Do not commit real keys. Shared handouts use placeholders.",
        "DevEUI and JoinEUI may be shown; they are identities.",
        "TTN API keys live in the Node-RED credential store.",
        "Each learner uses their own OTAA device, not a shared ABP session.",
        "Export flows without passwords when you submit the project.",
    ], 80, 150, 1400, size=26, gap=18)
    add("Figure 12.10 — Security checklist poster", im)

    im, d = canvas("Figure 13.1 — Project title slide / cover page")
    d.text((80, 220), "LoRaWAN sensor node", font=font(54, True), fill=INK)
    d.text((80, 320), "ESP32  ·  Dragino  ·  The Things Network  ·  Node-RED  ·  HTML", font=font(24), fill=MUTED)
    d.text((80, 460), "Learner name", font=font(22), fill=MUTED)
    d.text((80, 500), "Campus group", font=font(22), fill=MUTED)
    d.text((80, 540), "Frequency plan, fPort, payload layout, uplink interval", font=font(22), fill=TEAL)
    add("Figure 13.1 — Project title slide / cover page", im)

    im, d = canvas("Figure 13.2 — Student architecture diagram")
    nodes(d, ["Sensors", "LoRa32", "Dragino", "TTN", "Node-RED", "Dashboard"], y=360)
    add("Figure 13.2 — Student architecture diagram", im)

    im, d = canvas("Figure 13.3 — Assembled node hardware photo")
    nodes(d, ["BME280\nSDA 21 SCL 22", "TTGO LoRa32\nantenna fitted", "OLED\n23.6 °C"], y=340)
    d.text((80, 540), "Diagram of the assembled node: sensor, board, and antenna. 3.3 V logic only.", font=font(22), fill=MUTED)
    add("Figure 13.3 — Assembled node hardware photo", im)

    im, d = canvas("Figure 13.4 — Gateway installation photo")
    nodes(d, ["LoRa antenna", "Dragino gateway", "Ethernet", "Correct PSU"], y=360)
    add("Figure 13.4 — Gateway installation photo", im)

    im, d = canvas("Figure 13.5 — OLED showing live sensor values")
    oled(d, ["23.6 C", "55.2 %", "tx 12"], 500, 240, 600, 320)
    add("Figure 13.5 — OLED showing live sensor values", im)

    im, d = canvas("Figure 13.6 — TTN device overview with AppKey blurred")
    box(d, (160, 160, 1440, 740), WHITE, LINE, r=16)
    d.text((200, 200), "End device  ·  soil-node-01", font=font(28, True), fill=INK)
    d.text((200, 300), "DevEUI     70B3D57ED0000001", font=mono(24), fill=INK)
    d.text((200, 360), "JoinEUI    0000000000000000", font=mono(24), fill=INK)
    d.text((200, 420), "AppKey     ████████████████", font=mono(24), fill=RED)
    d.text((200, 520), "Activation OTAA   ·   LoRaWAN 1.0.x   ·   EU868", font=font(22), fill=MUTED)
    add("Figure 13.6 — TTN device overview with AppKey blurred", im)

    im, d = canvas("Figure 13.7 — TTN gateway connected status")
    box(d, (200, 240, 1400, 560), TEAL_S, TEAL, r=18)
    d.text((250, 300), "lab-gateway", font=font(36, True), fill=INK)
    d.text((250, 380), "Connected", font=font(40, True), fill=TEAL)
    d.text((250, 460), "EU868  ·  EUI is an identity, not a key", font=font(22), fill=MUTED)
    add("Figure 13.7 — TTN gateway connected status", im)

    im, d = canvas("Figure 13.8 — TTN uplink evidence")
    table(d, ["Time", "fCnt", "Port", "Payload", "RSSI"], [["12:05", "12", "2", "0934022857000C", "−48"]], 80, 240, 280, 80)
    add("Figure 13.8 — TTN uplink evidence", im)

    im, d = canvas("Figure 13.9 — Final Node-RED flow screenshot")
    nodes(d, ["mqtt in", "flatten", "validate", "alarm", "latest", "/api/latest", "/desk"], y=360)
    add("Figure 13.9 — Final Node-RED flow screenshot", im)

    im, d = canvas("Figure 13.10 — Dashboard screenshots collage")
    dashboard(d, "fresh", x=40, y=120, w=740, h=340)
    dashboard(d, "stale", x=820, y=120, w=740, h=340)
    dashboard(d, "alarm", x=40, y=480, w=740, h=340)
    add("Figure 13.10 — Dashboard screenshots collage", im)

    im, d = canvas("Figure 13.11 — Signed integration test sheet")
    table(
        d,
        ["Item", "Pass", "Initial"],
        [["Join", "Yes", "OK"], ["Decoded uplink", "Yes", "OK"], ["Dashboard matches", "Yes", "OK"], ["Stale", "Yes", "OK"], ["Alarm", "Yes", "OK"]],
        80, 160, 480, 64,
    )
    d.text((80, 640), "Learner signature                    Assessor signature", font=font(22), fill=MUTED)
    add("Figure 13.11 — Signed integration test sheet", im)

    im, d = canvas("Figure 13.12 — Learners presenting the demo")
    nodes(d, ["Show join", "Show uplink", "Show /desk", "Explain stale\nor alarm"], y=340)
    d.text((80, 540), "Demo order: live node, TTN, Node-RED, dashboard. One troubleshooting question at the end.", font=font(22), fill=MUTED)
    add("Figure 13.12 — Learners presenting the demo", im)

    im, d = canvas("Figure 13.13 — Sample table of contents of a student report")
    bullets(d, [
        "1. Aim and architecture",
        "2. Hardware and wiring",
        "3. Frequency plan, OTAA, and payload layout",
        "4. Gateway and TTN evidence",
        "5. Node-RED flow",
        "6. Dashboard, freshness, and alarm",
        "7. Test sheet and limitations",
    ], 100, 150, 1300, size=28, gap=16)
    add("Figure 13.13 — Sample table of contents of a student report", im)

    im, d = canvas("Figure 14.1 — Sample theory question paper header")
    box(d, (80, 140, 1520, 780), WHITE, LINE, r=8, w=2)
    d.text((120, 180), "IoT and LoRaWAN  ·  Theory", font=font(32, True), fill=INK)
    d.text((120, 250), "Time: 90 minutes          Name: ____________________", font=font(22), fill=MUTED)
    bullets(d, [
        "1. Contrast LoRa and LoRaWAN.",
        "2. Why does Class A not give instant downlink?",
        "3. State the programme payload layout and why fixed-point is used.",
        "4. What does a gateway decrypt? Explain.",
    ], 120, 340, 1300, size=24)
    add("Figure 14.1 — Sample theory question paper header", im)

    im, d = canvas("Figure 14.2 — Assessor checklist for hardware station")
    bullets(d, [
        "Antenna fitted before power.",
        "3.3 V only on GPIO. Common ground.",
        "Sensor wiring labelled VCC, GND, DATA or SDA/SCL.",
        "OLED shows a plausible temperature.",
        "Node is not sitting against the gateway.",
    ], 100, 160, 1400, size=28, gap=20)
    add("Figure 14.2 — Assessor checklist for hardware station", im)

    im, d = canvas("Figure 14.3 — Rubric row for successful OTAA join")
    table(
        d,
        ["Criterion", "Not yet", "Pass", "Strong"],
        [["OTAA join", "No Live Data event", "Join accept seen", "Join plus a decoded uplink"]],
        60, 280, 370, 100,
    )
    add("Figure 14.3 — Rubric row for successful OTAA join", im)

    im, d = canvas("Figure 14.4 — Flow assessment rubric")
    table(
        d,
        ["Criterion", "Pass looks like"],
        [
            ["MQTT connected", "Status connected, topic specific"],
            ["Flatten", "tempC and humidityPct in debug"],
            ["Invalid data", "Switch drops NaN without stopping the flow"],
            ["API", "GET /api/latest returns the latest object"],
        ],
        80, 160, 700, 80,
    )
    add("Figure 14.4 — Flow assessment rubric", im)

    im, d = canvas("Figure 14.5 — Dashboard marking checklist")
    bullets(d, [
        "Live values with units.",
        "Fresh, stale, and alarm are visually distinct.",
        "Failed fetch shows an error.",
        "Usable on a phone width.",
        "RSSI and SNR visible.",
    ], 100, 160, 1400, size=28, gap=18)
    add("Figure 14.5 — Dashboard marking checklist", im)

    im, d = canvas("Figure 14.6 — Project marking sheet")
    table(
        d,
        ["Section", "Marks"],
        [["Hardware and wiring", "10"], ["OTAA and uplink", "20"], ["Payload and decoder", "15"], ["Node-RED", "20"], ["Dashboard", "20"], ["Test evidence and security", "15"]],
        200, 150, 560, 64,
    )
    add("Figure 14.6 — Project marking sheet", im)

    im, d = canvas("Figure 14.7 — Fault station brief card")
    box(d, (160, 180, 1440, 720), AMBER_S, AMBER, r=18)
    d.text((200, 230), "Fault station", font=font(36, True), fill=AMBER)
    bullets(d, [
        "The node powered up. TTN shows no join.",
        "Find one fault. Say which layer you checked first.",
        "Do not reset keys until you have looked at region, antenna, and gateway status.",
    ], 200, 340, 1100, size=26, gap=16)
    add("Figure 14.7 — Fault station brief card", im)

    im, d = canvas("Figure 14.8 — Presentation score sheet")
    table(
        d,
        ["Item", "0", "1", "2"],
        [["Live demo", "", "", ""], ["Explains one trade-off", "", "", ""], ["Handles a question", "", "", ""], ["No secrets on screen", "", "", ""]],
        80, 180, 360, 70,
    )
    add("Figure 14.8 — Presentation score sheet", im)

    practicals = {
        "Figure P1.1 — Practical 1 wiring": ["3V3 and GND", "SDA GPIO21", "SCL GPIO22", "OLED shows °C and %"],
        "Figure P2.1 — Practical 2 TTN registration": ["Create application", "Manual OTAA device", "Copy DevEUI", "AppKey stays local"],
        "Figure P3.1 — Practical 3 gateway connected": ["Antenna", "Ethernet", "EU868 plan", "TTN status connected"],
        "Figure P4.1 — Practical 4 uplink evidence": ["Join accept", "fPort 2", "7-byte payload", "RSSI and SNR"],
        "Figure P5.1 — Practical 5 Node-RED Debug": ["mqtt in", "debug shows JSON", "same counter as TTN"],
        "Figure P6.1 — Practical 6 flow": ["flatten", "validate", "alarm", "global.latest"],
        "Figure P7.1 — Practical 7 dashboard": ["tiles", "fresh badge", "poll /api/latest"],
        "Figure P8.1 — Practical 8 end-to-end demo": ["OLED", "TTN", "Node-RED", "HTML agree"],
    }
    for title, items in practicals.items():
        im, d = canvas(title)
        nodes(d, items, y=360)
        add(title, im)

    im, d = canvas("Figure 16.1 — Learning outcomes poster for the classroom")
    bullets(d, [
        "Explain LoRa versus LoRaWAN and Class A timing.",
        "Join a device with OTAA on the legal frequency plan.",
        "Send a small binary payload and decode it.",
        "Move that reading through MQTT and Node-RED.",
        "Show fresh, stale, and alarm states on a dashboard.",
    ], 90, 150, 1400, size=28, gap=18)
    add("Figure 16.1 — Learning outcomes poster for the classroom", im)

    phases = [
        ("Figure 16.2 — Phase 1 classroom session", ["Things to user", "Layers", "LoRa versus LoRaWAN", "Regional plan"]),
        ("Figure 16.3 — Phase 2 gateway lab", ["Inventory", "Antenna", "Ethernet", "TTN gateway connected"]),
        ("Figure 16.4 — Phase 3 device programming lab", ["Arduino ESP32", "Sensor on OLED", "OTAA join", "Uplink"]),
        ("Figure 16.5 — Phase 4 Node-RED lab", ["Editor", "Debug", "MQTT", "Flatten JSON"]),
        ("Figure 16.6 — Phase 5 dashboard lab", ["HTML", "Poll /api/latest", "Stale", "Alarm"]),
        ("Figure 16.7 — Phase 6 project demonstration day", ["Live node", "TTN evidence", "Flow", "Dashboard"]),
    ]
    for title, items in phases:
        im, d = canvas(title)
        nodes(d, items, y=360)
        add(title, im)

    return paths


def paragraph_text(p_elm):
    return "".join((t.text or "") for t in p_elm.iter(f"{W_NS}t"))


def clear_drawing(p_elm):
    for r in list(p_elm.findall(f"{W_NS}r")):
        for child in list(r):
            if child.tag == f"{MC_NS}AlternateContent":
                r.remove(child)


def set_run_text(p_elm, text, bold=False):
    # Drop empty runs left after the textbox removal, then add one run.
    for r in list(p_elm.findall(f"{W_NS}r")):
        if not list(r):
            p_elm.remove(r)
        elif not any(True for _ in r.iter(f"{W_NS}t")) and r.find(f"{MC_NS}AlternateContent") is None:
            # keep rPr-only runs out
            if len(list(r)) <= 1:
                p_elm.remove(r)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    if bold:
        rpr.append(OxmlElement("w:b"))
    sz = OxmlElement("w:sz")
    sz.set(f"{W_NS}val", "24")
    rpr.append(sz)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    r.append(t)
    p_elm.append(r)


def insert_after(elm, text, picture, body_parent, bold=False):
    new_p = OxmlElement("w:p")
    elm.addnext(new_p)
    para = Paragraph(new_p, body_parent)
    run = para.add_run(text)
    run.bold = bold
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
    if picture is not None:
        para.add_run().add_picture(str(picture), width=Inches(6.3))
    return new_p


def dedupe(rest):
    rest = rest.strip()
    if len(rest) >= 2 and len(rest) % 2 == 0:
        half = len(rest) // 2
        if rest[:half] == rest[half:]:
            rest = rest[:half].strip()
    return rest


def main():
    paths = build_all()
    if not BACKUP.exists():
        shutil.copy(DOC, BACKUP)
    doc = Document(str(DOC))
    body_parent = doc.paragraphs[0]._parent
    paras = list(doc.element.body.findall(f"{W_NS}p"))
    inserted = 0
    missing_files = []
    for p_elm in paras:
        text = paragraph_text(p_elm)
        if "(Insert image here)" not in text:
            continue
        if list(p_elm.iter(f"{A_NS}blip")):
            continue
        figs = []
        for title in FIG_RE.findall(text):
            if title not in figs:
                figs.append(title)
        rest = dedupe(FIG_RE.sub("", text))
        clear_drawing(p_elm)
        if rest:
            set_run_text(p_elm, rest, bold=False)
            anchor = p_elm
        else:
            anchor = p_elm
            # leave the placeholder paragraph empty; images follow
            set_run_text(p_elm, "", bold=False)
        for title in figs:
            pic = paths.get(title)
            if pic is None:
                missing_files.append(title)
                continue
            cap = OxmlElement("w:p")
            anchor.addnext(cap)
            cap_para = Paragraph(cap, body_parent)
            run = cap_para.add_run(title)
            run.bold = True
            run.font.size = Pt(12)
            img_p = OxmlElement("w:p")
            cap.addnext(img_p)
            img_para = Paragraph(img_p, body_parent)
            img_para.add_run().add_picture(str(pic), width=Inches(6.3))
            anchor = img_p
            inserted += 1
    doc.save(str(DOC))
    print("inserted", inserted)
    print("pngs", len(paths))
    if missing_files:
        print("missing", missing_files)


if __name__ == "__main__":
    main()
