# dx_div_raise_miss__h126_z

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=126, z].

Family D, catalogue idea CA12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 0.36% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.13 | -0.08 | 0.04 | 0.09 | 0.23 | 0.01 | 0.13 | -0.07 | -0.18 | -0.07 | -0.08 | -0.13 | 0.05 | 0.10 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.09 | -0.95% | 0.87% | 6.9% |
| 2 | -0.40 | 0.06 | -0.77% | 0.63% | 5.0% |
| 5 | -0.34 | 0.08 | -0.64% | 0.55% | 4.3% |
| 10 | -0.35 | 0.05 | -0.64% | 0.48% | 3.8% |
| 20 | -0.46 | -0.07 | -0.79% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | 0.03 | -0.01 | -0.04 | -0.04 | -0.03 | -0.04 | 0.00 | 0.05 | 0.07 | 0.09 | 0.10 | 0.11 | 0.09 | 0.08 | 0.11 | 0.15 | 0.12 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.05 | -0.91 | -1.28 |
| 2013 | -0.05 | 0.93 | 0.49 |
| 2014 | 0.26 | -0.95 | -1.42 |
| 2015 | -0.09 | 1.60 | 1.22 |
| 2016 | -0.38 | -0.10 | -0.52 |
| 2017 | -0.31 | 1.22 | 0.69 |
| 2018 | 0.43 | 0.16 | -0.30 |
| 2019 | 0.08 | -1.00 | -1.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.14 | 0.10 |
