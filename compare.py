"""Compare direct IC functions on one synthetic date. Run with Python 3.11."""

import warnings

import numpy as np
import pandas as pd
from alphalens.performance import factor_information_coefficient
from qlib.contrib.eva.alpha import calc_ic
from scipy.stats import ConstantInputWarning, pearsonr, spearmanr


def cases():
    index = pd.MultiIndex.from_product(
        [[pd.Timestamp('2024-01-02')], list('ABCDE')], names=['date', 'asset']
    )
    base = pd.DataFrame({
        'factor': [100, 80, 60, 40, 20],
        '1D': [0.10, 0.003, 0.002, 0.001, 0.0],  # Decimal forward returns
    }, index=index)
    tied = base.assign(factor=[100, 60, 60, 40, 20])
    missing = base.copy()
    missing.loc[(slice(None), 'A'), '1D'] = np.nan
    return {
        'base': base,
        'ties': tied,
        'missing': missing,
        'paired': missing.dropna(),
        'constant': base.assign(factor=60),
    }


def measure(frame):
    scores, returns = frame['factor'], frame['1D']
    ic, rank_ic = calc_ic(scores, returns, date_col='date')
    return [
        ic.item(), rank_ic.item(),
        factor_information_coefficient(frame)['1D'].item(),
        pearsonr(scores, returns).statistic, spearmanr(scores, returns).statistic,
    ]


def main():
    p, t, r = 0.7248202338698195, 0.8422769534266602, 0.9746794344808963
    expected = {
        'base': [p, 1, 1, p, 1],
        'ties': [t, r, r, t, r],
        'missing': [1, 1, np.nan, np.nan, np.nan],
        'paired': [1] * 5,
        'constant': [np.nan] * 5,
    }
    print('case       rows pairs   Qlib IC  Qlib Rank  Alphalens  SciPy (P)  SciPy (S)')
    for name, frame in cases().items():
        with warnings.catch_warnings():
            if name == 'constant':  # Zero variance: the expected answer is undefined.
                warnings.simplefilter('ignore', ConstantInputWarning)
                warnings.filterwarnings('ignore', 'invalid value encountered in divide', RuntimeWarning)
            values = measure(frame)
        np.testing.assert_allclose(values, expected[name], atol=1e-12, rtol=0, equal_nan=True,
                                   err_msg=name)
        print(f'{name:10} {len(frame):4} {len(frame.dropna()):5}',
              ' '.join(f'{v:10.6f}' for v in values))


if __name__ == '__main__':
    main()
