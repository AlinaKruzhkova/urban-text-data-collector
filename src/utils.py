import json
from pathlib import Path

import pandas as pd


def create_project_folders(folders):
    """
    Создаёт необходимые папки проекта.
    """

    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)


def to_json_safe(value):
    """
    Преобразует значения pandas/numpy в формат,
    который можно сохранить в JSON.
    """

    if pd.isna(value):
        return None

    if hasattr(value, "isoformat"):
        return value.isoformat()

    return value


def dataframe_to_geojson(df, output_path):
    """
    Сохраняет обработанные обращения в GeoJSON.
    GeoJSON нужен, чтобы показать пространственную составляющую данных.
    """

    features = []

    for _, row in df.iterrows():
        properties = {}

        for column in df.columns:
            if column not in ["latitude", "longitude"]:
                properties[column] = to_json_safe(row[column])

        feature = {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [
                    float(row["longitude"]),
                    float(row["latitude"])
                ]
            },
            "properties": properties
        }

        features.append(feature)

    geojson = {
        "type": "FeatureCollection",
        "features": features
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(geojson, file, ensure_ascii=False, indent=2)


def save_metadata(metadata, output_path):
    """
    Сохраняет служебную информацию о запуске системы.
    """

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=2)