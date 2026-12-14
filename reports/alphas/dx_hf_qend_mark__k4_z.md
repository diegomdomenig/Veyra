# dx_hf_qend_mark__k4_z

Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity percentile, long over the last 4 session(s) of the quarter, short over the first 4 of the next; zero on other days [k=4, z].

Family D, catalogue idea O1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -1.71 |
| IC t-stat (Newey-West, 10 lags) | -1.79 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0051 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-0.83** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -3.00% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.40% |
| long leg / short leg excess return a year | -0.37% / -1.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.07 | 0.07 | -0.07 | 0.02 | -0.13 | 0.06 | -0.06 | -0.02 | 0.06 | 0.05 | 0.09 | 0.01 | -0.03 | 0.04 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | -0.24 | -1.03% | 0.84% | 6.7% |
| 2 | -1.12 | -0.40 | -2.18% | 1.16% | 9.2% |
| 5 | -0.93 | -0.29 | -2.13% | 1.22% | 9.7% |
| 10 | -0.85 | -0.33 | -2.36% | 1.18% | 9.4% |
| 20 | -0.83 | -0.44 | -3.00% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.19 | 0.21 | 0.55 | 0.66 | 0.77 | 0.34 | 0.05 | -0.27 | -0.56 | -0.38 | -0.28 | 0.36 | 0.33 | 0.16 | 0.18 | -0.38 | -0.09 | -0.04 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.54 | 1.35 | 0.77 |
| 2013 | -0.48 | -0.94 | -1.39 |
| 2014 | 0.12 | -0.78 | -1.10 |
| 2015 | 0.11 | -0.33 | -0.60 |
| 2016 | -0.71 | -0.24 | -0.66 |
| 2017 | -0.62 | -0.51 | -1.00 |
| 2018 | 0.18 | -0.50 | -0.89 |
| 2019 | -2.35 | -1.20 | -1.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.94 | 0.19 | 0.00 |
