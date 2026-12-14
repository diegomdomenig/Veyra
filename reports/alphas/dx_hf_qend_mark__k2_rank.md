# dx_hf_qend_mark__k2_rank

Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity percentile, long over the last 2 session(s) of the quarter, short over the first 2 of the next; zero on other days [k=2, rank].

Family D, catalogue idea O1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 11.7% |
| cost-model cost a year | 5.88% |
| long leg / short leg excess return a year | -1.97% / 3.82% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.04 | -0.02 | -0.05 | -0.03 | -0.10 | 0.01 | -0.03 | -0.01 | 0.03 | 0.05 | 0.03 | -0.01 | -0.04 | 0.02 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.25 | -0.73% | 0.82% | 6.5% |
| 2 | 0.03 | 0.33 | 0.14% | 1.47% | 11.7% |
| 5 | -0.51 | -0.00 | -1.43% | 1.18% | 9.4% |
| 10 | -0.87 | -0.27 | -2.02% | 1.15% | 9.1% |
| 20 | -0.95 | -0.47 | -2.87% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | 0.56 | 0.59 | 0.15 | 0.22 | 0.53 | 0.39 | 0.19 | 0.14 | -0.28 | -1.22 | -0.84 | 0.60 | 0.17 | 0.26 | 0.60 | -0.51 | 0.14 | 0.48 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.83 | -0.76 | -1.05 |
| 2013 | 0.99 | -0.67 | -0.96 |
| 2014 | 1.36 | 0.52 | 0.12 |
| 2015 | -0.59 | 0.67 | 0.40 |
| 2016 | -0.78 | 0.87 | 0.59 |
| 2017 | -0.95 | 0.58 | 0.24 |
| 2018 | 1.55 | 0.74 | 0.33 |
| 2019 | -2.18 | 0.68 | 0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.73 | -0.25 | -0.41 |
