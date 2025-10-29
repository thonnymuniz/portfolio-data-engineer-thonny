import pandas as pd
from src.etl import clean_df

def test_clean_df_filters_and_types():
    df = pd.DataFrame({
        'id': [1, 2, 2, None],
        'title': ['  test ', 'xyz', 'xyz', 'nope'],
        'genre': [' drama', 'ACTION', 'ACTION', 'doc'],
        'year': [1999, 2005, 2005, 2010],
        'rating': ['8.0', 'bad', '9.0', '7.0']
    })
    out = clean_df(df, min_year=2000)
    # remove 1999, remove duplicado id=2, remove id None
    assert len(out) == 1
    row = out.iloc[0]
    assert row['id'] == 2
    assert row['title'] == 'Xyz'
    assert row['genre'] == 'Action'
    assert row['rating'] == 9.0
