# IoT visual pack

Diagrams for the LoRaWAN teaching sequence: concept, radio, Dragino gateway, TTGO LoRa32, and sensors.

Open `index.html` in a browser to view every figure. Regenerate with:

```bash
python scripts/generate_figures.py
```

Airtime and range on Figure 2.6 are relative teaching units (SF7 = 1), not datasheet airtimes. Regional bands are the usual plans; confirm the legal band for the campus. The TTGO pinout is the common V1-style map — check the board revision before wiring.

## Figures

| File | Section |
| --- | --- |
| `assets/iot-concept-diagram.png` | Things → Network → Cloud / Server → User |
| `assets/iot-layered-architecture.png` | Perception, network, middleware, application |
| `assets/iot-hardware-icons.png` | Sensor → ESP32 → Dragino → server |
| `assets/iot-field-deployment.png` | Farm weather-station layout |
| `assets/figure-1-5-wireless-iot-comparison.png` | Wi-Fi, BLE, cellular, LoRaWAN |
| `assets/figure-1-5b-wireless-iot-clusters.png` | Throughput × range clusters |
| `assets/figure-1-6-end-to-end-architecture.png` | LoRa32 → LoRaWAN → Dragino → TTN → Node-RED → dashboard |
| `assets/figure-2-1-lora-chirp-spreading.png` | Chirp spread spectrum |
| `assets/figure-2-2-lora-vs-lorawan.png` | PHY vs MAC / network |
| `assets/figure-2-3-lorawan-architecture.png` | End device through join server |
| `assets/figure-2-4-message-path.png` | Encrypted path; gateway does not decrypt |
| `assets/figure-2-5-regional-frequency-plans.png` | EU868, US915, AU915, AS923, IN865 |
| `assets/figure-2-6-spreading-factor-airtime.png` | SF, bandwidth, transmit power |
| `assets/figure-2-7-class-a-rx-timing.png` | Class A RX1 / RX2 |
| `assets/figure-2-8-otaa-join-sequence.png` | OTAA vs ABP |
| `assets/figure-2-9-uplink-packet-structure.png` | MHDR through MIC |
| `assets/figure-3-1-dragino-gateway-labelled.png` | Antenna, LEDs, PWR, Ethernet, USB, toggle |
| `assets/figure-3-3-classroom-bench-layout.png` | Bench layout and join-test distance |
| `assets/figure-5-1-esp32-family-overview.png` | Classic ESP32 vs ESP32-S3 |
| `assets/figure-5-2-ttgo-pinout.png` | TTGO LoRa32 pinout |
| `assets/figure-5-2-annotated-board.png` | USB, Reset, BOOT, OLED, IPEX, LED, headers |
| `assets/figure-5-5-led-button-breadboard.png` | GPIO2 LED, GPIO0 button |
| `assets/figure-6-1-common-iot-sensors.png` | Lab sensor set |
| `assets/figure-6-2-i2c-sensor-esp32.png` | BME280 / SHT3x on GPIO21 / GPIO22 |
| `assets/figure-6-4-temp-humidity-oled.png` | °C and % on OLED and Serial |
| `assets/figure-6-5-agricultural-sensor-node.png` | Field node schematic |
| `assets/figure-6-6-neat-breadboard-wiring.png` | Wiring checklist |
| `assets/figure-6-7-reading-sensor-values.png` | Read loop with failure handling |

## Data files

- `assets/figure-2-9-uplink-packet-structure.json`
- `assets/figure-5-2-lora32-pinout.json`
- `assets/figure-6-7-sensor-read-pseudocode.txt`

## Programme defaults

Compact binary payload on **fPort 2**, every few minutes, **Class A**, **OTAA**. External I2C on the TTGO-style board uses **SDA GPIO21** and **SCL GPIO22**. Onboard OLED uses SCL 15, SDA 4, RST 16. LoRa: IRQ 26, MOSI 27, RST 14, MISO 19, CS 18, SCK 5. LED is GPIO2. BOOT is GPIO0.
