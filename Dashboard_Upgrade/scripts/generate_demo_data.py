"""Generate deterministic, entirely synthetic listing-like records for demo use."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd


def generate_demo(n: int = 2400, seed: int = 2026) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    cities = rng.choice(["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Merida"], n,
                        p=[0.42, 0.18, 0.15, 0.15, 0.10])
    rooms = rng.choice(["Entire home/apt", "Private room", "Shared room"], n,
                       p=[0.62, 0.34, 0.04])
    accommodates = rng.integers(1, 9, size=n)
    bedrooms = np.maximum(0, np.round((accommodates - 0.7) / 2.6 + rng.normal(0, 0.55, n))).astype(float)
    bathrooms = np.clip(np.round(accommodates / 3.4 + rng.normal(0, 0.5, n) + .3), 1, 4).astype(float)
    reviews = rng.negative_binomial(2, 0.12, size=n)
    rating = np.clip(rng.normal(4.65, .32, n), 1, 5)
    min_nights = rng.choice([1, 2, 3, 5, 7, 14, 30], size=n, p=[.40, .24, .14, .08, .06, .05, .03])
    availability = rng.integers(0, 366, size=n)
    room_factor = np.select([rooms == "Entire home/apt", rooms == "Private room"], [1.45, .70], .48)
    city_factor = pd.Series(cities).map({"Mexico City": 1.28, "Guadalajara": 1.10, "Monterrey": 1.14,
                                          "Puebla": .91, "Merida": .95}).to_numpy()
    price = (450 + 170 * accommodates + 105 * bedrooms + 65 * bathrooms) * room_factor * city_factor
    price = np.round(price * rng.lognormal(0, .35, size=n), 0)
    data = pd.DataFrame({
        "price": price,
        "room_type": rooms,
        "city": cities,
        "accommodates": accommodates,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "minimum_nights": min_nights,
        "number_of_reviews": reviews,
        "review_scores_rating": rating.round(2),
        "availability_365": availability,
    })
    for col, share in {"bedrooms": .035, "bathrooms": .02, "review_scores_rating": .08}.items():
        indices = rng.choice(n, size=round(n * share), replace=False)
        data.loc[indices, col] = np.nan
    return data


if __name__ == "__main__":
    dest = Path(__file__).resolve().parents[1] / "data" / "demo_listings.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    demo = generate_demo()
    demo.to_csv(dest, index=False)
    print(f"Created {len(demo)} synthetic listings: {dest}")
