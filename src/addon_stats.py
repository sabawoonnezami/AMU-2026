"""Small statistics helpers for REM-9 (no external dependency beyond numpy/scipy).
mann_kendall: Mann-Kendall test with tie correction; optional Yue & Wang (2004) variance correction for lag-1
autocorrelation of the Sen-detrended series (only applied when r1 is significant at 5%).
sens_slope: Sen (1968) median of pairwise slopes with 95% CI (Gilbert 1987 rank method).
spi: Standardised Precipitation Index (McKee et al. 1993) on k-month sums, gamma fit per calendar month
     with zero-probability mixture, fitted on a stated baseline period."""
import numpy as np
from scipy import stats

def sens_slope(y, x=None):
    y = np.asarray(y, float); x = np.arange(len(y), dtype=float) if x is None else np.asarray(x, float)
    ok = ~np.isnan(y); y, x = y[ok], x[ok]
    i, j = np.triu_indices(len(y), 1)
    s = (y[j] - y[i]) / (x[j] - x[i])
    s.sort()
    n = len(y); N = len(s)
    var = _var_s(y)
    c = 1.96 * np.sqrt(var)
    lo_i = int(np.floor((N - c) / 2)); hi_i = int(np.ceil((N + c) / 2))
    lo = s[max(lo_i - 1, 0)] if N else np.nan; hi = s[min(hi_i, N - 1)] if N else np.nan
    return float(np.median(s)), float(lo), float(hi), float(np.median(y - np.median(s) * x))

def _var_s(y):
    n = len(y)
    _, counts = np.unique(y, return_counts=True)
    return (n * (n - 1) * (2 * n + 5) - np.sum(counts * (counts - 1) * (2 * counts + 5))) / 18.0

def mann_kendall(y, x=None, autocorr=True):
    y = np.asarray(y, float); x = np.arange(len(y), dtype=float) if x is None else np.asarray(x, float)
    ok = ~np.isnan(y); y, x = y[ok], x[ok]
    n = len(y)
    if n < 8:
        return dict(n=n, S=np.nan, Z=np.nan, p=np.nan, r1=np.nan, corrected=False)
    S = 0.0
    for k in range(n - 1):
        S += np.sign(y[k + 1:] - y[k]).sum()
    var = _var_s(y)
    r1 = np.nan; corrected = False
    if autocorr:
        b = sens_slope(y, x)[0]
        d = y - b * x
        d = d - d.mean()
        r1 = float(np.sum(d[1:] * d[:-1]) / np.sum(d * d)) if np.sum(d * d) > 0 else 0.0
        lim = (-1 - 1.96 * np.sqrt(n - 2)) / (n - 1), (-1 + 1.96 * np.sqrt(n - 2)) / (n - 1)
        if r1 > lim[1] or r1 < lim[0]:
            nn = 1 + 2 * ((r1 ** (n + 1)) - n * r1 ** 2 + (n - 1) * r1) / (n * (r1 - 1) ** 2)
            var = var * max(nn, 1e-6)
            corrected = True
    Z = (S - np.sign(S)) / np.sqrt(var) if S != 0 else 0.0
    p = 2 * (1 - stats.norm.cdf(abs(Z)))
    return dict(n=n, S=float(S), Z=float(Z), p=float(p), r1=r1, corrected=corrected)

def trend(y, x):
    mk = mann_kendall(y, x)
    b, lo, hi, a = sens_slope(y, x)
    return dict(mk, sen_slope=b, sen_lo95=lo, sen_hi95=hi, intercept=a)

def spi(monthly, k=12, base=None):
    """monthly: 1-D array of monthly precip in calendar order starting in January. base: (i0, i1) index slice
    of the baseline used for fitting. Returns array (NaN for first k-1 months)."""
    p = np.asarray(monthly, float)
    acc = np.full(len(p), np.nan)
    for t in range(k - 1, len(p)):
        acc[t] = p[t - k + 1:t + 1].sum()
    out = np.full(len(p), np.nan)
    i0, i1 = base if base else (0, len(p))
    for m in range(12):
        idx = np.arange(m, len(p), 12)
        fit = [v for t, v in zip(idx, acc[idx]) if i0 <= t < i1 and not np.isnan(v)]
        fit = np.array(fit)
        if len(fit) < 10:
            continue
        q = np.mean(fit == 0)
        pos = fit[fit > 0]
        a, loc, sc = stats.gamma.fit(pos, floc=0)
        for t in idx:
            v = acc[t]
            if np.isnan(v):
                continue
            H = q + (1 - q) * stats.gamma.cdf(v, a, loc=0, scale=sc) if v > 0 else q
            H = min(max(H, 1e-6), 1 - 1e-6)
            out[t] = stats.norm.ppf(H)
    return out
