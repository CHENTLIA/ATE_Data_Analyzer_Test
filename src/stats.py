def cpk(series, lsl, usl):
    s = series.dropna()
    if (len(s) < 2):
        return None
    mean = s.mean()
    std = s.std()
    if std == 0:
        return float('inf') if lsl < mean < usl else 0.0
    return min((usl-mean)/(3*std), (mean-lsl)/(3*std))

def out_of_spec_ratio(series, lsl, usl):
    s = series.dropna()
    if (len(s) == 0):
        return 0
    return ((s < lsl) | (s > usl)).mean()
