#!/bin/bash
# Run the Pi clock on DFRobot RGBLCD1602
cd "$(dirname "$0")"
exec python3 pi_clock.py
