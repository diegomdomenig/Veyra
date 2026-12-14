# dx_rumor_fade__h5_z

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=5, z].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.00 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0793 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, best half-life | 1.30 |
| **Sharpe, net of 5 bps/side** | **0.93** |
| Sharpe, net, traded one session later | 0.89 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 3.69% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.50% |
| long leg / short leg excess return a year | -0.08% / 5.12% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | 0.01 | -0.04 | 0.00 | -0.14 | -0.00 | -0.03 | -0.03 | -0.07 | 0.03 | -0.01 | 0.13 | -0.06 | -0.01 | 0.09 | 0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.86 | 1.02% | 5.90% | 46.8% |
| 2 | 0.58 | 1.13 | 3.55% | 3.05% | 24.2% |
| 5 | 0.82 | 1.27 | 3.90% | 1.87% | 14.8% |
| 10 | 0.93 | 1.30 | 3.69% | 1.20% | 9.5% |
| 20 | 0.88 | 1.17 | 3.07% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.43 | -0.37 | -0.53 | -0.38 | -0.26 | -0.27 | -0.24 | -0.22 | -0.16 | -0.03 | -0.21 | -0.20 | -0.24 | -0.21 | -0.45 | -0.40 | -0.52 | -0.37 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.22 | 3.31 | 2.93 |
| 2013 | -0.87 | 2.33 | 1.96 |
| 2014 | -0.74 | 2.12 | 1.78 |
| 2015 | -0.60 | -0.11 | -0.52 |
| 2016 | 0.68 | 2.61 | 2.25 |
| 2017 | -0.47 | 0.18 | -0.21 |
| 2018 | 0.11 | 0.05 | -0.30 |
| 2019 | -0.56 | -0.11 | -0.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.49 | -0.26 |
