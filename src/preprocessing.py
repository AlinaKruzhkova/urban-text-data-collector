import re
import pandas as pd


def clean_text(text):
    """
    Очищает текст: приводит к нижнему регистру,
    удаляет лишние символы и пробелы.
    """

    if pd.isna(text):
        return ""

    text = str(text).lower()
    text = re.sub(r"[^a-zа-яё0-9\s/\-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def prepare_text_data(df):
    """
    Выполняет первичную подготовку данных:
    - проверяет наличие нужных столбцов;
    - объединяет текстовые поля;
    - очищает текст;
    - приводит координаты к числовому формату;
    - удаляет записи без координат.
    """

    df = df.copy()

    required_columns = [
        "unique_key",
        "created_date",
        "complaint_type",
        "descriptor",
        "agency",
        "borough",
        "incident_address",
        "latitude",
        "longitude"
    ]

    for column in required_columns:
        if column not in df.columns:
            df[column] = None

    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
    df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")

    df = df.dropna(subset=["latitude", "longitude"])

    df["text_source"] = (
        df["complaint_type"].fillna("") + " " +
        df["descriptor"].fillna("") + " " +
        df["incident_address"].fillna("")
    )

    df["clean_text"] = df["text_source"].apply(clean_text)

    df = df.drop_duplicates(subset=["unique_key"])

    return df