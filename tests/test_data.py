import io
import zipfile

import pandas as pd
import pytest

from src.data import missingness_table, prepare_listings, read_archive, read_uploaded_csv
from scripts.generate_demo_data import generate_demo


def test_demo_reproducible_and_nonempty():
    a = generate_demo(250, seed=7)
    b = generate_demo(250, seed=7)
    pd.testing.assert_frame_equal(a, b)
    assert a['price'].gt(0).all()
    assert a['city'].nunique() > 1


def test_cleaning_retains_supported_fields_only():
    raw = pd.DataFrame({
        'Precio MXN': ['$1,200.00', '850'], 'Bethrooms': ['2', '1'],
        'Bathrooms': ['1.5 baths', '2 baths'],
        'host_email': ['private@example.com', 'private2@example.com'],
        'Accommodates': [4, 2],
    })
    df = prepare_listings(raw)
    assert 'host_email' not in df.columns
    assert df['price'].tolist() == [1200.0, 850.0]
    assert df['bedrooms'].tolist() == [2, 1]
    assert df['bathrooms'].tolist() == [1.5, 2.0]


def test_uploaded_csv():
    raw = b'price,accommodates\n100,2\n200,3\n'
    df = read_uploaded_csv(raw)
    assert df.shape == (2, 2)


def test_read_csv_from_zip(tmp_path):
    z = tmp_path / 'listings.zip'
    with zipfile.ZipFile(z, 'w') as archive:
        archive.writestr('subfolder/source.csv', 'price,city\n100,Puebla\n200,CDMX\n')
    df, name = read_archive(z)
    assert name == 'subfolder/source.csv'
    assert df['price'].tolist() == [100, 200]


def test_invalid_fields_raise():
    with pytest.raises(ValueError, match='No supported'):
        prepare_listings(pd.DataFrame({'only_secret': [1]}))


def test_missingness():
    df = pd.DataFrame({'a': [1, None], 'b': [1, 2]})
    result = missingness_table(df)
    assert result.loc[result['Column'] == 'a', 'Missing (%)'].iloc[0] == 50.0
