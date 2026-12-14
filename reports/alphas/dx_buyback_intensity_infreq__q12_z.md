# dx_buyback_intensity_infreq__q12_z

Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO [q=12, z].

Family D, catalogue idea CA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.85% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.17 | 0.09 | -0.04 | -0.09 | -0.30 | 0.01 | -0.17 | 0.02 | 0.10 | 0.18 | 0.35 | 0.20 | -0.12 | 0.22 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.48 | 0.12% | 0.54% | 4.3% |
| 2 | 0.12 | 0.47 | 0.23% | 0.40% | 3.2% |
| 5 | 0.10 | 0.42 | 0.19% | 0.36% | 2.8% |
| 10 | 0.08 | 0.39 | 0.16% | 0.33% | 2.6% |
| 20 | 0.09 | 0.39 | 0.17% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.03 | -0.04 | -0.02 | -0.05 | -0.04 | -0.04 | -0.02 | -0.02 | -0.02 | -0.01 | 0.00 | 0.02 | 0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -0.00 | -0.35 |
| 2013 | -0.16 | 1.79 | 1.41 |
| 2014 | 0.21 | -0.69 | -1.05 |
| 2015 | -1.03 | -1.46 | -1.80 |
| 2016 | 0.11 | 2.43 | 2.11 |
| 2017 | -0.13 | 0.76 | 0.36 |
| 2018 | 0.42 | 0.17 | -0.18 |
| 2019 | 0.39 | 0.73 | 0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.21 | -0.04 |
