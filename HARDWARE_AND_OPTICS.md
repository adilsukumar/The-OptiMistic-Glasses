# OPTIMISTIC Smart Glasses — Hardware, Pinout & Birdbath Optics Reference

> **Project**: OPTIMISTIC (Raspberry Pi 3-powered Smart Glasses)  
> **Scope**: Verified hardware inventory, TFT wiring diagram, power/voltage rules, and birdbath optical assembly reference.

---

## 1. Hardware Inventory

| Subsystem | Component / Marking | Status | Notes |
|---|---|---|---|
| **Main Compute** | **Raspberry Pi 3 Model B V1.2** | Verified from PCB photo | Quad-core ARMv7 (`armhf`), 2.4 GHz Wi-Fi only (no 5 GHz), USB boot disabled by default in OTP (requires microSD or one-time OTP enablement) |
| **Operating System** | **Raspberry Pi OS Trixie 32-bit Desktop** (`2026-10-06-raspios-trixie-armhf.img.xz`) | Image SHA-256 verified | Non-Legacy, Debian Trixie, `armhf` |
| **Microdisplay** | **GMT020-03-SD VER:2.0** (2.0-inch TFT, `240 × 320`, `ST7789`, `SPI9` header) | Verified from PCB photo | 4-wire SPI + onboard microSD (`TF`) slot; backlight driven internally from `VCC` |
| **Camera** | **CSI Ribbon Camera** (connected to Pi 3 `CAMERA` port) | Physically connected (observed in photo); software detection pending boot | Planned for hand gesture & Indian Sign Language recognition |
| **Optics (Birdbath)** | **Convex lens + Concave mirror + Transparent acrylic glass** | Physical optical assembly | Passive optics (no software drivers required); requires display orientation/mirroring calibration |
| **Microphone & Audio** | Microphone + TTS output | Pending hardware details & live Pi inspection | Planned for voice commands and spoken responses |
| **Power Supply** | 5V microUSB (`PWR IN`), 2A–2.5A recommended | Required | Red `PWR` LED must stay solid; undervoltage causes Wi-Fi drops/resets |

---

## 2. TFT Display Specifications & Voltage Rules (`GMT020-03-SD VER:2.0`)

* **PCB Silkscreen**: `GMT020-03-SD VER:2.0` | `2.0"TFT 240*320 IC:ST7789`
* **Header**: `SPI9` (9-pin header, numbered `1` at bottom to `9` at top)
* **Backlight (`BL`/`LED`)**: No separate pin on the `SPI9` header; powered internally from `VCC` via `R1` (`5R1`) / `Q1`.
* **CRITICAL `S1` Solder Jumper Rule**:
  * Silkscreen next to `S1` reads: **`3.3V供电时请短接S1`** (*"Short `S1` when powering with `3.3V`"*).
  * **`S1` is currently OPEN** on the PCB:
    * Connect `VCC` to **5V** (Pi **Pin 2** or **Pin 4**).
    * Connect **all SPI logic pins** (`SCL`, `SDA`, `RST`, `DC`, `CS`) **only to 3.3V Raspberry Pi GPIO pins**—never apply 5V to any GPIO pin.
    * *(Only connect `VCC` to `3.3V` if you solder-short `S1` first.)*

---

## 3. Verified Wiring Table (`SPI9` → Raspberry Pi 3 40-Pin Header)

| TFT Pin # | TFT Label | Pi 3 Physical Pin | Pi 3 GPIO / Function | Jumper Color (Current Build) | Purpose |
|---|---|---|---|---|---|
| **1** | `GND` | **Pin 6** | `GND` | Black | Common Ground |
| **2** | `VCC` | **Pin 2** | `5V` | Red | Module & Backlight Power (`S1` open) |
| **3** | `SCL` | **Pin 23** | `GPIO 11` (`SPI0 SCLK`) | Orange | SPI Clock |
| **4** | `SDA` | **Pin 19** | `GPIO 10` (`SPI0 MOSI`) | Yellow | SPI Data In (MOSI) |
| **5** | `RST` | **Pin 18** | `GPIO 24` | Green | Display Hardware Reset (Active Low) |
| **6** | `DC` | **Pin 22** | `GPIO 25` | Purple | Data / Command Select |
| **7** | `CS` | **Pin 24** | `GPIO 8` (`SPI0 CE0`) | White/Grey | ST7789 Display Chip Select |
| **8** | `CS-TF` | *Unconnected* | — | — | Onboard microSD CS (kept separate/unused) |
| **9** | `OUT` | *Unconnected* | — | — | Onboard microSD `MISO` (kept separate/unused) |

