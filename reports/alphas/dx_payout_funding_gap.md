# dx_payout_funding_gap

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=252, rank].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0081 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | -0.20% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.00 | 0.05 | 0.05 | -0.06 | 0.21 | 0.03 | 0.17 | 0.00 | -0.12 | -0.18 | 0.10 | -0.26 | -0.00 | 0.14 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.18 | -0.98% | 0.42% | 3.3% |
| 2 | -0.51 | -0.17 | -0.88% | 0.33% | 2.6% |
| 5 | -0.50 | -0.18 | -0.86% | 0.30% | 2.4% |
| 10 | -0.47 | -0.15 | -0.80% | 0.29% | 2.3% |
| 20 | -0.39 | -0.08 | -0.66% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.01 | 0.01 | 0.02 | -0.00 | -0.01 | -0.00 | -0.00 | -0.02 | -0.02 | -0.02 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | 0.00 | -0.01 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | 1.42 | 1.12 |
| 2013 | 0.33 | -0.51 | -0.88 |
| 2014 | 0.24 | 0.84 | 0.50 |
| 2015 | 0.24 | 1.92 | 1.63 |
| 2016 | -0.28 | -1.23 | -1.51 |
| 2017 | 0.25 | -0.93 | -1.29 |
| 2018 | 0.07 | -0.94 | -1.25 |
| 2019 | -0.15 | -1.40 | -1.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.11 | -0.01 |
