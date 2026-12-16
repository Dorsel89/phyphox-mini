# Specifications

## Device

| | |
|---|---|
| Form factor | key fob, 31 mm |
| Power | CR2032 coin cell |
| Radio | Bluetooth Low Energy (Nordic nRF52832) |
| Memory | 2 MB flash for the data logger and firmware updates |
| Firmware | Zephyr / nRF Connect SDK, updates over Bluetooth ([Firmware](firmware.md)) |
| Device name | `phyphox:mini` plus an ID, e.g. `phyphox:mini A19` |

## Sensors

| Sensor | Measures | Range and rate |
|---|---|---|
| **LSM6DSR** (ST) | acceleration, rotation rate | ±2, ±4, ±8, ±16 g · ±125 to ±4000 °/s · 12.5 to 6667 Hz |
| **BMP581** (Bosch) | air pressure, temperature | up to about 500 readings per second |
| **HDC1080** (TI) | temperature, relative humidity | one reading every 0.3 s or less often |
| **STCC4** (Sensirion) | CO₂ | one reading per second or less often |

The actual sampling rate of the LSM6DSR differs from the nominal rate by a few percent. phyphox uses the
time stamps the device sends.

## Data logger

| Mode | Content | Capacity |
|---|---|---|
| Environment | CO₂, temperature, humidity, pressure at a fixed interval (default 5 min) | up to 158,340 records, more than a year at the default interval |
| Motion | acceleration and/or rotation rate, 12.5 to 208 Hz | about 10 min at 208 Hz with both sensors |

The logger records while no phone is connected. Read it out with phyphox.

## Power consumption

Measured with the Nordic Power Profiler Kit II at 3.0 V, firmware 2.0.0. Battery life calculated with 220 mAh.

| State | Mean current | Battery life (calculated) |
|---|---|---|
| Idle (waiting for a connection) | 12.8 µA | about 2 years |
| Data logger, all sensors, every 5 min | about 16 µA | about 1.6 years |
| Connected, no measurement | 17.4 µA | – |
| Temperature and humidity, 1 reading/s | 28.8 µA | – |
| CO₂, 1 reading/s | 0.93 mA | about 10 days of continuous measurement |
| Motion, 104 Hz | 1.5 mA | about 6 days of continuous measurement |
| Motion, 6667 Hz | 5.1 mA | about 2 days of continuous measurement |
| Air pressure, default (about 500/s) | 1.7 mA | about 5 days of continuous measurement |

Self-discharge and the capacity loss of a coin cell under current peaks are not included.

## For developers

- **Bluetooth interface:** machine-readable in
  [phyfob-interface.yaml](https://github.com/Dorsel89/phyphox-mini-firmware/blob/main/phyfob-interface.yaml),
  rendered on the [BLE page of the firmware docs](https://dorsel89.github.io/phyphox-mini-firmware/ble-schnittstelle/) (German).
- **Important for your own scripts:** the device sends nothing until `0x01` is written to the characteristic
  `cddf0004-30f7-4671-8b43-5e40ba53514a`. phyphox does this when a measurement starts.
- **Firmware documentation** (German): [dorsel89.github.io/phyphox-mini-firmware](https://dorsel89.github.io/phyphox-mini-firmware/)
