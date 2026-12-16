# Firmware

<div class="grid cards" markdown>

-   <span class="big">2.1.0</span> **Current version**

    ---

    The new firmware v2: larger data logger with time of day, battery level, self-test after updates.

    [:material-download: Release 2.1.0](https://github.com/Dorsel89/phyphox-mini-firmware/releases/tag/v2.1.0){ .md-button .md-button--primary }

-   :material-cellphone-arrow-down:{ .lg } **Update with a smartphone**

    ---

    With the app nRF Connect, in about two minutes. The device name and stored readings are kept.

    [:material-book-open-variant: Step-by-step guide](https://dorsel89.github.io/phyphox-mini-firmware/firmware-update-nrfconnect/){ .md-button } (German)

</div>

## Which version does my device have?

After connecting, the app **nRF Connect** shows it under *Device Information → Firmware Revision String*.

!!! warning "From 1.x to 2.x only with a cable"
    A device with firmware **1.x** cannot be updated to **2.x** over Bluetooth. It needs a programmer
    (SWD, e.g. J-Link) once; after that, updates work over Bluetooth again. Without a programmer, stay on 1.x
    and update over Bluetooth to
    [version 1.2.0](https://github.com/Dorsel89/phyphox-mini-firmware/releases/tag/v1.2.0).
    Questions: [tools@phyphox.org](mailto:tools@phyphox.org).

## Source code and documentation

- [Firmware on GitHub](https://github.com/Dorsel89/phyphox-mini-firmware) · [all releases](https://github.com/Dorsel89/phyphox-mini-firmware/releases)
- [Firmware documentation](https://dorsel89.github.io/phyphox-mini-firmware/) (German): structure, modules, building and flashing, Bluetooth interface
- [Experiments on GitHub](https://github.com/Dorsel89/phyphox-mini-experiments/tree/rework)
