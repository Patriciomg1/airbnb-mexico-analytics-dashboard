import math

import pandas as pd
import pytest

from scripts.generate_demo_data import generate_demo
from src.data import prepare_listings
from src.modeling import fit_price_model


def test_model_reproducible():
    df = prepare_listings(generate_demo(900, seed=2026))
    a = fit_price_model(df)
    b = fit_price_model(df)
    assert a['train_rows'] == 720
    assert a['test_rows'] == 180
    for result in (a, b):
        assert set(result['model_metrics']) == {'mae', 'rmse', 'r2'}
        assert all(math.isfinite(x) for x in result['model_metrics'].values())
        assert result['model_metrics']['mae'] > 0
    assert a['model_metrics'] == b['model_metrics']


def test_price_required():
    with pytest.raises(ValueError, match='price'):
        fit_price_model(pd.DataFrame({'accommodates': [1, 2, 3]}))


def test_minimum_records():
    with pytest.raises(ValueError, match='100'):
        fit_price_model(prepare_listings(generate_demo(40)))
