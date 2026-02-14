#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pi Clock - Display Raspberry Pi system time on DFRobot RGBLCD1602.

Wiring (LCD → Raspberry Pi 3):
  VCC → Pin 2 (5V) or Pin 1 (3.3V)
  GND → Pin 6 (GND)
  SDA → Pin 3 (GPIO 2 - I2C SDA)
  SCL → Pin 5 (GPIO 3 - I2C SCL)
"""
import os
import sys
import time
from datetime import datetime

_script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _script_dir)
from DFRobot_RGBLCD1602_smbus import DFRobot_RGBLCD1602

# RGB address - change if your module is different:
# V1.0 = 0x60, V1.1 = 0x6B, V2.0 = 0x2D
RGB_ADDR = 0x2D  # V2.0 (detected on i2cdetect)


def main():
    try:
        lcd = DFRobot_RGBLCD1602(rgb_addr=RGB_ADDR, col=16, row=2)
    except (OSError, ImportError) as e:
        print(f"LCD init failed: {e}")
        print("Check wiring and I2C. Run: sudo raspi-config → Interface Options → I2C → Enable")
        print("Install smbus: sudo apt install python3-smbus")
        sys.exit(1)

    # White backlight
    lcd.set_RGB(255, 255, 255)
    lcd.no_cursor()

    try:
        while True:
            now = datetime.now()
            date_str = now.strftime("%a %b %d %Y")  # e.g. "Fri Feb 13 2025"
            time_str = now.strftime("%I:%M:%S %p")  # 12-hour with seconds

            lcd.set_cursor(0, 0)
            lcd.print_out(date_str[:16].ljust(16))
            lcd.set_cursor(0, 1)
            lcd.print_out(time_str[:16].ljust(16))

            time.sleep(1)
    except KeyboardInterrupt:
        lcd.clear()
        lcd.close_backlight()
        print("\nClock stopped.")


if __name__ == "__main__":
    main()
