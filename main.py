from pathlib import Path

ENTRY = (
    "Sear 4 chicken thighs skin-down, untouched 12 min till glass-crisp; "
    "deglaze with juice of 1 lemon + 2 tbsp honey, reduce to amber lacquer, spoon over."
)

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
