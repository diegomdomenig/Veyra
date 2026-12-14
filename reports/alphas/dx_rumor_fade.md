# dx_rumor_fade

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=10, rank].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0064 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.13 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, best half-life | 1.42 |
| **Sharpe, net of 5 bps/side** | **1.02** |
| Sharpe, net, traded one session later | 0.94 |
| Sharpe, net of the cost model ($100M) | 0.68 |
| annual return, net of 5 bps | 4.29% |
| daily turnover | 11.1% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year | 0.02% / 5.81% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | 0.01 | -0.03 | -0.00 | -0.14 | -0.01 | -0.01 | -0.02 | -0.06 | 0.03 | -0.00 | 0.13 | -0.05 | -0.03 | 0.07 | 1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.82 | 1.44 | 4.81% | 3.34% | 26.5% |
| 2 | 0.93 | 1.38 | 4.59% | 2.00% | 15.9% |
| 5 | 1.02 | 1.42 | 4.29% | 1.40% | 11.1% |
| 10 | 1.02 | 1.36 | 3.76% | 0.99% | 7.8% |
| 20 | 0.91 | 1.19 | 3.01% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.24 | -0.31 | -0.31 | -0.27 | -0.17 | -0.27 | -0.22 | -0.20 | -0.17 | -0.23 | -0.37 | -0.36 | -0.32 | -0.36 | -0.37 | -0.38 | -0.56 | -0.51 | -0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.98 | 3.79 | 3.38 |
| 2013 | -0.62 | 2.47 | 2.07 |
| 2014 | -0.47 | 2.05 | 1.67 |
| 2015 | -0.46 | 0.17 | -0.26 |
| 2016 | 0.35 | 2.13 | 1.75 |
| 2017 | -0.48 | -0.07 | -0.46 |
| 2018 | 0.11 | 0.22 | -0.16 |
| 2019 | -0.21 | 0.69 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.52 | -0.18 |
