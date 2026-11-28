import pandas as pd

from process import yield_by_wafer, bin_by_wafer

def test_yield_by_wafer_simple():
    df = pd.DataFrame({
        'wafer': ['W01', 'W01','W01', 'W01'],
        'bin': [1, 1, 2, 3]
    })

    result = yield_by_wafer(df)
    assert result['W01'] == 0.5

def test_yield_by_wafer_all_pass():
    df = pd.DataFrame({
        'wafer': ['W01', 'W02'],
        'bin': [1, 1]
    })

    assert yield_by_wafer(df)['W01'] == 1.0


def test_bin_by_wafer_shape():
    df = pd.DataFrame({
        'wafer': ['W01', 'W01', 'W02'],
        'bin': [1, 2, 1]
    })

    result = bin_by_wafer(df)

    assert result.loc['W01', 1] == 1
    assert result.loc['W01', 2] == 1
    assert result.loc['W02', 1] == 1