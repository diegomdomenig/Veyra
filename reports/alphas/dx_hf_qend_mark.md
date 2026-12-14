# dx_hf_qend_mark

Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity percentile, long over the last 1 session(s) of the quarter, short over the first 1 of the next; zero on other days [k=1, rank].

Family D, catalogue idea O1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | -0.39 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -4.40% |
| daily turnover | 12.3% |
| cost-model cost a year | 6.82% |
| long leg / short leg excess return a year | -4.57% / 1.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.06 | 0.02 | -0.01 | 0.04 | -0.01 | 0.05 | -0.02 | -0.01 | 0.06 | -0.02 | -0.02 | -0.02 | 0.00 | 0.01 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 0.18 | -0.75% | 0.80% | 6.4% |
| 2 | -0.65 | -0.39 | -4.40% | 1.55% | 12.3% |
| 5 | -0.67 | -0.16 | -1.78% | 1.12% | 8.9% |
| 10 | -0.88 | -0.17 | -1.56% | 1.01% | 8.0% |
| 20 | -0.89 | -0.21 | -1.64% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.42 | 0.41 | 0.00 | -0.10 | 0.58 | -0.04 | 0.27 | -0.18 | 0.26 | -0.93 | -0.89 | 1.05 | -0.06 | -0.57 | 1.75 | -1.70 | 0.83 | 0.37 | -0.48 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.20 | 0.81 | 0.55 |
| 2013 | -0.91 | 0.13 | -0.13 |
| 2014 | 1.11 | -0.09 | -0.41 |
| 2015 | 1.17 | -0.69 | -0.95 |
| 2016 | 0.01 | 0.03 | -0.23 |
| 2017 | -0.63 | -1.31 | -1.59 |
| 2018 | -0.15 | -0.70 | -1.07 |
| 2019 | 0.19 | -1.09 | -1.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.18 | -0.64 |
