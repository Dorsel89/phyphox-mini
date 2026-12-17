"""Generate the images and the experiment pages of the phyphox:mini product page.

Run locally from anywhere:  python tools/build_assets.py [--booklet]

The sources live in the surrounding phyphox-tools folder (photos, experiment
icons, the phyphox experiments, the booklet), which is not part of this
repository. The outputs are written into docs/ and committed, so the GitHub
workflow only has to run mkdocs.

Outputs:
  docs/assets/img/phyphox-mini.webp             hero photo (transparent)
  docs/assets/img/board-<lang>-<light|dark>.webp labelled board, de/en, black/white text
  docs/assets/icons/<experiment>.png            experiment icons
  docs/assets/qr/<experiment>.svg               QR codes that open the experiment in phyphox
  docs/assets/downloads/phyphox-mini-heft.pdf   booklet, only with --booklet (not on the page
                                                until the final print version is ready)
  docs/experiments.de.md, docs/experiments.en.md
"""

import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import qrcode
import qrcode.image.svg
from PIL import Image, ImageDraw, ImageFont

PAGE = Path(__file__).resolve().parents[1]
TOOLS = PAGE.parents[1]                      # .../phyphox-tools
DOCS = PAGE / "docs"
ASSETS = DOCS / "assets"

PHOTOS = TOOLS / "Fotos" / "phyphox_mini"
ICONS = TOOLS / "icons_generator"
EXPERIMENTS = TOOLS / "phyphox_phyfob_experiments"
BOOKLET = TOOLS / "phyphox_mini_pixie" / "magazin" / "build" / "magazin-vorschau.pdf"

# Where phyphox loads the experiments from. Change the branch here when the
# experiments repository merges rework into main.
EXPERIMENTS_REPO = "Dorsel89/phyphox-mini-experiments"
EXPERIMENTS_BRANCH = "rework"
RAW = f"raw.githubusercontent.com/{EXPERIMENTS_REPO}/{EXPERIMENTS_BRANCH}"

# Order and headings of the experiment page. The keys are the English
# categories in the experiment files (see CLAUDE.md of phyphox-tools).
CATEGORIES = [
    ("phyphox:mini raw sensor", "Sensoren", "Sensors",
     "Die Messwerte eines Sensors direkt anzeigen.", "Show the readings of one sensor."),
    ("phyphox:mini experiments", "Experimente", "Experiments",
     "Fertige Versuche mit Auswertung.", "Ready-made experiments with analysis."),
    ("phyphox:mini tools", "Werkzeuge", "Tools",
     "Datenlogger auslesen, Spektren, mehrere Geräte.", "Read out the data logger, spectra, several devices."),
    ("phyphox:mini settings", "Einstellungen", "Settings",
     "Datenlogger einrichten, Name ändern, CO₂-Sensor kalibrieren.",
     "Set up the data logger, rename the device, calibrate the CO₂ sensor."),
]

# Descriptions for the page where the one in the experiment file is too
# technical for teachers (de, en). The experiment files stay untouched.
DESCRIPTIONS = {
    "BMP581_Pressure": ("Luftdruck und Temperatur, zum Beispiel im Fahrstuhl oder im Treppenhaus.",
                        "Air pressure and temperature, for example in an elevator or a staircase."),
    "IMU_lsm6dsr_float": ("Beschleunigung in m/s² und Drehrate in °/s auf allen drei Achsen. "
                          "Der Einstieg für Bewegungsexperimente.",
                          "Acceleration in m/s² and rotation rate in °/s on all three axes. "
                          "The starting point for motion experiments."),
    "IMU_lsm6dsr_int": ("Beschleunigung mit 6667 Messungen pro Sekunde, für schnelle Vorgänge wie Stöße "
                        "und Schwingungen.",
                        "Acceleration at 6667 readings per second, for fast events such as collisions "
                        "and vibrations."),
    "IMU_lsm6dsr_int_ios": ("Beschleunigung mit 6667 Messungen pro Sekunde, für schnelle Vorgänge wie Stöße "
                            "und Schwingungen.",
                            "Acceleration at 6667 readings per second, for fast events such as collisions "
                            "and vibrations."),
    "IMU_lsm6dsr_int_FFT": ("Beschleunigung mit 6667 Messungen pro Sekunde und ihr Frequenzspektrum. "
                            "Zeigt die stärkste Frequenz, etwa einer Schwingung oder eines Motors.",
                            "Acceleration at 6667 readings per second and its frequency spectrum. "
                            "Shows the dominant frequency, e.g. of a vibration or a motor."),
    "STCC4": ("CO₂-Gehalt der Luft, dazu Temperatur und Luftfeuchtigkeit.",
              "CO₂ level of the air, plus temperature and humidity."),
    "Temp_Humidity_Pressure_Co2": ("Alle Umweltsensoren auf einmal: CO₂, Temperatur, Luftfeuchtigkeit "
                                   "und Luftdruck.",
                                   "All environmental sensors at once: CO₂, temperature, humidity "
                                   "and air pressure."),
    "frisbee": ("Drehrate und Beschleunigung einer fliegenden Frisbee.",
                "Rotation rate and acceleration of a flying frisbee."),
}

