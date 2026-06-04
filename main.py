from datetime import datetime

from config import (
    API_ENDPOINT,
    DATE_FROM,
    DATE_TO,
    LIMIT,
    FIELDS,
    RAW_DIR,
    PROCESSED_DIR,
    METADATA_DIR,
    VISUALIZATIONS_DIR,
    RAW_FILE,
    PROCESSED_FILE,
    GEOJSON_FILE,
    METADATA_FILE
)

from src.collector import collect_urban_requests, save_raw_data
from src.preprocessing import prepare_text_data
from src.classifier import classify_dataframe
from src.utils import (
    create_project_folders,
    dataframe_to_geojson,
    save_metadata
)


def main():
    print("Запуск системы сбора текстовых данных о городской среде")
    print("-" * 70)

    create_project_folders([
        RAW_DIR,
        PROCESSED_DIR,
        METADATA_DIR,
        VISUALIZATIONS_DIR
    ])

    print("Загрузка обращений из открытого API NYC 311...")

    raw_df = collect_urban_requests(
        api_endpoint=API_ENDPOINT,
        fields=FIELDS,
        date_from=DATE_FROM,
        date_to=DATE_TO,
        limit=LIMIT
    )

    print(f"Загружено записей: {len(raw_df)}")

    if raw_df.empty:
        print("Данные не были загружены. Проверьте период, лимит или доступность API.")
        return

    save_raw_data(raw_df, RAW_FILE)
    print(f"Исходные данные сохранены: {RAW_FILE}")

    print("Предобработка текстовых данных...")
    processed_df = prepare_text_data(raw_df)

    print("Классификация обращений по категориям городской среды...")
    processed_df = classify_dataframe(processed_df)

    processed_df.to_csv(
        PROCESSED_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Обработанные данные сохранены: {PROCESSED_FILE}")

    dataframe_to_geojson(processed_df, GEOJSON_FILE)
    print(f"GeoJSON сохранён: {GEOJSON_FILE}")

    category_counts = (
        processed_df["urban_problem_category"]
        .value_counts()
        .to_dict()
    )

    metadata = {
        "project": "urban-text-data-collector",
        "description": "Система сбора и первичной обработки текстовых данных для мониторинга городской среды",
        "source": "NYC 311 Service Requests",
        "date_from": DATE_FROM,
        "date_to": DATE_TO,
        "limit": LIMIT,
        "loaded_records": len(raw_df),
        "processed_records": len(processed_df),
        "categories": category_counts,
        "created_at": datetime.now().isoformat()
    }

    save_metadata(metadata, METADATA_FILE)
    print(f"Метаданные сохранены: {METADATA_FILE}")

    print("-" * 70)
    print("Работа системы завершена.")


if __name__ == "__main__":
    main()