import pandas as pd

def rate(x):
    return (x == 1).mean()


def yield_by_wafer(df):
    return df.groupby('wafer')['bin'].apply(rate)

def bin_by_wafer(df):
    return df.groupby(['wafer', 'bin']).size().unstack(fill_value=0)

