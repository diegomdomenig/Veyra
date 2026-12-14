# dx_div_raise_miss__h32_z

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=32, z].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 5.8% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year | 0.64% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.12 | -0.06 | 0.02 | 0.06 | 0.20 | 0.04 | 0.12 | -0.05 | -0.17 | -0.07 | -0.07 | -0.12 | 0.05 | 0.08 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.18 | -1.44% | 1.62% | 12.9% |
| 2 | -0.26 | 0.32 | -0.60% | 1.09% | 8.7% |
| 5 | -0.06 | 0.45 | -0.13% | 0.89% | 7.1% |
| 10 | -0.04 | 0.43 | -0.09% | 0.73% | 5.8% |
| 20 | -0.17 | 0.27 | -0.32% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.18 | 0.19 | 0.21 | 0.24 | 0.17 | 0.22 | 0.13 | 0.19 | 0.16 | 0.22 | 0.16 | 0.18 | 0.18 | 0.16 | 0.19 | 0.20 | 0.17 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | -0.49 | -0.96 |
| 2013 | -0.02 | 0.19 | -0.34 |
| 2014 | 0.14 | 0.19 | -0.33 |
| 2015 | -0.22 | 2.64 | 2.22 |
| 2016 | -0.45 | -0.66 | -1.11 |
| 2017 | 0.23 | 1.32 | 0.83 |
| 2018 | 0.45 | 1.02 | 0.50 |
| 2019 | 0.27 | -0.80 | -1.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.06 | 0.20 |