---

## 4. Pinout & Wiring Diagram (ASCII)

```text
GMT020-03-SD VER:2.0 (SPI9)              Raspberry Pi 3 Model B V1.2 (40-Pin Header)
===========================              ===========================================
  9. OUT    (unused)                         [Pin 1: 3.3V]    [Pin 2: 5V]      <--- 2. VCC (Red)
  8. CS-TF  (unused)                         [Pin 3: GPIO2]   [Pin 4: 5V]
  7. CS     (White/Grey) ------------------> [Pin 5: GPIO3]   [Pin 6: GND]     <--- 1. GND (Black)
  6. DC     (Purple)     ------------------>      ...              ...
  5. RST    (Green)      ------------------> [Pin 17: 3.3V]   [Pin 18: GPIO24] <--- 5. RST (Green)
  4. SDA    (Yellow)     ------------------> [Pin 19: GPIO10] [Pin 20: GND]
  3. SCL    (Orange)     ------------------> [Pin 21: GPIO9]  [Pin 22: GPIO25] <--- 6. DC  (Purple)
  2. VCC    (Red)        ------------------> [Pin 23: GPIO11] [Pin 24: GPIO8]  <--- 7. CS  (White/Grey)
  1. GND    (Black)      ------------------>      ...              ...
                                               (MOSI=Pin19, SCLK=Pin23, CE0=Pin24)
```

---

## 5. Birdbath Optical Assembly (Smart Glasses HUD)

The **birdbath optics** project the 2.0-inch TFT microdisplay into the wearer's field of view while keeping the real world visible through the transparent acrylic combiner:

```text
        +---------------------------+
        |  2.0" ST7789 TFT (240x320)|   <-- Light source / HUD UI
        +-------------+-------------+
                      |  (Image rays)
                      v
              ( Convex Lens )           <-- Magnifies & collimates image
                      |
                      v
        \                             /
         \     Transparent Acrylic   /  <-- Combiner / Beam-splitter (~45 deg)
          \    (passes real world)  /       Reflects HUD toward eye while
           \                       /        transmitting ambient view
            \                     /
             \         ^         /
              \        |        /
     Eye  <----========+========--------  Real-World Scene
                       |
                       v
              [ Concave Mirror ]        <-- Reflects & focuses virtual image
```

### Software & UI Implications for Birdbath Optics
1. **High-Contrast Dark UI**: Use a pure black (`#000000`) background with bright high-contrast text/icons (`#FFFFFF`, `#00E5FF`, `#00FF88`) so only active HUD elements reflect onto the acrylic combiner and the real-world view stays unobstructed.
2. **Large Typography & Minimal Clutter**: Because the convex lens + concave mirror magnify the `240 × 320` panel, keep text concise and icons large and crisp.
3. **Orientation & Mirroring**: Reflections in the birdbath path can flip the image horizontally or vertically depending on final mounting angle. The ST7789 display module must expose configurable **rotation (`0° / 90° / 180° / 270°`)** and **horizontal/vertical mirror flip** in software so text reads correctly to the eye.

---

## 6. Pending Hardware & Software Verification

* **Boot media**: Raspberry Pi 3B V1.2 requires a microSD card (directly or for one-time `program_usb_boot_mode=1` / `bootcode.bin` to enable USB pendrive boot).
* **Live Pi 3 checks (pending first boot + SSH)**: `cat /proc/device-tree/model`, `uname -a`, `vcgencmd get_throttled`, `ls /dev/spidev*`, camera detection (`rpicam-hello --list-cameras`), audio/mic detection (`arecord -l`).
* **Display test (pending SPI enablement)**: ST7789 `240 × 320` initialization, RGB color bars, portrait/landscape rotation, and optical mirror-flip test.
