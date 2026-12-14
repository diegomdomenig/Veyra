# dx_buyback_intensity_infreq

Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO [q=12, rank].

Family D, catalogue idea CA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.29% |
| long leg / short leg excess return a year | 0.89% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.24 | 0.15 | -0.07 | -0.17 | -0.25 | 0.02 | -0.17 | 0.08 | 0.16 | 0.14 | 0.38 | 0.15 | -0.11 | 0.24 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.48 | -0.02% | 0.34% | 2.7% |
| 2 | 0.06 | 0.51 | 0.08% | 0.29% | 2.3% |
| 5 | 0.07 | 0.50 | 0.08% | 0.27% | 2.1% |
| 10 | 0.07 | 0.49 | 0.08% | 0.26% | 2.0% |
| 20 | 0.07 | 0.49 | 0.09% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.13 | -0.13 | -0.13 | -0.14 | -0.14 | -0.15 | -0.14 | -0.14 | -0.13 | -0.13 | -0.13 | -0.14 | -0.14 | -0.15 | -0.14 | -0.14 | -0.13 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | 0.14 | -0.30 |
| 2013 | -0.19 | 0.43 | -0.03 |
| 2014 | -0.04 | -0.82 | -1.27 |
| 2015 | -0.82 | -0.42 | -0.83 |
| 2016 | 0.24 | 1.89 | 1.52 |
| 2017 | -0.23 | 1.05 | 0.59 |
| 2018 | 0.03 | 0.48 | 0.07 |
| 2019 | 0.05 | 0.80 | 0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.24 | -0.17 |
