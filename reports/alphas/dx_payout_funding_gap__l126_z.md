# dx_payout_funding_gap__l126_z

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=126, z].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.65 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0118 / 3.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | -0.43% / 0.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | -0.00 | 0.05 | 0.05 | -0.08 | 0.29 | 0.06 | 0.20 | 0.01 | -0.15 | -0.28 | 0.09 | -0.33 | 0.06 | 0.24 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.13 | -1.10% | 0.53% | 4.2% |
| 2 | -0.35 | -0.10 | -0.88% | 0.39% | 3.1% |
| 5 | -0.38 | -0.14 | -0.95% | 0.35% | 2.8% |
| 10 | -0.42 | -0.19 | -1.04% | 0.32% | 2.6% |
| 20 | -0.44 | -0.21 | -1.07% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.23 | -0.26 | -0.25 | -0.23 | -0.25 | -0.26 | -0.27 | -0.26 | -0.24 | -0.24 | -0.23 | -0.23 | -0.25 | -0.26 | -0.28 | -0.26 | -0.26 | -0.27 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 0.95 | 0.70 |
| 2013 | -0.37 | -0.97 | -1.27 |
| 2014 | 0.06 | 1.92 | 1.62 |
| 2015 | -0.31 | 2.07 | 1.83 |
| 2016 | -0.14 | -1.52 | -1.73 |
| 2017 | -0.20 | -1.10 | -1.41 |
| 2018 | -0.16 | -0.41 | -0.69 |
| 2019 | -0.48 | -1.39 | -1.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.39 | -0.12 |
