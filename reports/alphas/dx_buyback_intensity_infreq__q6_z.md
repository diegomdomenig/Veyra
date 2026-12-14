# dx_buyback_intensity_infreq__q6_z

Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO [q=6, z].

Family D, catalogue idea CA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.78% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.15 | 0.09 | -0.04 | -0.09 | -0.26 | 0.02 | -0.16 | 0.04 | 0.09 | 0.14 | 0.31 | 0.17 | -0.12 | 0.17 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.32 | -0.20% | 0.58% | 4.6% |
| 2 | -0.06 | 0.28 | -0.12% | 0.42% | 3.4% |
| 5 | -0.10 | 0.21 | -0.20% | 0.37% | 3.0% |
| 10 | -0.14 | 0.17 | -0.27% | 0.34% | 2.7% |
| 20 | -0.15 | 0.15 | -0.29% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.17 | -0.16 | -0.17 | -0.16 | -0.19 | -0.18 | -0.17 | -0.14 | -0.15 | -0.14 | -0.14 | -0.12 | -0.12 | -0.13 | -0.16 | -0.13 | -0.13 | -0.14 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | 0.58 | 0.25 |
| 2013 | -0.57 | 0.42 | 0.04 |
| 2014 | 0.20 | -1.02 | -1.38 |
| 2015 | -1.00 | -1.54 | -1.89 |
| 2016 | 0.06 | 2.36 | 2.04 |
| 2017 | -0.49 | 0.51 | 0.10 |
| 2018 | 0.24 | -0.26 | -0.59 |
| 2019 | 0.37 | 0.86 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.32 | -0.22 |
