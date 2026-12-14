# dx_guide_own_drift

Own guidance news: Jev guidance-category articles scored by the mean of direction (P(up) - P(down)) and centred surprise, from the known session, linear decay over h sessions [h=20, rank].

Family D, catalogue idea NW9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0086 / 4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.70% / -0.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | 0.18 | -0.03 | 0.01 | 0.04 | 0.47 | -0.06 | 0.20 | 0.03 | -0.16 | -0.11 | -0.15 | -0.08 | 0.14 | 0.27 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.44 | -1.74% | 2.25% | 17.8% |
| 2 | -0.92 | 0.16 | -1.53% | 1.55% | 12.3% |
| 5 | -0.76 | 0.16 | -1.23% | 1.23% | 9.8% |
| 10 | -0.56 | 0.22 | -0.86% | 0.95% | 7.5% |
| 20 | -0.30 | 0.32 | -0.46% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.25 | 0.26 | 0.34 | 0.21 | 0.09 | 0.11 | 0.01 | 0.05 | 0.07 | 0.08 | 0.08 | 0.09 | 0.04 | 0.03 | -0.03 | -0.02 | 0.09 | 0.11 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.64 | 0.20 | -0.50 |
| 2013 | -0.20 | -1.16 | -1.96 |
| 2014 | 0.24 | -0.33 | -1.01 |
| 2015 | 0.58 | 1.93 | 1.35 |
| 2016 | 0.14 | -0.54 | -1.07 |
| 2017 | 0.88 | 2.69 | 1.97 |
| 2018 | 0.14 | 0.64 | -0.02 |
| 2019 | 0.52 | -0.51 | -0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.22 | 0.19 |
