# dx_rumor_fade__h10_z

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=10, z].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.51 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, best half-life | 1.13 |
| **Sharpe, net of 5 bps/side** | **0.76** |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 3.25% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.03% |
| long leg / short leg excess return a year | -0.14% / 4.84% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.13 | 0.02 | -0.06 | 0.02 | -0.11 | -0.00 | -0.01 | -0.02 | -0.07 | 0.03 | -0.02 | 0.10 | -0.06 | -0.00 | 0.06 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.97 | 0.94% | 2.79% | 22.2% |
| 2 | 0.76 | 1.13 | 3.25% | 1.32% | 10.5% |
| 5 | 0.64 | 0.96 | 2.40% | 0.94% | 7.5% |
| 10 | 0.56 | 0.83 | 1.89% | 0.69% | 5.5% |
| 20 | 0.49 | 0.74 | 1.55% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.32 | -0.25 | -0.29 | -0.28 | 0.15 | -0.03 | -0.13 | 0.06 | 0.07 | 0.09 | -0.18 | -0.26 | -0.09 | -0.08 | -0.05 | -0.06 | -0.33 | -0.48 | -0.83 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.66 | 3.50 | 3.13 |
| 2013 | -1.41 | 1.83 | 1.49 |
| 2014 | -0.80 | 1.97 | 1.64 |
| 2015 | 0.02 | -0.72 | -1.13 |
| 2016 | 0.79 | 1.84 | 1.44 |
| 2017 | -0.32 | 0.34 | -0.02 |
| 2018 | -0.65 | -0.41 | -0.77 |
| 2019 | 1.00 | 0.98 | 0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.46 | 0.09 |
