# dx_hf_qend_mark__k4_rank

Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity percentile, long over the last 4 session(s) of the quarter, short over the first 4 of the next; zero on other days [k=4, rank].

Family D, catalogue idea O1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 11.6% |
| cost-model cost a year | 5.87% |
| long leg / short leg excess return a year | -1.97% / 3.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.04 | -0.03 | -0.06 | -0.04 | -0.11 | 0.02 | -0.04 | -0.01 | 0.04 | 0.06 | 0.03 | -0.01 | -0.04 | 0.03 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | -0.14 | -0.95% | 0.84% | 6.7% |
| 2 | 0.01 | 0.33 | 0.04% | 1.46% | 11.6% |
| 5 | -0.52 | 0.05 | -1.30% | 1.18% | 9.3% |
| 10 | -1.04 | -0.36 | -2.18% | 1.19% | 9.5% |
| 20 | -1.09 | -0.57 | -2.85% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | 0.26 | 0.62 | 0.72 | 0.72 | 0.68 | 0.53 | 0.29 | -0.30 | -0.61 | -0.88 | -0.88 | 0.09 | 0.06 | 0.30 | 0.70 | -0.11 | 0.34 | -0.02 | -0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.17 | -0.73 | -1.03 |
| 2013 | 0.25 | -0.65 | -0.95 |
| 2014 | 0.78 | -0.36 | -0.77 |
| 2015 | 0.03 | 0.71 | 0.43 |
| 2016 | -0.26 | 1.02 | 0.73 |
| 2017 | -0.42 | 0.97 | 0.60 |
| 2018 | 1.00 | 0.87 | 0.44 |
| 2019 | -2.29 | 0.72 | 0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.77 | -0.24 | -0.24 |