# Experiments that need something the page should say.
NOTES = {
    "Coupled_Pendulum_2x": ("Braucht zwei phyphox:mini.", "Needs two phyphox:mini."),
    "Pressure_2_Sensors": ("Braucht zwei phyphox:mini.", "Needs two phyphox:mini."),
    "IMU_lsm6dsr_int": ("Für Android.", "For Android."),
    "IMU_lsm6dsr_int_ios": ("Für iOS.", "For iOS."),
    "Set_Device_Name": ("Nur für Firmware 2.x.", "Firmware 2.x only."),
}


# --------------------------------------------------------------------------- photos

def save_webp(img, path, width=None, height=None):
    img = img.copy()
    if width or height:
        w, h = img.size
        scale = min((width or w) / w, (height or h) / h)
        img = img.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "WEBP", quality=88, method=6)
    print(f"  {path.relative_to(PAGE)}  {img.size[0]}x{img.size[1]}  {path.stat().st_size // 1024} KB")


def hero():
    img = Image.open(PHOTOS / "phyphox_mini_freigestellt.png").convert("RGBA")
    img = img.crop(img.getchannel("A").getbbox())
    save_webp(img, ASSETS / "img" / "phyphox-mini.webp", height=900)


# Label lines of the labelled photo (pixel rows in the 3313 x 3461 original,
# measured from the text pixels). CO₂ is the same in both languages and stays.
LABEL_X = 2004
LABEL_LINES = [(1106, 1230, "Air pressure"),
               (2415, 2568, "Acceleration"),
               (2613, 2736, "Rotation rate"),
               (2950, 3097, "Temperature"),
               (3142, 3296, "Humidity")]
LABEL_FONT = Path("C:/Windows/Fonts/verdana.ttf")   # matches the original lettering
LABEL_SIZE = 154


def english_labels(img, color):
    """Replace the German labels of the labelled photo with English ones."""
    img = img.copy()
    pixels = img.load()
    w, _ = img.size
    font = ImageFont.truetype(str(LABEL_FONT), LABEL_SIZE)
    draw = ImageDraw.Draw(img)
    for top, bottom, text in LABEL_LINES:
        for y in range(top - 8, bottom + 8):
            for x in range(LABEL_X - 15, w):
                pixels[x, y] = (0, 0, 0, 0)
        # top of the capital letters at the top of the original line
        _, y0, _, _ = font.getbbox(text)
        draw.text((LABEL_X + 13, top - y0), text, font=font, fill=color)
    return img


def board():
    for mode, name, color in (("light", "schwarz", (0, 0, 0, 255)), ("dark", "weiss", (255, 255, 255, 255))):
        img = Image.open(PHOTOS / f"phyphox_mini_beschriftung_{name}.png").convert("RGBA")
        save_webp(img, ASSETS / "img" / f"board-de-{mode}.webp", width=900)
        save_webp(english_labels(img, color), ASSETS / "img" / f"board-en-{mode}.webp", width=900)


# --------------------------------------------------------------------------- experiments

def tracked_experiments():
    """Experiment files that are committed in the experiments repository."""
    out = subprocess.run(["git", "-C", str(EXPERIMENTS), "ls-files", "*.phyphox"],
                         capture_output=True, text=True, check=True).stdout
    return sorted(EXPERIMENTS / f for f in out.split() if "/" not in f)


def text_of(node, tag):
    return " ".join((node.findtext(tag) or "").split()) if node is not None else ""


def first_sentences(text, limit=220):
    if len(text) <= limit:
        return text
    cut = text[:limit]
    end = max(cut.rfind(". "), cut.rfind("! "))
    return cut[:end + 1] if end > 60 else cut.rsplit(" ", 1)[0] + " …"


