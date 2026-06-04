import pandas as pd
import requests


def collect_urban_requests(
    api_endpoint,
    fields,
    date_from,
    date_to,
    limit=1000
):
    """
    Загружает обращения граждан из открытого API NYC 311.

    Данные используются как пример неструктурированных и полуструктурированных
    текстовых данных для мониторинга городской среды.
    """

    params = {
        "$select": ",".join(fields),
        "$where": (
            f"created_date between '{date_from}' and '{date_to}' "
            "AND latitude IS NOT NULL "
            "AND longitude IS NOT NULL"
        ),
        "$order": "created_date DESC",
        "$limit": limit
    }

    response = requests.get(
        api_endpoint,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    records = response.json()
    df = pd.DataFrame(records)

    return df


def save_raw_data(df, output_path):
    """
    Сохраняет исходные данные в CSV.
    """

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")