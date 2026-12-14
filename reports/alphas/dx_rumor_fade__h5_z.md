# dx_rumor_fade__h5_z

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=5, z].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0100 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 0.17% / 0.29% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | -0.02 | -0.01 | -0.01 | -0.09 | 0.02 | -0.02 | 0.02 | 0.02 | 0.00 | -0.05 | 0.05 | -0.07 | 0.02 | 0.03 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.29 | -0.36% | 0.72% | 5.7% |
| 2 | -0.09 | 0.13 | -0.31% | 0.52% | 4.1% |
| 5 | -0.21 | 0.01 | -0.65% | 0.42% | 3.3% |
| 10 | -0.31 | -0.10 | -0.90% | 0.37% | 3.0% |
| 20 | -0.39 | -0.18 | -1.12% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.00 | 0.06 | -1.09 | 0.23 | 0.25 | -0.42 | -0.52 | -0.67 | 0.01 | 0.89 | 1.20 | -0.39 | 0.61 | 0.43 | 0.10 | -0.70 | -0.66 | -0.95 | -1.47 | -1.54 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 5.32 | 0.47 | 0.26 |
| 2013 | -1.57 | -0.15 | -0.34 |
| 2014 | -3.54 | 1.19 | 1.01 |
| 2015 | -1.40 | 1.12 | 0.83 |
| 2016 | 0.37 | 0.37 | 0.07 |
| 2017 | 3.18 | -1.17 | -1.39 |
| 2018 | 4.34 | -0.31 | -0.50 |
| 2019 | -4.99 | -0.68 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 1.91 | 0.52 |
