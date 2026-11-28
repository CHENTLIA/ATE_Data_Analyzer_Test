# from stats import cpk

# import pandas as pd

# import pytest

# def test_cpk_normal():
#     s = pd.Series([1.0, 1.0, 1.0, 1.0])
#     res = cpk(s, 0.9, 1.1)

#     assert res == float('inf')

# def test_assert_demo():
#     assert 1 == 1
#     assert len([1, 2, 3]) == 3

# def test_zero_division():
#     with pytest.raises(ZeroDivisionError):
#         1 / 0

# def test_write_csv(tmp_path):
#     p = tmp_path / 'test.csv'
#     p.write_text('a,b\n1,2\n')
#     assert p.read_text() == 'a,b\n1,2\n'


import pandas as pd

from stats import cpk, out_of_spec_ratio

def test_cpk_std_zero_inside_spec():
    s = pd.Series([1.0, 1.0, 1.0])
    assert cpk(s, 0.9, 1.1) == float('inf')

def test_cpk_std_zero_outside_spec():
    s = pd.Series([2.0, 2.0, 2.0])
    assert cpk(s, 0.9, 1.1) == 0.0

def test_cpk_empty_returns_none():
    s = pd.Series([], dtype=float)
    assert cpk(s, 0.9, 1.1) is None

def test_cpk_normal_case():
    s = pd.Series([1.0, 1.0, 1.0, 1.0])

    s2 = pd.Series([0.98, 1.00, 1.02, 0.99, 1.01])

    result = cpk(s2, 0.9, 1.1)

    assert result > 0

def test_oos_all_inside():
    s = pd.Series([1.0, 1.0, 1.0])
    assert out_of_spec_ratio(s, 0.9, 1.1) == 0.0

def test_oos_all_outside():
    s = pd.Series([2.0, 2.0])
    assert out_of_spec_ratio(s, 0.9, 1.1) == 1.0

def test_oos_half():
    s = pd.Series([1.0, 2.0])
    assert out_of_spec_ratio(s, 0.9, 1.1) == 0.5

def test_oos_empty():
    s = pd.Series([], dtype=float)

    assert out_of_spec_ratio(s, 0.9, 1.1) == 0.0

def test_oos_ignore_nan():
    s = pd.Series([1.0, None, 2.0])
    assert out_of_spec_ratio(s, 0.9, 1.1) == 0.5
