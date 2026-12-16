# Firmware

<div class="grid cards" markdown>

-   <span class="big">2.1.0</span> **Aktuelle Version**

    ---

    Die neue Firmware v2: größerer Datenlogger mit Uhrzeit, Batteriestand, Selbsttest nach Updates.

    [:material-download: Release 2.1.0](https://github.com/Dorsel89/phyphox-mini-firmware/releases/tag/v2.1.0){ .md-button .md-button--primary }

-   :material-cellphone-arrow-down:{ .lg } **Update per Smartphone**

    ---

    Mit der App nRF Connect, in etwa zwei Minuten. Gerätename und gespeicherte Messwerte bleiben erhalten.

    [:material-book-open-variant: Bebilderte Anleitung](https://dorsel89.github.io/phyphox-mini-firmware/firmware-update-nrfconnect/){ .md-button }

</div>

## Welche Version hat mein Gerät?

Die App **nRF Connect** zeigt sie nach dem Verbinden unter *Device Information → Firmware Revision String*.

!!! warning "Von 1.x auf 2.x nur per Kabel"
    Ein Gerät mit Firmware **1.x** lässt sich nicht per Bluetooth auf **2.x** bringen. Dafür braucht es einmal ein
    Programmiergerät (SWD, z. B. J-Link); danach gehen Updates wieder per Bluetooth. Wer kein Programmiergerät hat,
    bleibt bei 1.x und aktualisiert per Bluetooth auf
    [Version 1.2.0](https://github.com/Dorsel89/phyphox-mini-firmware/releases/tag/v1.2.0).
    Bei Fragen hilft [tools@phyphox.org](mailto:tools@phyphox.org).

## Quellcode und Dokumentation

- [Firmware auf GitHub](https://github.com/Dorsel89/phyphox-mini-firmware) · [alle Releases](https://github.com/Dorsel89/phyphox-mini-firmware/releases)
- [Firmware-Dokumentation](https://dorsel89.github.io/phyphox-mini-firmware/): Aufbau, Module, Bauen und Flashen, Bluetooth-Schnittstelle
- [Experimente auf GitHub](https://github.com/Dorsel89/phyphox-mini-experiments/tree/rework)
