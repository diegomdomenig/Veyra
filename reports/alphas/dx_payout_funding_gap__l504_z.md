# dx_payout_funding_gap__l504_z

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=504, z].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.41 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0123 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | -0.36% / 0.65% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | -0.01 | 0.05 | 0.05 | -0.07 | 0.21 | 0.06 | 0.19 | -0.01 | -0.16 | -0.20 | 0.06 | -0.24 | 0.04 | 0.15 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.03 | -0.77% | 0.61% | 4.8% |
| 2 | -0.12 | 0.12 | -0.35% | 0.43% | 3.4% |
| 5 | -0.11 | 0.11 | -0.31% | 0.38% | 3.0% |
| 10 | -0.11 | 0.11 | -0.29% | 0.34% | 2.7% |
| 20 | -0.11 | 0.10 | -0.29% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.27 | -0.27 | -0.29 | -0.30 | -0.28 | -0.26 | -0.29 | -0.28 | -0.30 | -0.31 | -0.29 | -0.32 | -0.32 | -0.33 | -0.29 | -0.28 | -0.30 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.84 | 0.98 | 0.81 |
| 2013 | -0.06 | -0.57 | -0.88 |
| 2014 | 0.01 | 1.07 | 0.81 |
| 2015 | -0.63 | 1.94 | 1.73 |
| 2016 | 0.03 | -0.87 | -1.05 |
| 2017 | -0.22 | -0.92 | -1.18 |
| 2018 | 0.21 | -0.73 | -0.97 |
| 2019 | -0.28 | -0.48 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.44 | -0.18 |
