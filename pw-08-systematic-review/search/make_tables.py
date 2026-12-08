"""Writes report/03b-included-studies.md: Table 3 with the characteristics of every included study."""
import json
from pathlib import Path

HERE = Path(__file__).parent
rows = json.loads((HERE / "extraction.json").read_text())
lines = [": Table 3. Characteristics of the 43 included studies (coded from titles, abstracts and metadata)", "",
         "| Study | Country | Theme | Design | Evidence of evaluation | Works without network | Record integrity |",
         "|-------------|--------|------|------------|-------------|------------|------------|"]
for r in rows:
    lines.append(f"| [@{r['key']}] | {r['country'].replace(',', ', ')} | {r['theme']} | {r['design']} | {r['evaluation']} | "
                 f"{r['offline']} | {r['integrity']} |")
lines += ["", "*Note: compiled by the author; T1–T4 are the themes of the synthesis (section 3.4); "
          "n/r — not reported in the metadata.*", ""]
(HERE.parent / "report" / "03b-included-studies.md").write_text("\n".join(lines))
print(len(rows), "rows")
