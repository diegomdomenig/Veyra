# dx_hf_qend_mark__k1_z

Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity percentile, long over the last 1 session(s) of the quarter, short over the first 1 of the next; zero on other days [k=1, z].

Family D, catalogue idea O1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -1.85 |
| IC t-stat (Newey-West, 10 lags) | -1.96 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0057 / -1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 7.7% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year | -0.05% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.18 | 0.15 | -0.12 | 0.03 | -0.18 | 0.11 | -0.12 | 0.01 | 0.16 | 0.05 | 0.10 | -0.03 | -0.04 | 0.12 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 0.11 | -0.77% | 0.80% | 6.4% |
| 2 | -1.01 | -0.34 | -1.86% | 1.00% | 7.9% |
| 5 | -0.91 | -0.25 | -1.68% | 0.98% | 7.8% |
| 10 | -0.85 | -0.19 | -1.58% | 0.98% | 7.8% |
| 20 | -0.77 | -0.12 | -1.46% | 0.98% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | 0.15 | 0.10 | 0.44 | -0.33 | 0.87 | -0.34 | 0.19 | 0.12 | -0.56 | -0.30 | -0.20 | 0.76 | -0.11 | -0.46 | 1.34 | -1.20 | -0.06 | 0.09 | 0.65 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.19 | 0.90 | 0.23 |
| 2013 | -1.04 | -0.63 | -1.35 |
| 2014 | -0.43 | -0.36 | -1.12 |
| 2015 | 0.95 | 0.31 | -0.30 |
| 2016 | 0.37 | -0.51 | -1.13 |
| 2017 | -0.80 | -0.36 | -0.96 |
| 2018 | -2.30 | 0.91 | 0.25 |
| 2019 | -1.56 | -1.30 | -1.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | 0.57 | -1.06 |
