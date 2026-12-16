"""Safe, schema-tolerant ingestion for the Airbnb Mexico academic dashboard.

Only a whitelist of non-identifying analytical attributes is retained. This is
not a substitute for auditing the provenance/rights of the underlying data.
"""
from __future__ import annotations

import io
import re
import unicodedata
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

MAX_ROWS = 120_000
SAFE_FIELDS = (
    "price", "room_type", "city", "neighbourhood", "accommodates",
    "bedrooms", "bathrooms", "minimum_nights", "number_of_reviews",
    "reviews_per_month", "review_scores_rating", "availability_365",
)
NUMERIC_FIELDS = (
    "price", "accommodates", "bedrooms", "bathrooms", "minimum_nights",
    "number_of_reviews", "reviews_per_month", "review_scores_rating",
    "availability_365",
)
ALIASES = {
    "price": ("price", "precio", "nightly_price", "price_mxn", "precio_mxn"),
    "room_type": ("room_type", "tipo_habitacion", "tipo_alojamiento"),
    "city": ("city", "ciudad", "municipality", "municipio", "market"),
    "neighbourhood": ("neighbourhood_cleansed", "neighbourhood", "neighborhood", "colonia", "district", "barrio"),
    "accommodates": ("accommodates", "huespedes", "guests", "capacity"),
    "bedrooms": ("bedrooms", "bethrooms", "habitaciones", "recamaras", "bedrooms_count"),
    "bathrooms": ("bathrooms", "banos", "bathrooms_numeric", "bathrooms_count"),
    "minimum_nights": ("minimum_nights", "min_nights", "minimo_noches"),
    "number_of_reviews": ("number_of_reviews", "reviews", "numero_resenas"),
    "reviews_per_month": ("reviews_per_month",),
    "review_scores_rating": ("review_scores_rating", "rating", "rating_score"),
    "availability_365": ("availability_365", "availability", "disponibilidad_365"),
}


def normalize_name(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", str(value))
    ascii_only = "".join(c for c in normalized if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", ascii_only.lower()).strip("_")


def prepare_listings(raw: pd.DataFrame) -> pd.DataFrame:
    """Map recognized source columns to a safe set of listing attributes."""
    if raw.empty:
        raise ValueError("The dataset has no rows.")
    columns = {}
    for col in raw.columns:
        key = normalize_name(col)
        if key not in columns:
            columns[key] = col

    selected = {}
    for canonical, aliases in ALIASES.items():
        for alias in aliases:
            key = normalize_name(alias)
            if key in columns:
                selected[canonical] = raw[columns[key]]
                break

    if not selected:
        raise ValueError("No supported analytical columns found. See README for supported fields.")
    df = pd.DataFrame(selected).copy()
    for col in NUMERIC_FIELDS:
        if col not in df:
            continue
        series = df[col]
        if col == "price":
            # Strip currency signs and thousands separators; never infer USD/MXN.
            series = series.astype("string").str.replace(r"[^0-9.,\-]", "", regex=True).str.replace(",", "", regex=False)
        elif col == "bathrooms":
            # Supports values like '1.5 baths' from source exports.
            series = series.astype("string").str.extract(r"(-?\d+(?:\.\d+)?)", expand=False)
        df[col] = pd.to_numeric(series, errors="coerce")
        df.loc[~np.isfinite(df[col]), col] = np.nan
    for col in ("room_type", "city", "neighbourhood"):
        if col in df:
            df[col] = df[col].astype("string").str.strip().replace("", pd.NA)
    return df[list(x for x in SAFE_FIELDS if x in df.columns)]


def read_csv_file(path: Path, nrows: int = MAX_ROWS) -> pd.DataFrame:
    return prepare_listings(pd.read_csv(path, nrows=nrows, low_memory=False))


def read_uploaded_csv(contents: bytes, nrows: int = MAX_ROWS) -> pd.DataFrame:
    return prepare_listings(pd.read_csv(io.BytesIO(contents), nrows=nrows, low_memory=False))


def read_archive(path: Path, nrows: int = MAX_ROWS) -> tuple[pd.DataFrame, str]:
    """Read the largest CSV in a ZIP without extracting it to disk."""
    if not zipfile.is_zipfile(path):
        raise ValueError("The original archive is not a valid ZIP file.")
    with zipfile.ZipFile(path) as zf:
        csv_files = [x for x in zf.infolist() if not x.is_dir() and x.filename.lower().endswith(".csv")]
        if not csv_files:
            raise ValueError("The original ZIP does not contain any CSV file.")
        member = max(csv_files, key=lambda x: x.file_size)
        with zf.open(member, "r") as stream:
            df = prepare_listings(pd.read_csv(stream, nrows=nrows, low_memory=False))
    return df, member.filename


def missingness_table(data: pd.DataFrame) -> pd.DataFrame:
    result = (data.isna().mean().mul(100).round(1).sort_values(ascending=False)
              .rename("Missing (%)").reset_index().rename(columns={"index": "Column"}))
    return result
