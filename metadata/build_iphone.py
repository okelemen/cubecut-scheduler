"""Build the approved CubeCut package for a geometrically modelled iPhone."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
slug = "apple-iphone-16-pro"
name = "Apple iPhone 16 Pro"
src = json.loads((root / "egg.json").read_text(encoding="utf-8"))
loc_src = json.loads((root / "egg-localizations.json").read_text(encoding="utf-8"))
cube_m = "7.5"
meta = {
    "title": f"{name} vs 1000 Cuts #satisfying #oddlysatisfying #asmr",
    "description": src["description"].replace("One egg", f"One {name.lower()}")
        .replace("19.2 million", f"{cube_m} million")
        .replace("#egg", f"#{slug.replace('-', '')}"),
    "tags": [name.lower(), name.lower() + " cutting", name.lower() + " vs 1000 cuts",
             "CubeCut", "cutting ASMR", "knife ASMR", "satisfying cuts",
             "oddly satisfying", "cube cutting", "cubes", "3D animation", "shorts"],
}
localizations = {}
for lang, item in loc_src.items():
    title = name + " vs " + item["title"].split(" vs ", 1)[1]
    description = item["description"]
    first = description.splitlines()[0]
    separator = "、" if lang == "ja" else ","
    if separator not in first:
        raise ValueError(lang)
    old_prefix = first.split(separator, 1)[0]
    description = name + description[len(old_prefix):]
    if lang == "ja":
        description = description.replace("1,920万", "750万")
    elif lang == "ko":
        description = description.replace("1,920만", "750만")
    else:
        description = description.replace("19,2", "7,5")
    description = description.replace("#egg", "#appleiphone16pro")
    localizations[lang] = {"title": title, "description": description}
    if len(title) > 100 or "19,2" in description or "1,920" in description:
        raise ValueError(f"Invalid {lang} localization")
assert len(localizations) == 25
(root / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(root / f"{slug}-localizations.json").write_text(json.dumps(localizations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(slug, len(localizations))
