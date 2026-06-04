import pandas as pd
import matplotlib.pyplot as plt
import folium
from folium.plugins import MarkerCluster

from config import (
    PROCESSED_FILE,
    VISUALIZATIONS_DIR
)


def plot_category_distribution(df):
    """
    Строит диаграмму распределения обращений по категориям.
    """

    category_counts = df["urban_problem_category"].value_counts()

    plt.figure(figsize=(12, 6))
    category_counts.plot(kind="bar")

    plt.title("Распределение обращений по категориям городской среды")
    plt.xlabel("Категория")
    plt.ylabel("Количество обращений")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    output_path = VISUALIZATIONS_DIR / "category_distribution.png"
    plt.savefig(output_path, dpi=300)
    plt.show()

    print(f"Диаграмма сохранена: {output_path}")


def create_interactive_map(df):
    """
    Создаёт интерактивную HTML-карту обращений.
    """

    map_center = [
        df["latitude"].mean(),
        df["longitude"].mean()
    ]

    city_map = folium.Map(
        location=map_center,
        zoom_start=10
    )

    marker_cluster = MarkerCluster().add_to(city_map)

    for _, row in df.iterrows():
        popup_text = (
            f"<b>Категория:</b> {row['urban_problem_category']}<br>"
            f"<b>Тип обращения:</b> {row['complaint_type']}<br>"
            f"<b>Описание:</b> {row['descriptor']}<br>"
            f"<b>Район:</b> {row['borough']}<br>"
            f"<b>Адрес:</b> {row['incident_address']}"
        )

        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=4,
            popup=popup_text,
            tooltip=row["urban_problem_category"]
        ).add_to(marker_cluster)

    output_path = VISUALIZATIONS_DIR / "urban_requests_map.html"
    city_map.save(output_path)

    print(f"Интерактивная карта сохранена: {output_path}")


def main():
    if not PROCESSED_FILE.exists():
        print("Файл с обработанными данными не найден.")
        print("Сначала запустите main.py")
        return

    VISUALIZATIONS_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(PROCESSED_FILE)

    if df.empty:
        print("Файл с обработанными данными пустой.")
        return

    print(f"Загружено обработанных записей: {len(df)}")

    plot_category_distribution(df)
    create_interactive_map(df)

    print("Визуализация завершена.")


if __name__ == "__main__":
    main()