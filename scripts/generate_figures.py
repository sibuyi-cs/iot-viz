"""Textbook figures for the LoRaWAN / ESP32 teaching pack.

Vector diagrams with exact labels (charts and flows are drawn here so text
stays accurate). Output: assets/*.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon, Wedge

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
OUT.mkdir(parents=True, exist_ok=True)

BG = "#F7F5F0"
CARD = "#FFFFFF"
INK = "#111827"
MUTED = "#4B5563"
TEAL = "#0F766E"
TEAL_S = "#CCFBF1"
SLATE = "#334155"
SKY = "#E0F2FE"
AMBER = "#B45309"
AMBER_S = "#FEF3C7"
CORAL = "#BE123C"
CORAL_S = "#FFE4E6"
LINE = "#94A3B8"
GRID = "#D1D5DB"


def canvas(w=12.8, h=7.2):
    fig, ax = plt.subplots(figsize=(w, h), dpi=140)
    fig.patch.set_facecolor(BG)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis("off")
    ax.set_facecolor(BG)
    return fig, ax


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=140, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print("wrote", path.name)


def heading(ax, text, y=8.55):
    ax.text(0.35, y, text, fontsize=15, fontweight="bold", color=INK, va="center")


def card(ax, x, y, w, h, fc=CARD, ec=TEAL, lw=1.4, r=0.12):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.02,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, mutation_aspect=None,
    )
    ax.add_patch(patch)
    return patch


def arrow(ax, x1, y1, x2, y2, color=TEAL):
    ax.add_patch(FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>", mutation_scale=12, linewidth=1.6, color=color,
        shrinkA=2, shrinkB=2,
    ))


def banner(ax, text, y=0.28, fc=TEAL_S, ec=TEAL):
    card(ax, 0.35, y, 15.3, 0.62, fc=fc, ec=ec, r=0.08)
    ax.text(8, y + 0.31, text, ha="center", va="center", fontsize=9.5, color=INK)


# ---------------------------------------------------------------------------
# Concept / architecture
# ---------------------------------------------------------------------------

def fig_concept():
    fig, ax = canvas()
    heading(ax, "Simple IoT concept")
    stages = [
        ("Things", "Devices collect\nenvironment data", TEAL_S, TEAL),
        ("Network", "Connects devices\nand transmits data", SKY, "#0369A1"),
        ("Cloud / Server", "Stores, processes,\nand manages data", "#E2E8F0", SLATE),
        ("User", "Views insights and\ncontrols devices", AMBER_S, AMBER),
    ]
    for i, (title, body, fc, ec) in enumerate(stages):
        x = 0.45 + i * 3.95
        card(ax, x, 3.15, 3.35, 3.5, fc=fc, ec=ec)
        ax.text(x + 1.67, 5.85, str(i + 1), ha="center", va="center",
                fontsize=12, fontweight="bold", color="white",
                bbox=dict(boxstyle="circle,pad=0.28", fc=ec, ec=ec))
        ax.text(x + 1.67, 5.05, title, ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
        ax.text(x + 1.67, 4.05, body, ha="center", va="center", fontsize=10, color=MUTED)
        if i < 3:
            arrow(ax, x + 3.4, 4.9, x + 3.9, 4.9, color=ec)
    banner(ax, "Things  →  Network  →  Cloud / Server  →  User")
    save(fig, "iot-concept-diagram.png")


def fig_layers():
    fig, ax = canvas()
    heading(ax, "IoT layered architecture")
    layers = [
        ("4  ·  Application", "Dashboards, apps, smart home / industrial UIs", AMBER_S, AMBER),
        ("3  ·  Middleware / Processing", "Cloud, edge, data, analytics", "#E2E8F0", SLATE),
        ("2  ·  Network / Connectivity", "Wi-Fi, Bluetooth, LoRa, 5G, gateways", SKY, "#0369A1"),
        ("1  ·  Perception / Device", "Sensors, actuators, RFID, cameras", TEAL_S, TEAL),
    ]
    for i, (title, body, fc, ec) in enumerate(layers):
        y = 6.55 - i * 1.45
        card(ax, 1.2, y, 13.6, 1.25, fc=fc, ec=ec)
        ax.text(1.5, y + 0.78, title, fontsize=13, fontweight="bold", color=INK, va="center")
        ax.text(1.5, y + 0.38, body, fontsize=10.5, color=MUTED, va="center")
    ax.annotate("", xy=(15.15, 7.55), xytext=(15.15, 1.35),
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
    ax.text(15.35, 4.4, "data\nup", fontsize=8, color=TEAL, va="center")
    save(fig, "iot-layered-architecture.png")


def fig_hardware():
    fig, ax = canvas()
    heading(ax, "Hardware chain")
    nodes = [
        ("Sensor", "Measures the\nenvironment", TEAL_S, TEAL),
        ("ESP32\nEnd Device", "Reads the sensor\nand sends LoRa", CORAL_S, CORAL),
        ("Dragino\nGateway", "Receives LoRaWAN\nand forwards", SKY, "#0369A1"),
        ("Server", "Stores and\nprocesses data", "#E2E8F0", SLATE),
    ]
    for i, (title, body, fc, ec) in enumerate(nodes):
        x = 0.5 + i * 3.95
        card(ax, x, 2.9, 3.4, 3.7, fc=fc, ec=ec)
        ax.text(x + 1.7, 5.55, title, ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
        ax.text(x + 1.7, 4.15, body, ha="center", va="center", fontsize=10.5, color=MUTED)
        if i < 3:
            arrow(ax, x + 3.45, 4.75, x + 3.95, 4.75)
    banner(ax, "Sensor  →  ESP32 end device  →  Dragino gateway  →  Server")
    save(fig, "iot-hardware-icons.png")


def fig_field():
    fig, ax = canvas()
    heading(ax, "Example field deployment  ·  farm weather station")
    # ground
    ax.add_patch(Rectangle((0.4, 1.15), 15.2, 1.55, facecolor="#D6C7A1", edgecolor="none"))
    ax.add_patch(Rectangle((0.4, 2.55), 15.2, 4.6, facecolor="#E8F5E9", edgecolor="none", alpha=0.35))
    # crops
    for x in np.linspace(0.8, 14.8, 16):
        ax.plot([x, x], [2.55, 3.15], color="#15803D", lw=2)
    # node post
    ax.plot([3.2, 3.2], [1.4, 5.6], color="#78350F", lw=6, solid_capstyle="round")
    card(ax, 2.35, 4.55, 1.7, 1.15, fc="white", ec=TEAL)
    ax.text(3.2, 5.12, "Radiation\nshield + ESP32", ha="center", va="center", fontsize=8, color=INK)
    ax.plot([3.2, 3.2], [5.7, 6.55], color=SLATE, lw=2)
    ax.plot([3.2, 3.55], [6.55, 6.55], color=SLATE, lw=2)
    ax.text(3.7, 6.55, "antenna", fontsize=8, color=MUTED, va="center")
    # soil probe
    ax.plot([4.4, 4.4], [1.5, 3.3], color="#92400E", lw=2)
    ax.text(4.55, 2.2, "soil probe", fontsize=8, color=MUTED)
    # gateway
    ax.plot([9.2, 9.2], [1.4, 5.2], color="#64748B", lw=5, solid_capstyle="round")
    card(ax, 8.35, 4.35, 1.7, 1.05, fc="white", ec="#0369A1")
    ax.text(9.2, 4.87, "Dragino-style\ngateway", ha="center", va="center", fontsize=8, color=INK)
    ax.plot([8.7, 8.7], [5.4, 6.5], color=SLATE, lw=1.5)
    ax.plot([9.7, 9.7], [5.4, 6.4], color=SLATE, lw=1.5)
    # solar
    card(ax, 11.3, 4.7, 1.8, 1.15, fc="#BFDBFE", ec="#1D4ED8")
    ax.text(12.2, 5.27, "Solar panel", ha="center", va="center", fontsize=9, color=INK)
    card(ax, 11.45, 3.35, 1.5, 0.85, fc="#E2E8F0", ec=SLATE)
    ax.text(12.2, 3.77, "Battery box", ha="center", va="center", fontsize=8, color=INK)
    ax.annotate("", xy=(11.4, 5.2), xytext=(10.1, 4.9),
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=1))
    banner(ax, "Sensor node on a post  ·  LoRaWAN gateway  ·  solar + battery  ·  crop field")
    save(fig, "iot-field-deployment.png")


def fig_15_table():
    fig, ax = canvas()
    heading(ax, "Figure 1.5 — Comparison chart of wireless IoT technologies")
    cols = ["Technology", "Typical range", "Power", "Throughput", "Common use"]
    rows = [
        ["Wi-Fi", "Short–medium", "High", "High", "Cameras, indoor hubs"],
        ["Bluetooth / BLE", "Short", "Low–medium", "Low–medium", "Wearables, beacons"],
        ["Cellular\n(4G/5G/NB-IoT)", "Wide area", "Medium–high", "Medium", "Mobile assets"],
        ["LoRaWAN", "Long range", "Very low", "Very low", "Sparse sensors"],
    ]
    xs = [0.45, 3.7, 6.5, 9.15, 12.0]
    ws = [3.15, 2.7, 2.55, 2.75, 3.5]
    y0 = 6.85
    for x, w, c in zip(xs, ws, cols):
        card(ax, x, y0, w - 0.1, 0.7, fc=TEAL, ec=TEAL, r=0.06)
        ax.text(x + (w - 0.1) / 2, y0 + 0.35, c, ha="center", va="center", fontsize=9, color="white", fontweight="bold")
    for r, row in enumerate(rows):
        y = y0 - (r + 1) * 1.05
        fc = CARD if r % 2 == 0 else "#F0FDFA"
        for x, w, cell in zip(xs, ws, row):
            card(ax, x, y, w - 0.1, 0.95, fc=fc, ec="#CBD5E1", lw=0.8, r=0.05)
            weight = "bold" if x == xs[0] else "normal"
            ax.text(x + (w - 0.1) / 2, y + 0.47, cell, ha="center", va="center", fontsize=9, color=INK, fontweight=weight)
    banner(ax, "Point: LoRaWAN is chosen when messages are small and infrequent, and range or battery life outweighs speed.", y=0.35)
    save(fig, "figure-1-5-wireless-iot-comparison.png")


def fig_15b():
    fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=140)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor("#FBF9F4")
    rng = np.random.default_rng(42)
    techs = [
        ("LoRaWAN", (1.5, 8.5), 180, "#D97706", "Long range\nVery low throughput"),
        ("Bluetooth / BLE", (3.0, 2.2), 280, "#E11D48", "Short range\nLow–medium throughput"),
        ("Cellular\n(4G/5G/NB-IoT)", (5.5, 7.5), 520, "#475569", "Wide area\nMedium throughput"),
        ("Wi-Fi", (8.5, 4.0), 900, "#0D9488", "Short–medium range\nHigh throughput"),
    ]
    for name, (cx, cy), power, color, note in techs:
        xs = np.clip(cx + rng.normal(0, 0.32, 18), 0.4, 9.6)
        ys = np.clip(cy + rng.normal(0, 0.32, 18), 0.4, 9.6)
        ax.scatter(xs, ys, s=28, c=color, alpha=0.4, edgecolors="none", zorder=2)
        ax.scatter([cx], [cy], s=power, c=color, alpha=0.25, edgecolors=color, linewidths=2, zorder=3)
        ax.scatter([cx], [cy], s=36, c=color, edgecolors="white", linewidths=1, zorder=4)
        ax.annotate(name, (cx, cy), xytext=(12, 16), textcoords="offset points",
                    fontsize=10, fontweight="bold", color=INK)
        ax.annotate(note, (cx, cy), xytext=(12, -22), textcoords="offset points",
                    fontsize=8, color=MUTED)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xlabel("Throughput   (low  →  high)", fontsize=11, color=SLATE)
    ax.set_ylabel("Range   (short  →  long)", fontsize=11, color=SLATE)
    ax.set_title("Figure 1.5b — Wireless IoT technology clusters", fontsize=14, fontweight="bold", color=INK, pad=12)
    ax.grid(True, linestyle="--", linewidth=0.6, color=GRID)
    ax.set_xticks(range(0, 11, 2))
    ax.set_yticks(range(0, 11, 2))
    for s in ax.spines.values():
        s.set_color(LINE)
    ax.scatter([], [], s=40, c="#9CA3AF", label="Low power")
    ax.scatter([], [], s=120, c="#9CA3AF", label="Medium power")
    ax.scatter([], [], s=280, c="#9CA3AF", label="High power")
    leg = ax.legend(title="Bubble size ≈ relative power", loc="lower right", frameon=True, fontsize=8)
    leg.get_frame().set_facecolor("white")
    fig.tight_layout()
    save(fig, "figure-1-5b-wireless-iot-clusters.png")


def fig_16():
    fig, ax = canvas()
    heading(ax, "Figure 1.6 — End-to-end programme architecture overview")
    steps = [
        ("1", "Read sensors", "LoRa32 OLED ESP32"),
        ("2", "Send readings", "LoRaWAN uplink"),
        ("3", "Hear on gateway", "Dragino LoRaWAN"),
        ("4", "Manage device", "The Things Network"),
        ("5", "Process messages", "Node-RED"),
        ("6", "Display values", "HTML dashboard\n(live and stale)"),
    ]
    colors = [TEAL, "#0E7490", "#0369A1", SLATE, "#7C3AED", AMBER]
    for i, ((n, title, sub), ec) in enumerate(zip(steps, colors)):
        x = 0.3 + (i % 6) * 2.6
        card(ax, x, 3.3, 2.4, 3.15, fc=CARD, ec=ec)
        ax.text(x + 1.2, 5.85, n, ha="center", va="center", fontsize=11, fontweight="bold", color="white",
                bbox=dict(boxstyle="circle,pad=0.25", fc=ec, ec=ec))
        ax.text(x + 1.2, 5.05, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color=INK)
        ax.text(x + 1.2, 4.15, sub, ha="center", va="center", fontsize=8, color=MUTED)
        if i < 5:
            arrow(ax, x + 2.42, 4.85, x + 2.58, 4.85, color=ec)
    banner(ax, "LoRa32  →  LoRaWAN  →  Dragino  →  TTN  →  Node-RED  →  HTML dashboard")
    save(fig, "figure-1-6-end-to-end-architecture.png")


def fig_21():
    fig, ax = canvas()
    heading(ax, "Figure 2.1 — LoRa chirp / spreading concept")
    card(ax, 0.4, 1.2, 8.3, 6.7, fc=CARD, ec=LINE, lw=1)
    ax.text(4.55, 7.45, "Chirp spread spectrum", ha="center", fontsize=12, fontweight="bold", color=INK)
    # spectrogram axes
    ax.plot([1.1, 7.9], [2.0, 2.0], color=SLATE, lw=1.2)
    ax.plot([1.1, 1.1], [2.0, 6.6], color=SLATE, lw=1.2)
    ax.text(4.5, 1.55, "Time", ha="center", fontsize=9, color=MUTED)
    ax.text(0.75, 4.3, "Frequency", rotation=90, va="center", fontsize=9, color=MUTED)
    for k, x0 in enumerate(np.linspace(1.6, 6.2, 5)):
        xs = np.linspace(x0, x0 + 1.15, 40)
        ys = 2.3 + (xs - x0) / 1.15 * 3.8
        ax.plot(xs, ys, color=TEAL, lw=2.2)
        ax.fill_between(xs, ys - 0.18, ys + 0.18, color=TEAL, alpha=0.15)
    ax.text(4.55, 6.85, "Readable at low SNR", ha="center", fontsize=9, color=TEAL, fontweight="bold")
    card(ax, 9.0, 4.55, 6.55, 3.35, fc=SKY, ec="#0369A1")
    ax.text(12.25, 7.35, "Point-to-point LoRa", ha="center", fontsize=12, fontweight="bold", color=INK)
    ax.text(12.25, 6.7, "Physical layer only", ha="center", fontsize=10, color=MUTED)
    ax.text(12.25, 5.7, "Two boards can chirp\nat each other.\nThis is not LoRaWAN.", ha="center", va="center", fontsize=11, color=INK)
    card(ax, 9.0, 1.2, 6.55, 3.1, fc=TEAL_S, ec=TEAL)
    ax.text(12.25, 3.85, "LoRa = Semtech PHY (CSS)", ha="center", fontsize=11, fontweight="bold", color=INK)
    ax.text(12.25, 2.55, "Long range  ·  low data rate\nLow power, short infrequent packets\nISM / licence-exempt bands\n(country-regulated)", ha="center", va="center", fontsize=9.5, color=MUTED)
    save(fig, "figure-2-1-lora-chirp-spreading.png")


def fig_22():
    fig, ax = canvas()
    heading(ax, "Figure 2.2 — Side-by-side LoRa vs LoRaWAN")
    rows = [
        ("What it is", "Radio modulation (PHY)", "MAC + network protocol"),
        ("Who defines it", "Semtech", "LoRa Alliance"),
        ("Joins, sessions, security", "No", "Yes"),
        ("Needs a network server", "No", "Yes (for a network)"),
    ]
    card(ax, 0.4, 1.55, 7.4, 6.35, fc=TEAL_S, ec=TEAL)
    card(ax, 8.2, 1.55, 7.4, 6.35, fc=SKY, ec="#0369A1")
    ax.text(4.1, 7.35, "LoRa", ha="center", fontsize=16, fontweight="bold", color=TEAL)
    ax.text(11.9, 7.35, "LoRaWAN", ha="center", fontsize=16, fontweight="bold", color="#0369A1")
    ax.text(8.0, 4.7, "VS", ha="center", va="center", fontsize=11, fontweight="bold", color=SLATE)
    for i, (k, a, b) in enumerate(rows):
        y = 6.35 - i * 1.15
        ax.text(4.1, y + 0.28, k, ha="center", fontsize=8.5, color=MUTED)
        ax.text(4.1, y - 0.12, a, ha="center", fontsize=11, fontweight="bold", color=INK)
        ax.text(11.9, y + 0.28, k, ha="center", fontsize=8.5, color=MUTED)
        ax.text(11.9, y - 0.12, b, ha="center", fontsize=11, fontweight="bold", color=INK)
    banner(ax, "Teaching line: LoRa is how bits ride the air. LoRaWAN is the rules for who may talk, how devices join, and how payloads are secured.")
    save(fig, "figure-2-2-lora-vs-lorawan.png")


def fig_23():
    fig, ax = canvas()
    heading(ax, "Figure 2.3 — LoRaWAN network architecture")
    boxes = [
        (0.35, 3.6, "1  End devices", "Sensors / actuators", TEAL_S, TEAL),
        (3.55, 3.6, "2  Gateways", "Forward radio frames to IP", SKY, "#0369A1"),
        (6.75, 3.6, "3  Network Server", "Joins, security,\ndedup, downlinks", "#E2E8F0", SLATE),
        (10.7, 3.6, "4  Application", "MQTT, webhooks,\nNode-RED", AMBER_S, AMBER),
    ]
    for x, y, t, b, fc, ec in boxes:
        card(ax, x, y, 2.95, 2.7, fc=fc, ec=ec)
        ax.text(x + 1.47, y + 1.85, t, ha="center", fontsize=10, fontweight="bold", color=INK)
        ax.text(x + 1.47, y + 0.85, b, ha="center", va="center", fontsize=8.5, color=MUTED)
    arrow(ax, 3.3, 4.95, 3.55, 4.95)
    ax.text(3.42, 5.25, "LoRa", ha="center", fontsize=7.5, color=TEAL)
    arrow(ax, 6.5, 4.95, 6.75, 4.95)
    ax.text(6.62, 5.25, "IP", ha="center", fontsize=7.5, color="#0369A1")
    arrow(ax, 9.7, 4.95, 10.7, 4.95)
    card(ax, 6.75, 0.95, 2.95, 2.15, fc=CARD, ec=AMBER, lw=1.3)
    ax.text(8.22, 2.55, "5  Join Server", ha="center", fontsize=10, fontweight="bold", color=INK)
    ax.text(8.22, 1.7, "Holds root keys.\nOften combined\non TTN Sandbox.", ha="center", va="center", fontsize=8, color=MUTED)
    ax.annotate("", xy=(8.22, 3.6), xytext=(8.22, 3.15),
                arrowprops=dict(arrowstyle="<->", color=AMBER, lw=1.4, linestyle="dashed"))
    save(fig, "figure-2-3-lorawan-architecture.png")


def fig_24():
    fig, ax = canvas()
    heading(ax, "Figure 2.4 — Message path from end device to application")
    steps = [
        ("1  End device", "Joins, encrypts payload,\nduty cycle and class rules", TEAL_S, TEAL),
        ("2  Gateway", "Forwards only.\nDoes not decrypt.", CORAL_S, CORAL),
        ("3  Network Server", "Auth, frame counters,\nADR, receive windows", "#E2E8F0", SLATE),
        ("4  Application", "TTN, Node-RED,\ndashboard decode fields", AMBER_S, AMBER),
    ]
    for i, (t, b, fc, ec) in enumerate(steps):
        x = 0.35 + i * 3.95
        card(ax, x, 3.55, 3.55, 3.15, fc=fc, ec=ec)
        ax.text(x + 1.77, 6.05, t, ha="center", fontsize=11, fontweight="bold", color=INK)
        ax.text(x + 1.77, 4.7, b, ha="center", va="center", fontsize=9, color=MUTED)
        if i < 3:
            arrow(ax, x + 3.55, 5.1, x + 3.95, 5.1)
    banner(ax, "Common misconception: “The gateway knows my temperature.” It does not. Decoding happens on the application path.", y=1.15, fc=CORAL_S, ec=CORAL)
    ax.text(8, 0.55, "Encrypted uplink through the gateway   ·   decoded °C / % only at the application", ha="center", fontsize=9, color=MUTED)
    save(fig, "figure-2-4-message-path.png")


def fig_25():
    fig, ax = canvas()
    heading(ax, "Figure 2.5 — LoRaWAN regional frequency plans")
    cols = ["Plan", "Typical band", "Example areas", "Teaching note"]
    rows = [
        ["EU868", "863–870 MHz", "Europe and similar", "Duty cycle often applies"],
        ["US915", "902–928 MHz", "United States", "Channel plan differs from EU"],
        ["AU915", "915–928 MHz", "Australia", "Not the same as US915"],
        ["AS923", "915–928 MHz", "Parts of Asia", "Several sub-plans exist"],
        ["IN865", "865–867 MHz", "India", "Confirm local rules"],
    ]
    xs = [0.4, 3.3, 6.6, 10.5]
    ws = [2.8, 3.2, 3.8, 5.05]
    y0 = 7.15
    for x, w, c in zip(xs, ws, cols):
        card(ax, x, y0, w - 0.12, 0.62, fc=TEAL, ec=TEAL, r=0.05)
        ax.text(x + (w - 0.12) / 2, y0 + 0.31, c, ha="center", va="center", fontsize=9, color="white", fontweight="bold")
    for r, row in enumerate(rows):
        y = y0 - (r + 1) * 0.85
        fc = CARD if r % 2 == 0 else "#F0FDFA"
        for x, w, cell in zip(xs, ws, row):
            card(ax, x, y, w - 0.12, 0.75, fc=fc, ec="#CBD5E1", lw=0.7, r=0.04)
            weight = "bold" if cell in ("EU868", "US915", "AU915", "AS923", "IN865") else "normal"
            ax.text(x + 0.12, y + 0.37, cell, va="center", fontsize=9, color=INK, fontweight=weight)
    banner(ax, "Wrong region looks like a dead radio. Gateway, device firmware, and TTN frequency plan must match.", y=0.32, fc=AMBER_S, ec=AMBER)
    save(fig, "figure-2-5-regional-frequency-plans.png")


def fig_26():
    fig = plt.figure(figsize=(12.8, 7.2), dpi=140)
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.07, 0.18, 0.52, 0.62])
    ax.set_facecolor(CARD)
    sfs = np.array([7, 8, 9, 10, 11, 12])
    # Illustrative relative units for teaching, not a datasheet claim.
    air = np.array([1.0, 1.8, 3.2, 5.6, 10.0, 18.0])
    rng = np.array([1.0, 1.35, 1.7, 2.1, 2.5, 2.9])
    ax.plot(sfs, air, "o-", color=AMBER, lw=2, label="Relative airtime")
    ax.plot(sfs, rng, "s-", color=TEAL, lw=2, label="Relative range")
    ax.set_xticks(sfs)
    ax.set_xlabel("Spreading factor")
    ax.set_ylabel("Relative (SF7 = 1)")
    ax.set_title("Higher SF → longer range, longer airtime", fontsize=10, color=INK)
    ax.grid(True, linestyle="--", color=GRID, lw=0.6)
    ax.legend(fontsize=8, frameon=False)
    for s in ax.spines.values():
        s.set_color(LINE)
    fig.text(0.04, 0.93, "Figure 2.6 — Spreading factor vs range / airtime",
             fontsize=15, fontweight="bold", color=INK)
    notes = [
        ("Spreading factor  SF7–SF12", "Chirp is stretched. Higher SF means\nmore range, more airtime, less capacity."),
        ("Bandwidth", "Often 125 kHz. Wider means faster,\nwith less sensitivity."),
        ("Transmit power", "More range, more battery use,\nand regulatory limits."),
    ]
    axn = fig.add_axes([0.64, 0.16, 0.33, 0.72])
    axn.set_xlim(0, 1)
    axn.set_ylim(0, 3)
    axn.axis("off")
    axn.set_facecolor(BG)
    for i, (t, b) in enumerate(notes):
        y = 2.05 - i * 1.0
        axn.add_patch(FancyBboxPatch((0.02, y), 0.96, 0.88,
                                     boxstyle="round,pad=0.02,rounding_size=0.04",
                                     facecolor=CARD, edgecolor=TEAL if i == 0 else LINE, linewidth=1.2))
        axn.text(0.08, y + 0.68, t, fontsize=10, fontweight="bold", color=INK, va="center")
        axn.text(0.08, y + 0.32, b, fontsize=9, color=MUTED, va="center")
    fig.text(0.5, 0.04,
             "Airtime grows quickly with SF. Design for small payloads and intervals in minutes, not continuous streams.",
             ha="center", fontsize=9, color=INK,
             bbox=dict(boxstyle="round,pad=0.4", fc=TEAL_S, ec=TEAL))
    save(fig, "figure-2-6-spreading-factor-airtime.png")


def fig_27():
    fig, ax = canvas()
    heading(ax, "Figure 2.7 — Class A uplink and RX1 / RX2 timing")
    ax.plot([0.8, 15.2], [4.6, 4.6], color=SLATE, lw=1.2)
    blocks = [
        (1.2, 1.8, "Uplink\n(TX)", TEAL),
        (4.6, 1.1, "RX1", "#0369A1"),
        (7.6, 1.1, "RX2", "#0369A1"),
    ]
    for x, w, label, c in blocks:
        ax.add_patch(FancyBboxPatch((x, 4.6), w, 1.15, boxstyle="round,pad=0.02,rounding_size=0.06",
                                    facecolor=c, edgecolor=c))
        ax.text(x + w / 2, 5.15, label, ha="center", va="center", fontsize=9, color="white", fontweight="bold")
    ax.text(3.6, 4.25, "wait", ha="center", fontsize=8, color=MUTED)
    ax.text(6.7, 4.25, "gap", ha="center", fontsize=8, color=MUTED)
    ax.text(10.5, 4.25, "sleep / low power", ha="center", fontsize=8, color=MUTED)
    ax.annotate("Downlink only in RX1 or RX2 — not instant",
                xy=(5.15, 5.75), xytext=(9.2, 6.7),
                fontsize=9, color=CORAL,
                arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=1.2))
    classes = [
        ("Class A", "Two short RX windows\nafter each uplink", "Lowest power\nBattery sensors (default)"),
        ("Class B", "Extra scheduled\nping slots", "Medium power\nPeriodic downlinks"),
        ("Class C", "Nearly continuous\nlisten", "Highest power\nPowered actuators"),
    ]
    for i, (t, a, b) in enumerate(classes):
        x = 0.5 + i * 5.15
        card(ax, x, 1.15, 4.85, 2.15, fc=CARD, ec=TEAL if i == 0 else LINE)
        ax.text(x + 0.2, 2.9, t, fontsize=11, fontweight="bold", color=INK)
        ax.text(x + 0.2, 2.15, a, fontsize=8.5, color=MUTED, va="center")
        ax.text(x + 2.55, 2.05, b, fontsize=8.5, color=INK, va="center")
    save(fig, "figure-2-7-class-a-rx-timing.png")


def fig_28():
    fig, ax = canvas()
    heading(ax, "Figure 2.8 — OTAA join sequence")
    actors = ["End device", "Gateway", "Network /\nJoin Server"]
    xs = [2.2, 8.0, 13.2]
    for x, name in zip(xs, actors):
        ax.text(x, 7.55, name, ha="center", fontsize=10, fontweight="bold", color=INK)
        ax.plot([x, x], [3.85, 7.2], color=LINE, lw=1, linestyle="--")
    steps = [
        (1, 0, 2, "1  Join-request  ·  DevEUI + JoinEUI (public), protected with AppKey"),
        (2, 2, 2, "2  Validate AppKey; derive session keys (1.0.x: NwkSKey, AppSKey)"),
        (3, 2, 0, "3  Join-accept downlink, delivered in Class A RX1 / RX2"),
        (4, 0, 0, "4  Device stores session keys — ready for encrypted uplinks"),
    ]
    # manual arrows between columns
    flows = [
        (6.5, xs[0], xs[2], "Join-request forwarded via gateway"),
        (4.7, xs[2], xs[0], "Join-accept via gateway into RX1/RX2"),
    ]
    ax.annotate("", xy=(xs[2], 6.5), xytext=(xs[0], 6.5),
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.5))
    ax.text(8, 6.75, "1–2   Join-request (DevEUI, JoinEUI) forwarded; AppKey stays secret", ha="center", fontsize=8.5, color=INK)
    ax.annotate("", xy=(xs[0], 4.6), xytext=(xs[2], 4.6),
                arrowprops=dict(arrowstyle="-|>", color="#0369A1", lw=1.5))
    ax.text(8, 4.25, "3   Join-accept in RX1 / RX2   ·   4  session keys stored on the device", ha="center", fontsize=8.5, color=INK)
    card(ax, 0.4, 0.85, 7.3, 2.35, fc=TEAL_S, ec=TEAL)
    ax.text(0.65, 2.7, "OTAA (preferred)", fontsize=10, fontweight="bold", color=TEAL)
    ax.text(0.65, 1.75, "Join derives session keys.\nUse for learning and deployment.\nKeys: DevEUI, JoinEUI public; AppKey secret.", fontsize=8.5, color=INK, va="center")
    card(ax, 8.3, 0.85, 7.3, 2.35, fc=AMBER_S, ec=AMBER)
    ax.text(8.55, 2.7, "ABP", fontsize=10, fontweight="bold", color=AMBER)
    ax.text(8.55, 1.75, "Session keys pre-loaded; join skipped.\nEasy to demo badly; harder to teach counters.", fontsize=8.5, color=INK, va="center")
    save(fig, "figure-2-8-otaa-join-sequence.png")


def fig_29():
    fig, ax = canvas()
    heading(ax, "Figure 2.9 — Example LoRaWAN uplink packet structure")
    fields = [
        ("MHDR", "1 B\nmessage type", TEAL),
        ("DevAddr", "4 B\naddress", "#0369A1"),
        ("FCtrl", "1 B\nADR / ACK", SLATE),
        ("FCnt", "2 B\ncounter", AMBER),
        ("FPort", "1 B\nfPort 2", "#7C3AED"),
        ("FRMPayload", "1..N B\nencrypted", CORAL),
        ("MIC", "4 B\nintegrity", "#0F766E"),
    ]
    x = 0.4
    widths = [1.5, 2.15, 1.7, 1.7, 1.7, 3.3, 1.7]
    for (name, role, c), w in zip(fields, widths):
        ax.add_patch(FancyBboxPatch((x, 5.15), w - 0.08, 1.7,
                                    boxstyle="round,pad=0.02,rounding_size=0.05",
                                    facecolor=c, edgecolor=c))
        ax.text(x + (w - 0.08) / 2, 6.25, name, ha="center", va="center", fontsize=8.5, color="white", fontweight="bold")
        ax.text(x + (w - 0.08) / 2, 5.55, role, ha="center", va="center", fontsize=7.5, color="white")
        x += w
    ax.text(8, 4.7, "PHYPayload  =  MHDR  +  MACPayload  +  MIC", ha="center", fontsize=10, color=MUTED)
    limits = [
        "Small payloads (bytes, not kilobytes)",
        "A few percent packet loss is normal",
        "Confirmed uplinks cost airtime",
        "Frame counters must increase",
        "Duty cycle and TTN fair use apply",
    ]
    for i, line in enumerate(limits):
        ax.text(0.6 + (i % 3) * 5.1, 3.55 - (i // 3) * 0.55, "•  " + line, fontsize=9, color=INK)
    banner(ax, "Programme default: compact binary on fPort 2, every few minutes, Class A, OTAA.", y=0.35)
    save(fig, "figure-2-9-uplink-packet-structure.png")


def fig_31():
    fig, ax = canvas()
    heading(ax, "Figure 3.1 — Labelled front / top panel of the Dragino gateway")
    # body
    card(ax, 4.3, 2.3, 6.4, 4.3, fc="#F8FAFC", ec=SLATE, lw=1.6, r=0.15)
    ax.add_patch(Rectangle((4.5, 2.5), 0.35, 3.9, facecolor="#475569", edgecolor="none"))
    ax.add_patch(Rectangle((10.15, 2.5), 0.35, 3.9, facecolor="#475569", edgecolor="none"))
    ax.text(7.5, 5.7, "DRAGINO", ha="center", fontsize=14, fontweight="bold", color="#0369A1")
    # antenna
    ax.plot([5.3, 5.3], [6.6, 7.7], color="#E5E7EB", lw=4, solid_capstyle="round")
    ax.plot([5.3, 5.3], [6.55, 6.75], color="#64748B", lw=6)
    ports = [(5.6, "PWR"), (6.7, "ETH"), (7.8, "USB"), (8.9, "TGL")]
    for x, lab in ports:
        ax.add_patch(FancyBboxPatch((x, 2.7), 0.85, 0.55, boxstyle="round,pad=0.01,rounding_size=0.04",
                                    facecolor="#1F2937", edgecolor="#1F2937"))
        ax.text(x + 0.42, 2.97, lab, ha="center", va="center", fontsize=7, color="white")
    leds_x = [6.2, 6.9, 7.6, 8.3]
    for x in leds_x:
        ax.add_patch(Circle((x, 4.7), 0.12, facecolor="#22C55E", edgecolor=SLATE, lw=0.4))
    labels = [
        (1.0, 7.3, "1  LoRa antenna (SMA)"),
        (1.0, 6.5, "2  Status LEDs\n    Power, Wi-Fi, Ethernet, System"),
        (1.0, 5.4, "3  DRAGINO branding"),
        (11.2, 6.6, "4  PWR 5V-2A"),
        (11.2, 5.7, "5  RJ45 Ethernet"),
        (11.2, 4.8, "6  USB Type-A"),
        (11.2, 3.9, "7  Toggle button"),
    ]
    for x, y, t in labels:
        ax.text(x, y, t, fontsize=9, color=INK, va="center")
    # leader hints
    arrow(ax, 3.6, 7.3, 5.15, 7.2, color=TEAL)
    arrow(ax, 4.0, 4.7, 6.0, 4.7, color=TEAL)
    save(fig, "figure-3-1-dragino-gateway-labelled.png")


def fig_33():
    fig, ax = canvas()
    heading(ax, "Figure 3.3 — Classroom bench layout")
    card(ax, 0.4, 2.4, 9.4, 5.0, fc="#FFFBEB", ec="#D6D3D1", lw=1)
    ax.text(0.7, 6.95, "Bench", fontsize=9, color=MUTED)
    card(ax, 1.0, 4.3, 2.6, 1.8, fc=CARD, ec=TEAL)
    ax.text(2.3, 5.2, "Dragino\n+ antenna", ha="center", va="center", fontsize=10, fontweight="bold", color=INK)
    card(ax, 4.1, 4.55, 1.8, 1.2, fc=AMBER_S, ec=AMBER)
    ax.text(5.0, 5.15, "Correct\nPSU only", ha="center", va="center", fontsize=9, color=INK)
    card(ax, 6.5, 4.4, 2.5, 1.5, fc=SKY, ec="#0369A1")
    ax.text(7.75, 5.15, "Ethernet\nswitch", ha="center", va="center", fontsize=10, fontweight="bold", color=INK)
    ax.annotate("", xy=(6.5, 5.15), xytext=(3.6, 5.15),
                arrowprops=dict(arrowstyle="-", color="#0369A1", lw=2))
    ax.text(5.0, 3.5, "Prefer Ethernet for classroom stability", fontsize=9, color=MUTED)
    card(ax, 10.2, 4.5, 5.3, 2.9, fc=CORAL_S, ec=CORAL)
    ax.text(12.85, 6.7, "Join-test distance", ha="center", fontsize=11, fontweight="bold", color=CORAL)
    ax.text(12.85, 5.55, "Do not place the LoRa32\ncentimetres from the gateway.\nA few metres, or a wall,\navoids overload failures.", ha="center", va="center", fontsize=9, color=INK)
    checklist = "1 Unpack  ·  2 Fit antenna firmly  ·  3 Height, few metal obstacles  ·  4 Correct adapter  ·  5 Ethernet to LAN"
    banner(ax, checklist, y=0.4)
    save(fig, "figure-3-3-classroom-bench-layout.png")


def fig_51():
    fig, ax = canvas()
    heading(ax, "Figure 5.1 — ESP32 family overview")
    card(ax, 5.3, 3.5, 5.4, 3.6, fc=TEAL_S, ec=TEAL)
    ax.text(8, 6.4, "ESP32 family", ha="center", fontsize=14, fontweight="bold", color=INK)
    ax.text(8, 5.7, "Wi-Fi / Bluetooth SoCs", ha="center", fontsize=10, color=MUTED)
    ax.text(8, 4.6, "GPIO   ·   ADC\nUART / I2C / SPI\nRAM & Flash for\nLoRaWAN + small OLED", ha="center", va="center", fontsize=10, color=INK)
    card(ax, 0.45, 3.7, 4.4, 3.2, fc=CARD, ec=LINE)
    ax.text(2.65, 6.3, "Classic ESP32", ha="center", fontsize=12, fontweight="bold")
    ax.text(2.65, 5.1, "Common on TTGO\nLoRa32 OLED boards\n(confirm revision)", ha="center", va="center", fontsize=10, color=MUTED)
    card(ax, 11.15, 3.7, 4.4, 3.2, fc=SKY, ec="#0369A1")
    ax.text(13.35, 6.3, "ESP32-S3", ha="center", fontsize=12, fontweight="bold")
    ax.text(13.35, 5.1, "Heltec WiFi LoRa 32 V3\n+ SX1262 + SSD1306\nV2 vs V3 differ", ha="center", va="center", fontsize=10, color=MUTED)
    banner(ax, "In this programme, Wi-Fi on the ESP32 is optional. The primary uplink path is LoRaWAN.")
    save(fig, "figure-5-1-esp32-family-overview.png")


def fig_52_pinout():
    """TTGO LoRa32 V1-style pin map from the lab diagram (text, not a photo)."""
    fig, ax = canvas(14, 9)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 12)
    ax.text(0.4, 11.45, "Figure 5.2 — TTGO LoRa32 OLED ESP32 pinout (V1-style)", fontsize=14, fontweight="bold", color=INK)
    ax.text(0.4, 10.95, "Yellow labels are hard-wired onboard. Always verify your revision. GPIO logic is 3.3 V only.", fontsize=9, color=MUTED)
    card(ax, 7.3, 0.7, 5.4, 9.9, fc="#111827", ec="#111827", r=0.2)
    ax.text(10.0, 1.25, "TTGO", ha="center", fontsize=11, fontweight="bold", color="white")
    ax.add_patch(FancyBboxPatch((9.2, 10.15), 1.6, 0.35, boxstyle="round,pad=0.01,rounding_size=0.04",
                                facecolor="#E5E7EB", edgecolor="#E5E7EB"))
    ax.text(10.0, 10.32, "USB", ha="center", va="center", fontsize=8, color=INK)

    GND, PWR, GPIO, ADC, TOUCH, DAC, SPI, UART, YEL = (
        "#1F2937", "#DC2626", "#DB2777", "#16A34A", "#F87171", "#EA580C", "#1D4ED8", "#38BDF8", "#FACC15",
    )
    left = [
        [("GND", GND)],
        [("5V", PWR)],
        [("3V3", PWR)],
        [("GPIO36", GPIO), ("ADC1_0", ADC)],
        [("GPIO37", GPIO), ("ADC1_1", ADC)],
        [("GPIO38", GPIO), ("ADC1_2", ADC)],
        [("GPIO39", GPIO), ("ADC1_3", ADC)],
        [("GPIO34", GPIO), ("ADC1_6", ADC)],
        [("GPIO35", GPIO), ("ADC1_7", ADC)],
        [("GPIO32", GPIO), ("Touch8", TOUCH), ("ADC1_4", ADC)],
        [("GPIO33", GPIO), ("Touch9", TOUCH), ("ADC1_5", ADC)],
        [("GPIO25", GPIO), ("DAC2", DAC)],
        [("GPIO26", GPIO), ("LoRa_IRQ", YEL)],
        [("GPIO27", GPIO), ("LoRa_MOSI", YEL)],
        [("GPIO14", GPIO), ("LoRa_RST", YEL)],
        [("GPIO12", GPIO), ("Touch5", TOUCH)],
        [("GPIO13", GPIO), ("Touch4", TOUCH)],
        [("GPIO21", GPIO), ("SDA", UART)],
    ]
    right = [
        [("GND", GND)],
        [("5V", PWR)],
        [("3V3", PWR)],
        [("GND", GND)],
        [("GPIO3", GPIO), ("RX", UART)],
        [("GPIO1", GPIO), ("TX", UART)],
        [("RST", GND)],
        [("GPIO0", GPIO), ("BOOT", UART)],
        [("GPIO22", GPIO), ("SCL", UART)],
        [("GPIO19", GPIO), ("LoRa_MISO", YEL)],
        [("GPIO23", GPIO)],
        [("GPIO18", GPIO), ("LoRa_CS", YEL)],
        [("GPIO5", GPIO), ("LoRa_SCK", YEL)],
        [("GPIO15", GPIO), ("OLED_SCL", YEL)],
        [("GPIO2", GPIO), ("LED", UART)],
        [("GPIO4", GPIO), ("OLED_SDA", YEL)],
        [("GPIO17", GPIO), ("TX2", UART)],
        [("GPIO16", GPIO), ("OLED_RST", YEL)],
    ]

    def row(tags, y, side):
        if side == "left":
            cx = 7.05
            for text, color in reversed(tags):
                tw = 0.18 * len(text) + 0.35
                cx -= tw + 0.06
                face = color
                tc = INK if color == YEL else "white"
                ax.add_patch(FancyBboxPatch((cx, y - 0.16), tw, 0.32,
                                            boxstyle="round,pad=0.01,rounding_size=0.04",
                                            facecolor=face, edgecolor="none"))
                ax.text(cx + tw / 2, y, text, ha="center", va="center", fontsize=6.2, color=tc, fontweight="bold")
            ax.plot([7.15, 7.45], [y, y], color="#9CA3AF", lw=0.8)
        else:
            cx = 12.85
            ax.plot([12.55, 12.85], [y, y], color="#9CA3AF", lw=0.8)
            for text, color in tags:
                tw = 0.18 * len(text) + 0.35
                face = color
                tc = INK if color == YEL else "white"
                ax.add_patch(FancyBboxPatch((cx, y - 0.16), tw, 0.32,
                                            boxstyle="round,pad=0.01,rounding_size=0.04",
                                            facecolor=face, edgecolor="none"))
                ax.text(cx + tw / 2, y, text, ha="center", va="center", fontsize=6.2, color=tc, fontweight="bold")
                cx += tw + 0.06

    n = len(left)
    for i, tags in enumerate(left):
        y = 10.0 - i * (9.0 / (n - 1))
        row(tags, y, "left")
        row(right[i], y, "right")
    save(fig, "figure-5-2-ttgo-pinout.png")


def fig_52_annotated():
    fig, ax = canvas()
    heading(ax, "Figure 5.2 — Annotated TTGO LoRa32 OLED board")
    card(ax, 5.4, 1.5, 5.2, 6.3, fc="#111827", ec="#111827", r=0.2)
    ax.add_patch(FancyBboxPatch((7.1, 7.35), 1.8, 0.32, boxstyle="round,pad=0.01,rounding_size=0.04",
                                facecolor="#E5E7EB", edgecolor="none"))
    ax.text(8.0, 7.5, "USB", ha="center", va="center", fontsize=8)
    ax.add_patch(Rectangle((6.6, 5.3), 2.8, 1.3, facecolor="#0F172A", edgecolor="#38BDF8", lw=1))
    ax.text(8.0, 5.95, "OLED", ha="center", va="center", color="#7DD3FC", fontsize=9)
    ax.text(8.0, 2.0, "TTGO", ha="center", color="white", fontsize=11, fontweight="bold")
    ax.add_patch(Circle((6.3, 3.3), 0.18, facecolor="#FACC15", edgecolor="none"))
    callouts = [
        (0.5, 7.4, "1  USB-C / Micro-USB\n    power and programming", (7.1, 7.5)),
        (0.5, 6.2, "2  Reset button", (6.7, 6.9)),
        (0.5, 5.3, "3  BOOT button (GPIO0)", (6.7, 6.4)),
        (0.5, 4.2, "4  OLED (SSD1306)", (6.6, 5.9)),
        (0.5, 2.6, "5  LoRa antenna\n    IPEX / U.FL (SMA adapter)", (6.3, 3.3)),
        (11.2, 6.4, "6  Onboard LED (GPIO2)", (9.6, 4.6)),
        (11.2, 4.8, "7  Exposed GPIO headers\n    left and right", (5.5, 4.5)),
    ]
    for x, y, text, target in callouts:
        ax.text(x, y, text, fontsize=9, color=INK, va="center")
        ax.annotate("", xy=target, xytext=(x + 3.3 if x < 5 else x - 0.2, y),
                    arrowprops=dict(arrowstyle="-", color=TEAL, lw=1))
    card(ax, 11.0, 1.4, 4.6, 2.5, fc=CARD, ec=LINE)
    ax.text(11.2, 3.5, "Datasheet record", fontsize=10, fontweight="bold", color=TEAL)
    ax.text(11.2, 2.4, "MCU: ESP32 (confirm)\nLoRa: often SX1276\nOLED: SSD1306\nRails: 3V3 / 5V USB", fontsize=8.5, color=INK, va="center")
    banner(ax, "Always verify V1 / V2 / V3: pinouts and radios differ. Do not apply 5 V signals to GPIOs.", y=0.28, fc=AMBER_S, ec=AMBER)
    save(fig, "figure-5-2-annotated-board.png")


def fig_55():
    fig, ax = canvas()
    heading(ax, "Figure 5.5 — Simple LED and button wiring on a breadboard")
    card(ax, 0.4, 2.5, 4.2, 4.6, fc="#111827", ec="#111827", r=0.15)
    ax.text(2.5, 6.5, "TTGO LoRa32", ha="center", color="white", fontsize=11, fontweight="bold")
    ax.text(2.5, 5.5, "GPIO2  LED\nGPIO0  BOOT\n3V3    GND", ha="center", color="#FDE68A", fontsize=10, va="center")
    # breadboard
    card(ax, 5.2, 2.3, 10.3, 4.9, fc="#F8FAFC", ec="#CBD5E1")
    for i in range(12):
        ax.plot([5.6, 15.1], [6.5 - i * 0.28, 6.5 - i * 0.28], color="#E2E8F0", lw=3)
    ax.text(7.2, 6.2, "GPIO2", fontsize=8, color=TEAL, fontweight="bold")
    ax.text(8.6, 5.5, "330 Ω", fontsize=8, color=INK)
    ax.add_patch(Circle((10.2, 5.3), 0.28, facecolor="#FDE68A", edgecolor=AMBER, lw=1.5))
    ax.text(10.2, 4.75, "LED", ha="center", fontsize=8, color=INK)
    ax.text(11.6, 4.6, "GND", fontsize=8, color=SLATE, fontweight="bold")
    ax.add_patch(Circle((8.0, 3.5), 0.22, facecolor="#E5E7EB", edgecolor=SLATE))
    ax.text(9.2, 3.5, "Button  →  GND", fontsize=9, color=INK, va="center")
    ax.text(6.0, 3.5, "GPIO0", fontsize=8, color="#0369A1", fontweight="bold", va="center")
    ax.text(12.4, 3.5, "INPUT_PULLUP", fontsize=8, color=MUTED, va="center")
    card(ax, 5.2, 1.15, 10.3, 0.9, fc=AMBER_S, ec=AMBER)
    ax.text(10.35, 1.6, "3.3 V logic only — do not apply 5 V signal levels to ESP32 pins.", ha="center", va="center", fontsize=10, color=AMBER, fontweight="bold")
    save(fig, "figure-5-5-led-button-breadboard.png")


def fig_61():
    fig, ax = canvas()
    heading(ax, "Figure 6.1 — Common IoT sensors used in the lab")
    sensors = [
        ("DHT22 / AM2302", "Temp + humidity", "Digital"),
        ("BME280", "Pressure, temp, RH", "I2C"),
        ("DS18B20", "Temperature probe", "1-Wire"),
        ("Soil moisture", "Soil water content", "Analogue"),
        ("BH1750", "Light (lux)", "I2C"),
        ("HC-SR04", "Distance (demo)", "Digital"),
    ]
    for i, (name, meas, iface) in enumerate(sensors):
        r, c = divmod(i, 3)
        x = 0.45 + c * 5.15
        y = 4.55 - r * 2.15
        card(ax, x, y, 4.85, 1.9, fc=CARD, ec=TEAL)
        ax.text(x + 0.25, y + 1.4, name, fontsize=12, fontweight="bold", color=INK)
        ax.text(x + 0.25, y + 0.85, meas, fontsize=10, color=MUTED)
        ax.text(x + 0.25, y + 0.35, iface, fontsize=9, color=TEAL, fontweight="bold")
    banner(ax, "Prioritise: low power  ·  stable wiring  ·  clear units and calibration  ·  small numeric payloads")
    save(fig, "figure-6-1-common-iot-sensors.png")


def fig_62():
    fig, ax = canvas()
    heading(ax, "Figure 6.2 — I2C sensor breakout connected to ESP32")
    card(ax, 0.6, 2.6, 4.6, 4.4, fc="#111827", ec="#111827", r=0.15)
    ax.text(2.9, 6.3, "TTGO LoRa32", ha="center", color="white", fontsize=12, fontweight="bold")
    ax.text(2.9, 4.8, "3V3\nGND\nGPIO21  SDA\nGPIO22  SCL", ha="center", va="center", color="#FDE68A", fontsize=11)
    card(ax, 10.6, 2.8, 4.8, 4.0, fc=TEAL_S, ec=TEAL)
    ax.text(13.0, 6.15, "BME280 / SHT3x", ha="center", fontsize=12, fontweight="bold", color=INK)
    ax.text(13.0, 4.7, "VIN / VCC\nGND\nSDA\nSCL", ha="center", va="center", fontsize=11, color=INK)
    pairs = [("3V3", "VCC", 5.6), ("GND", "GND", 4.9), ("SDA  GPIO21", "SDA", 4.2), ("SCL  GPIO22", "SCL", 3.5)]
    colors = ["#DC2626", "#111827", "#0369A1", "#0F766E"]
    for (a, b, y), c in zip(pairs, colors):
        ax.annotate("", xy=(10.6, y + 0.15), xytext=(5.2, y + 0.15),
                    arrowprops=dict(arrowstyle="-", color=c, lw=2))
        ax.text(7.9, y + 0.35, f"{a}  →  {b}", ha="center", fontsize=8, color=c)
    banner(ax, "Digital I2C: less analogue noise, often factory-calibrated. Onboard OLED uses its own pins (SCL 15, SDA 4, RST 16).")
    save(fig, "figure-6-2-i2c-sensor-esp32.png")


def fig_64():
    fig, ax = canvas()
    heading(ax, "Figure 6.4 — Temperature and humidity values on OLED")
    card(ax, 0.7, 2.4, 6.2, 4.8, fc="#111827", ec="#111827", r=0.15)
    ax.add_patch(FancyBboxPatch((1.3, 4.0), 5.0, 2.2, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor="#082F49", edgecolor="#38BDF8"))
    ax.text(3.8, 5.5, "Temp: 23.4 C", ha="center", fontsize=14, color="#E0F2FE", fontfamily="monospace")
    ax.text(3.8, 4.7, "Humidity: 55.7 %", ha="center", fontsize=14, color="#E0F2FE", fontfamily="monospace")
    ax.text(3.8, 3.0, "LoRa32 OLED", ha="center", color="white", fontsize=10)
    card(ax, 7.6, 4.5, 7.8, 2.7, fc=CARD, ec=LINE)
    ax.text(7.9, 6.7, "Serial monitor", fontsize=11, fontweight="bold", color=INK)
    ax.text(7.9, 5.6, "Temp: 23.4 C\nHumidity: 55.7 %", fontsize=12, color=TEAL, fontfamily="monospace", va="center")
    card(ax, 7.6, 1.5, 7.8, 2.6, fc=AMBER_S, ec=AMBER)
    ax.text(7.9, 3.6, "Placement", fontsize=11, fontweight="bold", color=AMBER)
    ax.text(7.9, 2.5, "Keep the sensor out of sun,\naway from breath, and off the\nboard’s own heat.", fontsize=10, color=INK, va="center")
    save(fig, "figure-6-4-temp-humidity-oled.png")


def fig_65():
    fig, ax = canvas()
    heading(ax, "Figure 6.5 — Example agricultural sensor node")
    ax.add_patch(Rectangle((0.3, 1.2), 15.4, 1.3, facecolor="#D6C7A1", edgecolor="none"))
    ax.plot([4.2, 4.2], [1.4, 6.2], color="#78350F", lw=6, solid_capstyle="round")
    card(ax, 3.15, 4.6, 2.1, 1.5, fc=CARD, ec=TEAL)
    ax.text(4.2, 5.35, "LoRa32\nnode", ha="center", va="center", fontsize=10, fontweight="bold")
    ax.plot([4.2, 4.2], [6.1, 7.15], color=SLATE, lw=2)
    ax.text(4.55, 7.0, "LoRa", fontsize=8, color=MUTED)
    card(ax, 6.3, 5.3, 2.3, 1.3, fc="white", ec=LINE)
    ax.text(7.45, 5.95, "Temp / RH\nshield", ha="center", va="center", fontsize=9)
    ax.plot([5.8, 5.8], [1.5, 4.2], color="#92400E", lw=2)
    ax.text(6.0, 2.6, "Soil\nmoisture", fontsize=8, color=MUTED)
    card(ax, 9.2, 5.6, 2.0, 1.0, fc=AMBER_S, ec=AMBER)
    ax.text(10.2, 6.1, "Light", ha="center", va="center", fontsize=10)
    card(ax, 11.8, 5.2, 2.6, 1.5, fc=SKY, ec="#0369A1")
    ax.text(13.1, 5.95, "Solar", ha="center", va="center", fontsize=11, fontweight="bold")
    banner(ax, "Keep the first LoRaWAN payload small. Add extra sensors after a reliable uplink exists.")
    save(fig, "figure-6-5-agricultural-sensor-node.png")


def fig_66():
    fig, ax = canvas()
    heading(ax, "Figure 6.6 — Neat breadboard wiring example")
    steps = [
        ("1", "Power down before wiring"),
        ("2", "Common ground"),
        ("3", "Correct voltage\n(3.3 V vs 5 V modules)"),
        ("4", "Strain relief on jumper wires"),
        ("5", "Label VCC / GND / DATA"),
    ]
    for i, (n, t) in enumerate(steps):
        y = 6.7 - i * 1.15
        card(ax, 0.45, y, 7.3, 1.0, fc=CARD, ec=TEAL)
        ax.text(0.85, y + 0.5, n, fontsize=14, fontweight="bold", color=TEAL, va="center")
        ax.text(1.6, y + 0.5, t, fontsize=11, color=INK, va="center")
    card(ax, 8.2, 2.2, 7.3, 5.2, fc="#F8FAFC", ec=LINE)
    ax.text(11.85, 6.85, "Colour and labels", ha="center", fontsize=12, fontweight="bold")
    wires = [("#DC2626", "VCC   red"), ("#111827", "GND   black"), ("#CA8A04", "DATA  yellow"), ("#0F766E", "SCL   green")]
    for i, (c, lab) in enumerate(wires):
        y = 5.8 - i * 0.7
        ax.plot([8.8, 11.2], [y, y], color=c, lw=4, solid_capstyle="round")
        ax.text(11.5, y, lab, va="center", fontsize=11, color=INK)
    ax.text(11.85, 2.7, "Short runs, gentle bends,\nno spaghetti.", ha="center", fontsize=10, color=MUTED)
    save(fig, "figure-6-6-neat-breadboard-wiring.png")


def fig_67():
    fig, ax = canvas()
    heading(ax, "Figure 6.7 — Reading sensor values on the ESP32")
    boxes = [
        (6.15, 6.55, 3.7, 0.9, "setup: Serial, OLED, sensor", TEAL_S, TEAL),
        (6.15, 5.15, 3.7, 0.9, "loop: sensor.read()", SKY, "#0369A1"),
    ]
    card(ax, 5.9, 6.55, 4.2, 0.95, fc=TEAL_S, ec=TEAL)
    ax.text(8, 7.02, "setup: Serial, OLED, sensor", ha="center", va="center", fontsize=10, fontweight="bold")
    arrow(ax, 8, 6.55, 8, 6.25)
    card(ax, 5.9, 5.2, 4.2, 0.95, fc=SKY, ec="#0369A1")
    ax.text(8, 5.67, "loop: sensor.read()", ha="center", va="center", fontsize=10, fontweight="bold")
    arrow(ax, 6.3, 5.2, 3.8, 4.15)
    arrow(ax, 9.7, 5.2, 12.2, 4.15)
    card(ax, 0.5, 2.35, 5.4, 1.8, fc=CORAL_S, ec=CORAL)
    ax.text(3.2, 3.7, "Failed (NaN / timeout)", ha="center", fontsize=10, fontweight="bold", color=CORAL)
    ax.text(3.2, 2.95, "Print error · show Error on OLED\nDo not crash", ha="center", va="center", fontsize=9, color=INK)
    card(ax, 10.1, 2.35, 5.4, 1.8, fc=TEAL_S, ec=TEAL)
    ax.text(12.8, 3.7, "Good reading", ha="center", fontsize=10, fontweight="bold", color=TEAL)
    ax.text(12.8, 2.95, "Print °C and % · show on OLED", ha="center", va="center", fontsize=9, color=INK)
    arrow(ax, 3.2, 2.35, 6.5, 1.55)
    arrow(ax, 12.8, 2.35, 9.5, 1.55)
    card(ax, 4.6, 0.95, 6.8, 0.85, fc=CARD, ec=SLATE)
    ax.text(8, 1.37, "delay 10 s, then repeat", ha="center", va="center", fontsize=10, fontweight="bold")
    save(fig, "figure-6-7-reading-sensor-values.png")


def main():
    fig_concept()
    fig_layers()
    fig_hardware()
    fig_field()
    fig_15_table()
    fig_15b()
    fig_16()
    fig_21()
    fig_22()
    fig_23()
    fig_24()
    fig_25()
    fig_26()
    fig_27()
    fig_28()
    fig_29()
    fig_31()
    fig_33()
    fig_51()
    fig_52_pinout()
    fig_52_annotated()
    fig_55()
    fig_61()
    fig_62()
    fig_64()
    fig_65()
    fig_66()
    fig_67()


if __name__ == "__main__":
    main()
