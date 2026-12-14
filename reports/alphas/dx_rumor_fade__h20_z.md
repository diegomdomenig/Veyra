# dx_rumor_fade__h20_z

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=20, z].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0063 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.34 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, best half-life | 1.49 |
| **Sharpe, net of 5 bps/side** | **1.03** |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 4.47% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.37% |
| long leg / short leg excess return a year | -0.00% / 6.46% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | 0.01 | -0.03 | -0.01 | -0.11 | -0.01 | -0.03 | -0.03 | -0.06 | 0.04 | 0.00 | 0.12 | -0.03 | -0.03 | 0.06 | 1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.03 | 1.49 | 4.47% | 1.76% | 14.0% |
| 2 | 0.92 | 1.29 | 3.71% | 1.25% | 9.9% |
| 5 | 0.88 | 1.22 | 3.29% | 0.99% | 7.9% |
| 10 | 0.82 | 1.12 | 2.81% | 0.77% | 6.1% |
| 20 | 0.70 | 0.96 | 2.18% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.24 | -0.29 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.28 | -0.29 | -0.29 | -0.37 | -0.43 | -0.40 | -0.42 | -0.44 | -0.38 | -0.45 | -0.39 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.66 | 3.64 | 3.14 |
| 2013 | -0.23 | 2.95 | 2.41 |
| 2014 | -0.65 | 1.80 | 1.39 |
| 2015 | -0.83 | 1.05 | 0.54 |
| 2016 | 0.75 | 2.17 | 1.74 |
| 2017 | -0.34 | -0.24 | -0.71 |
| 2018 | 0.36 | 0.10 | -0.36 |
| 2019 | -0.05 | 0.64 | 0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.36 | 0.05 |
