"""Create the locked upload package and 25 object-specific localizations."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = json.loads((ROOT / "egg.json").read_text(encoding="utf-8"))
LOCALES = json.loads((ROOT / "egg-localizations.json").read_text(encoding="utf-8"))

# title noun, opening noun phrase; all later sentences already use a generic object.
NAMES = {
    "yellow-dump-truck": {
        "en": ("Yellow Dump Truck", "yellow dump truck"),
        "es": ("Camión volquete amarillo", "Un camión volquete amarillo"),
        "pt": ("Caminhão basculante amarelo", "Um caminhão basculante amarelo"),
        "fr": ("Camion-benne jaune", "Un camion-benne jaune"),
        "de": ("Gelber Muldenkipper", "Ein gelber Muldenkipper"),
        "it": ("Camion ribaltabile giallo", "Un camion ribaltabile giallo"),
        "tr": ("Sarı damperli kamyon", "Bir sarı damperli kamyon"),
        "ru": ("Жёлтый самосвал", "Один жёлтый самосвал"),
        "ja": ("黄色いダンプトラック", "黄色いダンプトラック1台"),
        "ko": ("노란 덤프트럭", "노란 덤프트럭 한 대"),
        "pl": ("Żółta wywrotka", "Jedna żółta wywrotka"),
        "nl": ("Gele kiepwagen", "Eén gele kiepwagen"),
        "uk": ("Жовтий самоскид", "Один жовтий самоскид"),
        "lt": ("Geltonas savivartis", "Vienas geltonas savivartis"),
        "ro": ("Basculantă galbenă", "O basculantă galbenă"),
        "sv": ("Gul dumper", "En gul dumper"),
        "el": ("Κίτρινο ανατρεπόμενο φορτηγό", "Ένα κίτρινο ανατρεπόμενο φορτηγό"),
        "cs": ("Žlutý sklápěč", "Jeden žlutý sklápěč"),
        "hu": ("Sárga billenős teherautó", "Egy sárga billenős teherautó"),
        "da": ("Gul dumper", "En gul dumper"),
        "no": ("Gul dumper", "En gul dumper"),
        "fi": ("Keltainen kippiauto", "Yksi keltainen kippiauto"),
        "sk": ("Žltý sklápač", "Jeden žltý sklápač"),
        "hr": ("Žuti kiper", "Jedan žuti kiper"),
        "bg": ("Жълт самосвал", "Един жълт самосвал"),
        "sr": ("Жути кипер", "Један жути кипер"),
    },
    "rubber-duck": {
        "en": ("Rubber Duck", "rubber duck"),
        "es": ("Pato de goma", "Un pato de goma"),
        "pt": ("Pato de borracha", "Um pato de borracha"),
        "fr": ("Canard en caoutchouc", "Un canard en caoutchouc"),
        "de": ("Gummiente", "Eine Gummiente"),
        "it": ("Paperella di gomma", "Una paperella di gomma"),
        "tr": ("Lastik ördek", "Bir lastik ördek"),
        "ru": ("Резиновая уточка", "Одна резиновая уточка"),
        "ja": ("ゴム製のアヒル", "ゴム製のアヒル1羽"),
        "ko": ("고무 오리", "고무 오리 한 마리"),
        "pl": ("Gumowa kaczuszka", "Jedna gumowa kaczuszka"),
        "nl": ("Rubber eend", "Eén rubber eend"),
        "uk": ("Гумова качечка", "Одна гумова качечка"),
        "lt": ("Guminė antis", "Viena guminė antis"),
        "ro": ("Rață de cauciuc", "O rață de cauciuc"),
        "sv": ("Gummianka", "En gummianka"),
        "el": ("Λαστιχένια πάπια", "Μία λαστιχένια πάπια"),
        "cs": ("Gumová kachnička", "Jedna gumová kachnička"),
        "hu": ("Gumikacsa", "Egy gumikacsa"),
        "da": ("Gummiand", "En gummiand"),
        "no": ("Gummiand", "En gummiand"),
        "fi": ("Kumiankka", "Yksi kumiankka"),
        "sk": ("Gumená kačička", "Jedna gumená kačička"),
        "hr": ("Gumena patkica", "Jedna gumena patkica"),
        "bg": ("Гумено пате", "Едно гумено пате"),
        "sr": ("Гумена паткица", "Једна гумена паткица"),
    },
}

for slug, names in NAMES.items():
    name, lower = names["en"]
    count = "14.1" if slug == "yellow-dump-truck" else "12.1"
    tags = [lower, f"{lower} cutting", f"{lower} vs 1000 cuts", "CubeCut",
            "cutting ASMR", "knife ASMR", "satisfying cuts", "oddly satisfying",
            "cube cutting", "cubes", "3D animation", "shorts"]
    description = TEMPLATE["description"].replace("One egg", f"One {lower}")
    description = description.replace("19.2 million", f"{count} million")
    description = description.replace("#egg", "#" + lower.replace(" ", ""))
    meta = {"title": f"{name} vs 1000 Cuts #satisfying #oddlysatisfying #asmr",
            "description": description, "tags": tags}
    translated = {}
    for lang, item in LOCALES.items():
        title_noun, lead_noun = names[lang]
        old_title = item["title"].split(" vs ", 1)
        assert len(old_title) == 2
        title = title_noun + " vs " + old_title[1]
        body = item["description"]
        separator = "、" if lang == "ja" else ","
        old_lead = body.split(separator, 1)[0]
        body = lead_noun + body[len(old_lead):]
        if lang == "ja":
            body = body.replace("1,920万", "1,410万" if count == "14.1" else "1,210万")
        elif lang == "ko":
            body = body.replace("1,920만", "1,410만" if count == "14.1" else "1,210만")
        else:
            body = body.replace("19,2", count.replace(".", ","))
        body = body.replace("#egg", "#" + lower.replace(" ", ""))
        assert len(title) <= 100 and "19,2" not in body and "1,920" not in body
        translated[lang] = {"title": title, "description": body}
    assert len(translated) == 25
    (ROOT / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / f"{slug}-localizations.json").write_text(json.dumps(translated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(slug, len(translated), count)
