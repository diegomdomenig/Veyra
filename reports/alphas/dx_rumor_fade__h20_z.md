# dx_rumor_fade__h20_z

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=20, z].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, best half-life | 1.36 |
| **Sharpe, net of 5 bps/side** | **0.88** |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 3.70% |
| daily turnover | 14.1% |
| cost-model cost a year | 4.52% |
| long leg / short leg excess return a year | 0.02% / 5.68% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | 0.01 | -0.03 | -0.01 | -0.11 | -0.02 | -0.03 | -0.04 | -0.07 | 0.04 | 0.00 | 0.12 | -0.03 | -0.03 | 0.06 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.88 | 1.36 | 3.70% | 1.77% | 14.1% |
| 2 | 0.81 | 1.17 | 3.21% | 1.19% | 9.5% |
| 5 | 0.76 | 1.09 | 2.81% | 0.96% | 7.6% |
| 10 | 0.69 | 0.99 | 2.31% | 0.75% | 6.0% |
| 20 | 0.56 | 0.83 | 1.74% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.18 | -0.25 | -0.17 | -0.15 | -0.13 | -0.16 | -0.18 | -0.22 | -0.26 | -0.29 | -0.39 | -0.44 | -0.42 | -0.43 | -0.43 | -0.37 | -0.39 | -0.33 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | 3.41 | 2.95 |
| 2013 | 0.04 | 3.46 | 2.82 |
| 2014 | -0.75 | 1.68 | 1.26 |
| 2015 | -1.01 | 0.66 | 0.11 |
| 2016 | 0.81 | 2.30 | 1.85 |
| 2017 | -0.30 | -0.21 | -0.69 |
| 2018 | 0.39 | -0.24 | -0.73 |
| 2019 | -0.08 | 0.40 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.34 | 0.10 |
