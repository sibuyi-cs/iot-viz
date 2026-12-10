"""Redraw Figure 7.2 with the Adafruit SSD1306 OLED libraries."""
import importlib.util

spec = importlib.util.spec_from_file_location(
    "fig", r"C:\Users\student\Desktop\IoT-viz\scripts\fill_missing_docx_figures.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

d_font = mod.font
im, d = mod.canvas("Figure 7.2 — Library Manager showing TTN_esp32 installed")
mod.box(d, (80, 140, 1520, 780), mod.WHITE, mod.LINE, r=12)
d.rectangle((80, 140, 1520, 200), fill=(30, 41, 59))
d.text((110, 155), "Arduino IDE  ·  Library Manager", font=d_font(22, True), fill=mod.WHITE)
d.text((110, 220), "Search: Adafruit SSD1306", font=d_font(22), fill=mod.INK)
mod.box(d, (110, 270, 1480, 390), mod.TEAL_S, mod.TEAL)
d.text((140, 290), "TTN_esp32", font=d_font(24, True), fill=mod.INK)
d.text((140, 330), "Installed  ·  OTAA join and uplinks", font=d_font(18), fill=mod.MUTED)
mod.box(d, (110, 410, 1480, 530), mod.WHITE, mod.TEAL, w=1)
d.text((140, 430), "Adafruit SSD1306", font=d_font(24, True), fill=mod.INK)
d.text((140, 470), "Installed  ·  with Adafruit GFX. Wire.h is in the ESP32 core.", font=d_font(18), fill=mod.MUTED)
mod.box(d, (110, 550, 1480, 660), mod.WHITE, mod.LINE, w=1)
d.text((140, 575), "Adafruit GFX Library", font=d_font(24, True), fill=mod.INK)
d.text((140, 615), "Installed  ·  required by Adafruit_SSD1306", font=d_font(18), fill=mod.MUTED)
out = mod.OUT / "figure-7-2.png"
im.save(out, "PNG")
print(out)
