CATEGORY_KEYWORDS = {
    "шумовая среда": [
        "noise",
        "loud",
        "music",
        "party",
        "banging",
        "vehicle noise"
    ],
    "транспорт и парковка": [
        "parking",
        "blocked driveway",
        "traffic",
        "street",
        "sidewalk",
        "bike",
        "vehicle"
    ],
    "санитарное состояние": [
        "sanitation",
        "garbage",
        "dirty",
        "trash",
        "litter",
        "rodent",
        "rats"
    ],
    "жилищно-коммунальные проблемы": [
        "heat",
        "hot water",
        "plumbing",
        "sewer",
        "water leak",
        "elevator",
        "building"
    ],
    "озеленение и общественные пространства": [
        "tree",
        "park",
        "grass",
        "playground",
        "public space"
    ],
    "экология и качество воздуха": [
        "air",
        "smoke",
        "odor",
        "pollution",
        "asbestos",
        "chemical"
    ]
}


def assign_category(text):
    """
    Относит обращение к категории городской проблемы
    на основе простого словаря ключевых слов.
    """

    if not text:
        return "прочее"

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category

    return "прочее"


def classify_dataframe(df):
    """
    Добавляет к таблице столбец с тематической категорией обращения.
    """

    df = df.copy()
    df["urban_problem_category"] = df["clean_text"].apply(assign_category)

    return df