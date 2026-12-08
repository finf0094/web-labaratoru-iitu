"""Renders the PlantUML diagrams and screenshots them in the online PlantUML editor.

For every uml/*.puml: renders a PNG locally with plantuml.jar (path in $PLANTUML_JAR), encodes the source
(deflate + PlantUML base64) into an open-access link to the online editor at www.plantuml.com, saves the
links to uml/links.md and takes a screenshot of the whole online workspace (source + rendered diagram).
Run: PLANTUML_JAR=/path/plantuml.jar python3 uml/render_uml.py
"""
import os
import subprocess
import base64
import string
import zlib
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent / "figures" / "uml"
SERVER = "https://www.plantuml.com/plantuml"
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
STD = string.ascii_uppercase + string.ascii_lowercase + string.digits + "+/"
PUML = string.digits + string.ascii_uppercase + string.ascii_lowercase + "-_"


def encode(text):
    raw = zlib.compress(text.encode("utf-8"), 9)[2:-4]  # raw deflate
    return base64.b64encode(raw).decode().translate(str.maketrans(STD, PUML)).rstrip("=")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    links = ["# UML diagrams — open-access links (PlantUML online server)", "",
             "| # | Diagram | Editor (online workspace) | PNG |", "|---|---|---|---|"]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        page = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=1)
        for f in sorted(HERE.glob("*.puml")):
            code = encode(f.read_text())
            png = f"{SERVER}/png/{code}"
            edit = f"{SERVER}/uml/{code}"
            subprocess.run(["java", "-jar", os.environ["PLANTUML_JAR"], "-tpng", "-o", str(OUT), str(f)],
                           check=True, capture_output=True)
            page.goto(edit, wait_until="networkidle", timeout=120000)
            page.screenshot(path=str(OUT / f"{f.stem}-workspace.png"), full_page=True)
            name = f.stem.split("-", 1)[1].replace("-", " ").title()
            links.append(f"| {f.stem[:2]} | {name} | [{SERVER}/uml/…]({edit}) | [png]({png}) |")
            print("rendered", f.stem)
        b.close()
    (HERE / "links.md").write_text("\n".join(links) + "\n")


if __name__ == "__main__":
    main()
