# Technische Daten

## Gerät

| | |
|---|---|
| Format | Schlüsselanhänger, 31 mm |
| Stromversorgung | Knopfzelle CR2032 |
| Funk | Bluetooth Low Energy (Nordic nRF52832) |
| Speicher | 2 MB Flash für Datenlogger und Firmware-Updates |
| Firmware | Zephyr / nRF Connect SDK, Update per Bluetooth ([Firmware](firmware.md)) |
| Gerätename | `phyphox:mini` und Kennung, z. B. `phyphox:mini A19` |

## Sensoren

| Sensor | Misst | Bereich und Rate |
|---|---|---|
| **LSM6DSR** (ST) | Beschleunigung, Drehrate | ±2, ±4, ±8, ±16 g · ±125 bis ±4000 °/s · 12,5 bis 6667 Hz |
| **BMP581** (Bosch) | Luftdruck, Temperatur | bis etwa 500 Messungen pro Sekunde |
| **HDC1080** (TI) | Temperatur, relative Luftfeuchtigkeit | eine Messung alle 0,3 s oder seltener |
| **STCC4** (Sensirion) | CO₂ | eine Messung pro Sekunde oder seltener |

Die tatsächliche Abtastrate des LSM6DSR weicht um einige Prozent von der Nennrate ab. phyphox rechnet mit
den Zeitstempeln, die das Gerät mitschickt.

## Datenlogger

| Betriebsart | Inhalt | Kapazität |
|---|---|---|
| Umwelt | CO₂, Temperatur, Feuchte, Druck in festem Intervall (Standard 5 min) | bis 158 340 Datensätze, beim Standardintervall über ein Jahr |
| Bewegung | Beschleunigung und/oder Drehrate, 12,5 bis 208 Hz | etwa 10 min bei 208 Hz mit beiden Sensoren |

Der Logger zeichnet auf, solange kein Smartphone verbunden ist. Ausgelesen wird mit phyphox.

## Stromverbrauch

Gemessen mit dem Nordic Power Profiler Kit II bei 3,0 V, Firmware 2.0.0. Laufzeit gerechnet mit 220 mAh.

| Zustand | Mittlerer Strom | Laufzeit (gerechnet) |
|---|---|---|
| Ruhezustand (wartet auf Verbindung) | 12,8 µA | etwa 2 Jahre |
| Datenlogger, alle Sensoren, alle 5 min | etwa 16 µA | etwa 1,6 Jahre |
| Verbunden, keine Messung | 17,4 µA | – |
| Temperatur und Feuchte, 1 Messung/s | 28,8 µA | – |
| CO₂, 1 Messung/s | 0,93 mA | etwa 10 Tage Dauermessung |
| Bewegung, 104 Hz | 1,5 mA | etwa 6 Tage Dauermessung |
| Bewegung, 6667 Hz | 5,1 mA | etwa 2 Tage Dauermessung |
| Luftdruck, Standard (etwa 500/s) | 1,7 mA | etwa 5 Tage Dauermessung |

Selbstentladung und der Kapazitätsverlust der Knopfzelle bei Stromspitzen sind nicht berücksichtigt.

## Für Entwickler

- **Bluetooth-Schnittstelle:** maschinenlesbar in
  [phyfob-interface.yaml](https://github.com/Dorsel89/phyphox-mini-firmware/blob/main/phyfob-interface.yaml),
  daraus erzeugt die [BLE-Seite der Firmware-Doku](https://dorsel89.github.io/phyphox-mini-firmware/ble-schnittstelle/).
- **Wichtig für eigene Skripte:** Das Gerät sendet erst, wenn `0x01` auf die Characteristic
  `cddf0004-30f7-4671-8b43-5e40ba53514a` geschrieben wurde. phyphox macht das beim Start einer Messung.
- **Firmware-Doku:** [dorsel89.github.io/phyphox-mini-firmware](https://dorsel89.github.io/phyphox-mini-firmware/)
