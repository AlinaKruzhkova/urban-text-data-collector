from pathlib import Path

# -----------------------------
# Источник данных
# -----------------------------

API_ENDPOINT = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

# Период сбора данных
DATE_FROM = "2025-01-01T00:00:00"
DATE_TO = "2025-12-31T23:59:59"

# Сколько записей загрузить
LIMIT = 1000

# Поля, которые нужны для анализа
FIELDS = [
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

# -----------------------------
# Папки проекта
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
METADATA_DIR = DATA_DIR / "metadata"
VISUALIZATIONS_DIR = DATA_DIR / "visualizations"

RAW_FILE = RAW_DIR / "nyc_311_raw.csv"
PROCESSED_FILE = PROCESSED_DIR / "urban_requests_processed.csv"
GEOJSON_FILE = PROCESSED_DIR / "urban_requests.geojson"
METADATA_FILE = METADATA_DIR / "collection_metadata.json"