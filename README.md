# Raspberry Pi 3 Clock

A simple clock that shows the system date and time on a **DFRobot RGBLCD1602** 16×2 I2C LCD with RGB backlight. Designed for Raspberry Pi 3 (and works on Pi 4/5). Uses the Pi’s I2C bus and **smbus** only—no WiringPi.

## What it does

- **Line 1:** Date in the form `Fri Feb 13 2025`
- **Line 2:** Time in 12-hour format with seconds, e.g. `02:30:45 PM`
- Updates every second
- White RGB backlight (configurable in code)
- Stop with **Ctrl+C**; backlight turns off and display clears on exit

## Hardware

- **Raspberry Pi** (3, 4, or 5)
- **DFRobot RGBLCD1602** (16×2, I2C, RGB backlight). Tested with **V2.0** (I2C address `0x2D`); V1.0 / V1.1 use different addresses (see below).

### Wiring (LCD → Pi GPIO header)

| LCD pin | Pi pin        | Notes              |
|---------|---------------|--------------------|
| VCC     | Pin 1 (3.3V) or Pin 2 (5V) | Power              |
| GND     | Pin 6 (GND)   | Ground             |
| SDA     | Pin 3 (GPIO 2, I2C SDA) | Data               |
| SCL     | Pin 5 (GPIO 3, I2C SCL) | Clock              |

Double-check SDA/SCL; swapping them often causes I2C errors.

---

## Setup (from a clean system)

Assumes a fresh Raspberry Pi OS (or similar) with no extra packages installed yet.

### 1. Clone the repo

```bash
git clone git@github.com:jasonwaseq/Raspberry-Pi-3-Clock.git
cd Raspberry-Pi-3-Clock
```

### 2. Enable I2C

```bash
sudo raspi-config
```

- **Interface Options** → **I2C** → **Yes** to enable the ARM I2C interface.
- Reboot when prompted (or run `sudo reboot`).

### 3. Install Python and I2C dependency

```bash
sudo apt update
sudo apt install -y python3 python3-smbus
```

- `python3` – to run the script (often already installed).
- `python3-smbus` – I2C access from Python; required for this project.

### 4. (Optional) Allow I2C without sudo

To run the clock without `sudo`:

```bash
sudo usermod -aG i2c $USER
```

Log out and back in (or reboot) for the group change to apply.

### 5. Check the LCD on I2C (optional)

```bash
sudo i2cdetect -y 1
```

You should see something at **0x3e** (LCD) and, for RGB backlight, **0x2d** (V2.0), **0x60** (V1.0), or **0x6b** (V1.1). If you use a different module version, set `RGB_ADDR` in `pi_clock.py` to match (see “Different LCD module version” below).

---

## Run the clock

From the repo directory:

```bash
chmod +x run_clock.sh
./run_clock.sh
```

Or run the script directly:

```bash
python3 pi_clock.py
```

Stop with **Ctrl+C**.

---

## Different LCD module version

This repo is set up for the **V2.0** RGB module (address **0x2D**). If you have another version, edit `pi_clock.py` and set `RGB_ADDR`:

- **V1.0:** `RGB_ADDR = 0x60`
- **V1.1:** `RGB_ADDR = 0x6B`
- **V2.0:** `RGB_ADDR = 0x2D` (default in this repo)

Use the address you see for the RGB device in `i2cdetect -y 1`.

---

## Troubleshooting

| Symptom | What to do |
|--------|------------|
| `LCD init failed: [Errno 5] Input/output error` | Enable I2C in `raspi-config`, check wiring (especially SDA/SCL), and set `RGB_ADDR` to the address shown by `i2cdetect` for your backlight. |
| `ImportError: Install smbus...` | Run `sudo apt install python3-smbus`. |
| Permission denied on `/dev/i2c-*` | Add your user to the `i2c` group: `sudo usermod -aG i2c $USER`, then log out and back in. |
| Nothing on I2C at 0x3e / 0x2d | Check power and wiring; try another I2C bus (e.g. on Pi 5, GPIO I2C is often bus `6`: `sudo i2cdetect -y 6`). If using bus 6, pass `bus_num=6` when creating `DFRobot_RGBLCD1602` in `pi_clock.py`. |

---

## License

Use and modify as you like. Driver logic is adapted from DFRobot’s RGBLCD1602 examples; see their repo for original source.
