"""Create the locked upload package and 25 object-specific localizations."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = json.loads((ROOT / "egg.json").read_text(encoding="utf-8"))
LOCALES = json.loads((ROOT / "egg-localizations.json").read_text(encoding="utf-8"))

# title noun, opening noun phrase; all later sentences already use a generic object.
NAMES = {
    "toy-robot": {
        "en": ("Toy Robot", "toy robot"),
        "es": ("Robot de juguete", "Un robot de juguete"),
        "pt": ("Robô de brinquedo", "Um robô de brinquedo"),
        "fr": ("Robot jouet", "Un robot jouet"),
        "de": ("Spielzeugroboter", "Ein Spielzeugroboter"),
        "it": ("Robot giocattolo", "Un robot giocattolo"),
        "tr": ("Oyuncak robot", "Bir oyuncak robot"),
        "ru": ("Игрушечный робот", "Один игрушечный робот"),
        "ja": ("おもちゃのロボット", "おもちゃのロボット1体"),
        "ko": ("장난감 로봇", "장난감 로봇 하나"),
        "pl": ("Robot zabawka", "Jeden robot zabawka"),
        "nl": ("Speelgoedrobot", "Eén speelgoedrobot"),
        "uk": ("Іграшковий робот", "Один іграшковий робот"),
        "lt": ("Žaislinis robotas", "Vienas žaislinis robotas"),
        "ro": ("Robot de jucărie", "Un robot de jucărie"),
        "sv": ("Leksaksrobot", "En leksaksrobot"),
        "el": ("Παιχνίδι ρομπότ", "Ένα παιχνίδι ρομπότ"),
        "cs": ("Hračkový robot", "Jeden hračkový robot"),
        "hu": ("Játékrobot", "Egy játékrobot"),
        "da": ("Legetøjsrobot", "En legetøjsrobot"),
        "no": ("Lekrobot", "En lekrobot"),
        "fi": ("Lelurobotti", "Yksi lelurobotti"),
        "sk": ("Hračkársky robot", "Jeden hračkársky robot"),
        "hr": ("Robot igračka", "Jedan robot igračka"),
        "bg": ("Робот играчка", "Един робот играчка"),
        "sr": ("Робот играчка", "Један робот играчка"),
    },
    "twin-bell-alarm-clock": {
        "en": ("Twin Bell Alarm Clock", "twin bell alarm clock"),
        "es": ("Despertador de dos campanas", "Un despertador de dos campanas"),
        "pt": ("Despertador de duas campainhas", "Um despertador de duas campainhas"),
        "fr": ("Réveil à deux cloches", "Un réveil à deux cloches"),
        "de": ("Wecker mit zwei Glocken", "Ein Wecker mit zwei Glocken"),
        "it": ("Sveglia a doppia campana", "Una sveglia a doppia campana"),
        "tr": ("Çift zilli çalar saat", "Bir çift zilli çalar saat"),
        "ru": ("Будильник с двумя звонками", "Один будильник с двумя звонками"),
        "ja": ("ツインベル目覚まし時計", "ツインベル目覚まし時計1台"),
        "ko": ("쌍종 알람시계", "쌍종 알람시계 하나"),
        "pl": ("Budzik z dwoma dzwonkami", "Jeden budzik z dwoma dzwonkami"),
        "nl": ("Wekker met twee bellen", "Eén wekker met twee bellen"),
        "uk": ("Будильник із двома дзвінками", "Один будильник із двома дзвінками"),
        "lt": ("Žadintuvas su dviem varpeliais", "Vienas žadintuvas su dviem varpeliais"),
        "ro": ("Ceas deșteptător cu două clopoțele", "Un ceas deșteptător cu două clopoțele"),
        "sv": ("Väckarklocka med två klockor", "En väckarklocka med två klockor"),
        "el": ("Ξυπνητήρι με δύο κουδούνια", "Ένα ξυπνητήρι με δύο κουδούνια"),
        "cs": ("Budík se dvěma zvonky", "Jeden budík se dvěma zvonky"),
        "hu": ("Kétcsengős ébresztőóra", "Egy kétcsengős ébresztőóra"),
        "da": ("Vækkeur med to klokker", "Et vækkeur med to klokker"),
        "no": ("Vekkerklokke med to bjeller", "En vekkerklokke med to bjeller"),
        "fi": ("Kaksikelloinen herätyskello", "Yksi kaksikelloinen herätyskello"),
        "sk": ("Budík s dvoma zvončekmi", "Jeden budík s dvoma zvončekmi"),
        "hr": ("Budilica s dva zvona", "Jedna budilica s dva zvona"),
        "bg": ("Будилник с две камбанки", "Един будилник с две камбанки"),
        "sr": ("Будилник са два звона", "Један будилник са два звона"),
    },
    "game-controller": {
        "en": ("Game Controller", "game controller"),
        "es": ("Mando de videojuegos", "Un mando de videojuegos"),
        "pt": ("Controle de videogame", "Um controle de videogame"),
        "fr": ("Manette de jeu", "Une manette de jeu"),
        "de": ("Spielecontroller", "Ein Spielecontroller"),
        "it": ("Controller per videogiochi", "Un controller per videogiochi"),
        "tr": ("Oyun kumandası", "Bir oyun kumandası"),
        "ru": ("Игровой контроллер", "Один игровой контроллер"),
        "ja": ("ゲームコントローラー", "ゲームコントローラー1台"),
        "ko": ("게임 컨트롤러", "게임 컨트롤러 하나"),
        "pl": ("Kontroler do gier", "Jeden kontroler do gier"),
        "nl": ("Gamecontroller", "Eén gamecontroller"),
        "uk": ("Ігровий контролер", "Один ігровий контролер"),
        "lt": ("Žaidimų valdiklis", "Vienas žaidimų valdiklis"),
        "ro": ("Controler de jocuri", "Un controler de jocuri"),
        "sv": ("Spelkontroll", "En spelkontroll"),
        "el": ("Χειριστήριο παιχνιδιών", "Ένα χειριστήριο παιχνιδιών"),
        "cs": ("Herní ovladač", "Jeden herní ovladač"),
        "hu": ("Játékvezérlő", "Egy játékvezérlő"),
        "da": ("Spilcontroller", "En spilcontroller"),
        "no": ("Spillkontroller", "En spillkontroller"),
        "fi": ("Peliohjain", "Yksi peliohjain"),
        "sk": ("Herný ovládač", "Jeden herný ovládač"),
        "hr": ("Kontroler za igre", "Jedan kontroler za igre"),
        "bg": ("Гейм контролер", "Един гейм контролер"),
        "sr": ("Контролер за игре", "Један контролер за игре"),
    },
    "digital-camera": {
        "en": ("Digital Camera", "digital camera"),
        "es": ("Cámara digital", "Una cámara digital"),
        "pt": ("Câmera digital", "Uma câmera digital"),
        "fr": ("Appareil photo numérique", "Un appareil photo numérique"),
        "de": ("Digitalkamera", "Eine Digitalkamera"),
        "it": ("Fotocamera digitale", "Una fotocamera digitale"),
        "tr": ("Dijital fotoğraf makinesi", "Bir dijital fotoğraf makinesi"),
        "ru": ("Цифровой фотоаппарат", "Один цифровой фотоаппарат"),
        "ja": ("デジタルカメラ", "デジタルカメラ1台"),
        "ko": ("디지털 카메라", "디지털 카메라 한 대"),
        "pl": ("Aparat cyfrowy", "Jeden aparat cyfrowy"),
        "nl": ("Digitale camera", "Eén digitale camera"),
        "uk": ("Цифровий фотоапарат", "Один цифровий фотоапарат"),
        "lt": ("Skaitmeninis fotoaparatas", "Vienas skaitmeninis fotoaparatas"),
        "ro": ("Aparat foto digital", "Un aparat foto digital"),
        "sv": ("Digitalkamera", "En digitalkamera"),
        "el": ("Ψηφιακή φωτογραφική μηχανή", "Μία ψηφιακή φωτογραφική μηχανή"),
        "cs": ("Digitální fotoaparát", "Jeden digitální fotoaparát"),
        "hu": ("Digitális fényképezőgép", "Egy digitális fényképezőgép"),
        "da": ("Digitalkamera", "Et digitalkamera"),
        "no": ("Digitalkamera", "Et digitalkamera"),
        "fi": ("Digitaalikamera", "Yksi digitaalikamera"),
        "sk": ("Digitálny fotoaparát", "Jeden digitálny fotoaparát"),
        "hr": ("Digitalni fotoaparat", "Jedan digitalni fotoaparat"),
        "bg": ("Цифров фотоапарат", "Един цифров фотоапарат"),
        "sr": ("Дигитални фотоапарат", "Један дигитални фотоапарат"),
    },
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

COUNTS = {"yellow-dump-truck": "14.1", "rubber-duck": "12.1",
          "game-controller": "11.1", "digital-camera": "12.7",
          "toy-robot": "7.6", "twin-bell-alarm-clock": "8.6"}
for slug, names in NAMES.items():
    name, lower = names["en"]
    count = COUNTS[slug]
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
            body = body.replace("1,920万", f"{round(float(count) * 100):,}万")
        elif lang == "ko":
            body = body.replace("1,920만", f"{round(float(count) * 100):,}만")
        else:
            body = body.replace("19,2", count.replace(".", ","))
        body = body.replace("#egg", "#" + lower.replace(" ", ""))
        assert len(title) <= 100 and "19,2" not in body and "1,920" not in body
        translated[lang] = {"title": title, "description": body}
    assert len(translated) == 25
    (ROOT / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / f"{slug}-localizations.json").write_text(json.dumps(translated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(slug, len(translated), count)
