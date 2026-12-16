# Mexico Listing Analytics Dashboard

**Interactive exploration · data quality · price modeling · Python / Streamlit / Plotly**

[Professional portfolio](https://patriciomg1.github.io/) · [GitHub profile](https://github.com/Patriciomg1) · [LinkedIn](https://www.linkedin.com/in/patricio-mijares-gonz%C3%A1lez-21a290278/)

An independently developed **educational analytics project** built from an earlier academic Airbnb Mexico notebook. The improved dashboard includes a documented synthetic data source, reproducible data cleaning, interactive filters, descriptive charts, missing-value inspection, and a **holdout-evaluated regression benchmark**.

> **Important:** The application defaults to **entirely synthetic, generated listings**. All synthetic locations, prices, ratings, and relationships are illustrative. They are **not market statistics**, current Airbnb prices, verified property listings, or financial advice. This project is not affiliated with Airbnb.

## Features

| Section | Functionality |
| --- | --- |
| Overview | Listing count, median values, price distribution, room-type breakdown, city comparisons (when fields exist) |
| Explore | Interactive relationship plot with numeric X/Y selectors, optional room-type grouping, and data preview |
| Data quality | Missing-value rates for accepted fields; input normalization and an analytical-field allowlist |
| Price modeling | Regularized Ridge regression with log-transformed target, train/test split, metrics and median-baseline comparison |

You can also inspect a **CSV or ZIP that you have permission to use**, or select the original repository ZIP if that archive exists locally. The origin, scope, license and currency of the original academic data have **not been independently verified**.

## Quick start (Mac / Linux)

```bash
git clone https://github.com/Patriciomg1/airbnb-mexico-analytics-dashboard.git
cd airbnb-mexico-analytics-dashboard
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

On Windows, activate with `.venv\Scripts\activate`.

The app loads the bundled `data/demo_listings.csv` by default. **It does not require Colab, Node.js, localtunnel, a paid API, or the original academic dataset.**

### Regenerate the demo records

```bash
python scripts/generate_demo_data.py
```

The generator is deterministic (random seed 2026); it creates 2,400 **synthetic** records across five hypothetical city groupings, adds plausible example features and deliberate missing values, and writes `data/demo_listings.csv`.

### Run tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Project layout

```text
app.py                       Streamlit app
src/data.py                  Data normalization and ZIP/CSV ingestion
src/modeling.py              Holdout regression and median baseline
scripts/generate_demo_data.py  Deterministic synthetic data generator
data/demo_listings.csv        Synthetic, generated sample records
tests/                       Data and model unit tests
.streamlit/config.toml       App theme and upload limit
requirements.txt             App dependencies
requirements-dev.txt         Development/testing dependencies
README.md                    Documentation
.gitignore                   Local/private-file exclusions
```

The original files in the repository, such as `Dashboard_mexico.ipynb` and `mexico_limp.csv.zip`, are **legacy academic artifacts** and are not required for the synthetic dashboard. The original notebook is preserved for historical context; the new app avoids its filename mismatches, Colab-only setup, arbitrary nonlinear fits, and classification errors.

## Modeling methodology

1. Accept a recognized **positive `price` column** plus usable listing attributes.
2. Select available features (for example, `accommodates`, `bedrooms`, `bathrooms`, `room_type`, and `city`).
3. Use an **80/20 holdout split** with `random_state=42`.
4. Fit missing-value imputation, scaling, and category encoding **on the training data only**.
5. Fit **Ridge regression** with a log-transformed positive price target.
6. Compare holdout MAE, RMSE and R² against a **median-price baseline**.

These are *illustrative modeling exercises*. The synthetic generator explicitly builds price relationships into its data, so performance on the demo is **not evidence of real-world predictive accuracy**. The model does not adjust for market seasonality, location-level confounding, temporal changes, platform fees, or currency fluctuations. No independent operational deployment or business-impact results are claimed.

### Supported data columns

The loader recognizes common English/Spanish aliases for: `price`, `room_type`, `city`, `neighbourhood`, `accommodates`, `bedrooms`, `bathrooms`, `minimum_nights`, `number_of_reviews`, `reviews_per_month`, `review_scores_rating`, and `availability_365`. Unrecognized columns (including names and contact information) are dropped from the analytical frame.

The loader cannot guarantee that an arbitrary file has the same meaning, units, completeness, or consent rights as these fields. **Upload only data you have the right to process.** For a hosted deployment, read the hosting provider's privacy policy before uploading sensitive files.

### Notes on currency

The demo prices are invented numbers with **no verified currency**. The original academic ZIP may contain another currency or mixed units; the dashboard intentionally does not label unverified prices as MXN or USD.

## Hosting

Once these files are committed to the repository, you can create a new deployment at [Streamlit Community Cloud](https://share.streamlit.io/) using:

- **Repository:** `Patriciomg1/airbnb-mexico-analytics-dashboard`
- **Branch:** `main`
- **Main file path:** `app.py`

The *synthetic demo is the intended public demonstration*. Avoid selecting or uploading the original ZIP on a public deployment until you have checked its provenance, redistribution rights, and any identifying fields. No live demo URL is claimed until deployment is actually completed.

## Project status and limitations

- **Ready for local reproducible demo:** synthetic CSV, app code, model pipeline, and automated tests.
- **Not verified:** original ZIP contents, source attribution/license, original CSV currency, performance on real data, public hosting, and cross-platform production robustness.
- **Next steps:** independently validate original data rights; add a real deployment URL and actual screenshots after testing; test on documented real data if permitted; extend model diagnostics and dataset metadata.

## Author

**Patricio Mijares González** · Business Intelligence · Data Analytics · Finance

This work represents an educational portfolio project and should not be interpreted as a production Airbnb model or an endorsement from any listed company.
