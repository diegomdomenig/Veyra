# dx_rumor_fade__h10_z

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=10, z].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.02 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, best half-life | 1.35 |
| **Sharpe, net of 5 bps/side** | **1.01** |
| Sharpe, net, traded one session later | 0.93 |
| Sharpe, net of the cost model ($100M) | 0.78 |
| annual return, net of 5 bps | 3.75% |
| daily turnover | 7.9% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year | -0.17% / 5.08% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.16 | 0.01 | -0.04 | -0.01 | -0.16 | -0.01 | -0.02 | -0.03 | -0.06 | 0.03 | -0.00 | 0.13 | -0.07 | -0.02 | 0.10 | 1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.82 | 1.40 | 4.89% | 3.21% | 25.5% |
| 2 | 0.91 | 1.36 | 4.58% | 2.02% | 16.0% |
| 5 | 1.00 | 1.40 | 4.25% | 1.41% | 11.2% |
| 10 | 1.01 | 1.35 | 3.75% | 0.99% | 7.9% |
| 20 | 0.91 | 1.19 | 3.02% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.30 | -0.31 | -0.30 | -0.27 | -0.18 | -0.25 | -0.22 | -0.19 | -0.17 | -0.19 | -0.35 | -0.37 | -0.32 | -0.36 | -0.36 | -0.37 | -0.54 | -0.51 | -0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.92 | 3.34 | 3.00 |
| 2013 | -0.60 | 2.32 | 2.00 |
| 2014 | -0.48 | 1.97 | 1.63 |
| 2015 | -0.48 | 0.03 | -0.34 |
| 2016 | 0.41 | 2.33 | 2.01 |
| 2017 | -0.49 | 0.39 | 0.05 |
| 2018 | 0.10 | 0.04 | -0.28 |
| 2019 | -0.13 | 0.41 | 0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.50 | -0.17 |
