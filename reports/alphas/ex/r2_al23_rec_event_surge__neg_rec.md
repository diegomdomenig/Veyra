# r2_al23_rec_event_surge__neg_rec

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0); eligible set: companies with a mapped recall in the trailing 1,008 sessions only.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.86 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 12% / 54% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 1.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.83 |
| residual Sharpe after momentum and reversal | 0.86 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.77 |
| rank IC x 100 | 0.46 | 0.47 |
| IC t-stat | 2.20 | 2.24 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.83 |
| Sharpe, gross, best-net half-life | 0.86 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.67 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.86** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.86 | 0.85 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.03 | 0.06 | -0.03 | -0.08 | 0.01 | 0.00 | 0.03 | 0.01 | -0.02 | -0.03 | -0.01 | -0.04 | -0.03 | 0.02 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.66 | 0.86 | 2.09% | 0.43% | 3.4% |
| 2 | 0.67 | 0.86 | 2.13% | 0.39% | 3.1% |
| 5 | 0.63 | 0.82 | 2.02% | 0.36% | 2.9% |
| 10 | 0.63 | 0.80 | 1.99% | 0.34% | 2.7% |
| 20 | 0.60 | 0.77 | 1.90% | 0.32% | 2.5% |
| 40 | 0.50 | 0.67 | 1.57% | 0.31% | 2.4% |
| 60 | 0.41 | 0.57 | 1.29% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.48 | 0.43 | 0.40 | 0.39 | 0.41 | 0.38 | 0.38 | 0.38 | 0.35 | 0.37 | 0.37 | 0.34 | 0.34 | 0.36 | 0.37 | 0.35 | 0.38 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.83 | -0.06 | -0.30 | -0.01 | -0.26 | -0.06 | -0.30 |
| 2014 | 0.68 | 0.63 | 0.38 | 0.51 | 0.25 | 0.63 | 0.38 |
| 2015 | 0.71 | 1.90 | 1.69 | 1.92 | 1.69 | 1.90 | 1.69 |
| 2016 | 0.63 | 0.33 | 0.13 | 0.01 | -0.20 | 0.33 | 0.13 |
| 2017 | -0.49 | -0.85 | -1.06 | -0.77 | -1.00 | -0.85 | -1.06 |
| 2018 | 0.86 | 1.32 | 1.10 | 1.57 | 1.33 | 1.32 | 1.10 |
| 2019 | 1.03 | 1.71 | 1.54 | 1.73 | 1.55 | 1.71 | 1.54 |
| 2020 | 0.45 | 1.63 | 1.44 | 1.64 | 1.45 | 1.63 | 1.44 |
| 2021 | 1.09 | 1.07 | 0.89 | 1.11 | 0.92 | 1.07 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.48% against 2.75%).
- Against the market: long side 1.32% a year (Sharpe 0.28), short side 1.44% (Sharpe 0.28; positive = its names lagged the market); long share 48%. Raw: long 8.21%, short -5.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.83% | 0.48 | 0.17 |
| mid | 46% | 1.28% | 0.67 | 0.21 |
| high | 23% | 0.64% | 0.30 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.371% | 13.5% | 1616 |
| MNK@2013-07-01 | MNK | 0.293% | 10.7% | 1050 |
| AKN@2004-11-24 | AKRX | 0.234% | 8.5% | 1047 |
| LCI@2004-01-02 | LCI | 0.215% | 7.8% | 484 |
| WPI@2004-01-02 |  | -0.213% | -7.7% | 1865 |
| VRX@2004-01-02 | BHC | 0.210% | 7.6% | 2266 |
| HTWR@2009-02-25 |  | 0.197% | 7.2% | 820 |
| MYL@2004-01-02 |  | 0.178% | 6.5% | 1993 |
| ABT@2004-01-02 | ABT | -0.178% | -6.5% | 2266 |
| NUVA@2004-05-13 | NUVA | 0.175% | 6.4% | 1392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02053 | -60.0% | 1.2319% | 4.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01860 | -54.0% | 1.0048% | 3.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01888 | -51.5% | 0.9718% | 3.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02140 | -44.4% | 0.9507% | 3.5% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01512 | -58.7% | 0.8878% | 3.2% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01287 | -57.8% | -0.7438% | -2.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01546 | 46.8% | -0.7235% | -2.6% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02148 | -33.3% | 0.7146% | 2.6% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01843 | 38.3% | -0.7068% | -2.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00747 | 92.8% | 0.6927% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 90% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.49% against 2.74%).
- Against the market: long side 1.36% a year (Sharpe 0.29), short side 1.39% (Sharpe 0.27; positive = its names lagged the market); long share 49%. Raw: long 8.25%, short -5.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.80% | 0.47 | 0.17 |
| mid | 46% | 1.27% | 0.66 | 0.21 |
| high | 24% | 0.67% | 0.32 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.374% | 13.6% | 1616 |
| AKN@2004-11-24 | AKRX | 0.274% | 10.0% | 1047 |
| MNK@2013-07-01 | MNK | 0.274% | 10.0% | 1050 |
| LCI@2004-01-02 | LCI | 0.224% | 8.2% | 484 |
| WPI@2004-01-02 |  | -0.200% | -7.3% | 1865 |
| VRX@2004-01-02 | BHC | 0.193% | 7.0% | 2266 |
| ABT@2004-01-02 | ABT | -0.186% | -6.8% | 2266 |
| MYL@2004-01-02 |  | 0.179% | 6.5% | 1993 |
| NUVA@2004-05-13 | NUVA | 0.177% | 6.4% | 1388 |
| HTWR@2009-02-25 |  | 0.164% | 6.0% | 820 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02046 | -60.0% | 1.2274% | 4.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01807 | -54.0% | 0.9758% | 3.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01873 | -51.5% | 0.9639% | 3.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02138 | -44.4% | 0.9499% | 3.5% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01512 | -58.7% | 0.8876% | 3.2% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01436 | 52.6% | -0.7558% | -2.8% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.02098 | -35.2% | 0.7377% | 2.7% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01269 | -57.8% | -0.7335% | -2.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01519 | 46.8% | -0.7107% | -2.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00747 | 92.8% | 0.6930% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | -0.04 |

## Trials

Trials in this window, every evaluation counted: **25,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
