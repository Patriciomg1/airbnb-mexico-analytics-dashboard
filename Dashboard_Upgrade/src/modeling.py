"""Holdout evaluation for educational nightly-price modeling."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC_PREDICTORS = [
    "accommodates", "bedrooms", "bathrooms", "minimum_nights",
    "number_of_reviews", "review_scores_rating", "availability_365",
]
CATEGORICAL_PREDICTORS = ["room_type", "city"]


def fit_price_model(data: pd.DataFrame, *, max_rows: int = 20_000, seed: int = 42) -> dict:
    """Compare a regularized log-target model against a median baseline.

    Uses an untouched 20% holdout set; imputation/encoding/scaling are fit on
    training data only. No causal or commercial accuracy claims are implied.
    """
    if "price" not in data:
        raise ValueError("Model unavailable: dataset does not have a recognized price field.")

    numeric = [c for c in NUMERIC_PREDICTORS if c in data and data[c].notna().sum() > 15]
    categorical = [c for c in CATEGORICAL_PREDICTORS if c in data and data[c].notna().sum() > 15 and data[c].nunique() > 1]
    predictors = numeric + categorical
    if not predictors:
        raise ValueError("At least one usable predictor is required to fit the model.")

    d = data.loc[data["price"].notna() & (data["price"] > 0), ["price", *predictors]].copy()
    if len(d) < 100:
        raise ValueError("At least 100 observations with positive prices are needed for modeling.")
    if len(d) > max_rows:
        d = d.sample(n=max_rows, random_state=seed)

    X, y = d[predictors], d["price"].astype(float)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=seed)
    steps = []
    if numeric:
        num_pipe = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])
        steps.append(("numeric", num_pipe, numeric))
    if categorical:
        cat_pipe = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                             ("onehot", OneHotEncoder(handle_unknown="ignore"))])
        steps.append(("categorical", cat_pipe, categorical))

    pipeline = Pipeline([("preprocessing", ColumnTransformer(steps)), ("model", Ridge(alpha=10.0))])
    model = TransformedTargetRegressor(regressor=pipeline, func=np.log, inverse_func=np.exp, check_inverse=False)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    baseline = DummyRegressor(strategy="median")
    baseline.fit(X_train, y_train)
    baseline_pred = baseline.predict(X_test)

    def scores(pred):
        return {
            "mae": float(mean_absolute_error(y_test, pred)),
            "rmse": float(np.sqrt(mean_squared_error(y_test, pred))),
            "r2": float(r2_score(y_test, pred)),
        }

    return {
        "model_metrics": scores(y_pred),
        "baseline_metrics": scores(baseline_pred),
        "features": predictors,
        "rows": len(d),
        "train_rows": len(X_train),
        "test_rows": len(X_test),
        "test_actual": np.asarray(y_test),
        "test_predicted": np.asarray(y_pred),
    }