def read_experiment(path):
    root = ET.parse(path).getroot()
    de = root.find("translations/translation[@locale='de']")
    en_title, en_desc = text_of(root, "title"), text_of(root, "description")
    if path.stem in DESCRIPTIONS:
        de_desc, en_desc = DESCRIPTIONS[path.stem]
        return {"key": path.stem, "category": text_of(root, "category"),
                "en": (en_title, en_desc), "de": (text_of(de, "title") or en_title, de_desc)}
    return {
        "key": path.stem,
        "category": text_of(root, "category"),
        "en": (en_title, first_sentences(en_desc)),
        "de": (text_of(de, "title") or en_title, first_sentences(text_of(de, "description") or en_desc)),
    }


def qr(key):
    url = f"phyphox://{RAW}/{key}.phyphox"
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathFillImage, box_size=10, border=2)
    path = ASSETS / "qr" / f"{key}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(path))
    return url


def experiment_page(experiments, lang):
    de = lang == "de"
    lines = ["---", "hide:", "  - navigation", "---", "",
             "<!-- generated by tools/build_assets.py - do not edit by hand -->", ""]
    lines += ["# Experimente" if de else "# Experiments", ""]
    lines += [("Jedes Experiment lässt sich mit dem QR-Code laden: in phyphox auf **+** tippen, "
               "**Experiment aus QR-Code hinzufügen** wählen und den Code scannen. Auf dem Smartphone "
               "selbst öffnet der Link **In phyphox öffnen** das Experiment direkt.")
              if de else
              ("Load an experiment with its QR code: in phyphox tap **+**, choose **Add experiment "
               "from QR code** and scan the code. On the phone itself, the link **Open in phyphox** "
               "opens the experiment directly."), ""]
    lines += [("Die Experimente gehören zur Firmware 2.x. Alle Dateien liegen im Repository "
               f"[{EXPERIMENTS_REPO}](https://github.com/{EXPERIMENTS_REPO}/tree/{EXPERIMENTS_BRANCH}).")
              if de else
              ("The experiments are made for firmware 2.x. All files are in the repository "
               f"[{EXPERIMENTS_REPO}](https://github.com/{EXPERIMENTS_REPO}/tree/{EXPERIMENTS_BRANCH})."), ""]
    for cat, head_de, head_en, intro_de, intro_en in CATEGORIES:
        items = [e for e in experiments if e["category"] == cat]
        if not items:
            continue
        lines += [f"## {head_de if de else head_en}", "", intro_de if de else intro_en, "",
                  '<div class="grid cards experiments" markdown>', ""]
        for e in items:
            title, desc = e[lang]
            note = NOTES.get(e["key"], ("", ""))[0 if de else 1]
            link = "In phyphox öffnen" if de else "Open in phyphox"
            lines += [
                f'-   ![]({"assets/icons/" + e["key"] + ".png"}){{ .exp-icon }} **{title}**',
                "",
                "    ---",
                "",
                f'    ![QR: {title}](assets/qr/{e["key"]}.svg){{ .exp-qr loading=lazy }}',
                "",
                f"    {desc}" + (f" *{note}*" if note else ""),
                "",
                f'    [:material-open-in-app: {link}](phyphox://{RAW}/{e["key"]}.phyphox)',
                "",
            ]
        lines += ["</div>", ""]
    path = DOCS / f"experiments.{lang}.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  {path.relative_to(PAGE)}")


def experiments():
    all_exp = [read_experiment(p) for p in tracked_experiments()]
    wanted = {c[0] for c in CATEGORIES}
    shown = [e for e in all_exp if e["category"] in wanted]
    skipped = [e["key"] for e in all_exp if e["category"] not in wanted]
    (ASSETS / "icons").mkdir(parents=True, exist_ok=True)
    for e in shown:
        shutil.copyfile(ICONS / f'{e["key"]}.png', ASSETS / "icons" / f'{e["key"]}.png')
        qr(e["key"])
    print(f"  {len(shown)} experiments, icons and QR codes; skipped: {', '.join(skipped) or '-'}")
    for lang in ("de", "en"):
        experiment_page(shown, lang)


# --------------------------------------------------------------------------- main

def main():
    with_booklet = "--booklet" in sys.argv[1:]
    for src in (PHOTOS, ICONS, EXPERIMENTS) + ((BOOKLET,) if with_booklet else ()):
        if not src.exists():
            sys.exit(f"missing source: {src}")
    print("photos")
    hero()
    board()
    print("experiments")
    experiments()
    if not with_booklet:
        return
    print("booklet")
    dst = ASSETS / "downloads" / "phyphox-mini-heft.pdf"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(BOOKLET, dst)
    print(f"  {dst.relative_to(PAGE)}  {dst.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
