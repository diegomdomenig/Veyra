# dx_ea_cons_surprise__h80_z

Consensus EPS surprise (Benzinga actual - estimate, release share basis) over the close before the release, from the release's known session, linear decay over h sessions [h=80, z].

Family D, catalogue idea EA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | -0.79% / 1.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | -0.01 | 0.05 | 0.10 | 0.05 | 0.20 | 0.06 | -0.01 | -0.01 | -0.11 | -0.04 | 0.00 | -0.09 | 0.01 | 0.09 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.26 | -0.56% | 0.85% | 6.8% |
| 2 | -0.36 | 0.08 | -0.71% | 0.62% | 4.9% |
| 5 | -0.36 | 0.02 | -0.71% | 0.53% | 4.2% |
| 10 | -0.27 | 0.07 | -0.56% | 0.46% | 3.7% |
| 20 | -0.14 | 0.17 | -0.29% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.14 | 0.15 | 0.13 | 0.13 | 0.17 | 0.12 | 0.14 | 0.17 | 0.15 | 0.16 | 0.15 | 0.13 | 0.15 | 0.17 | 0.20 | 0.18 | 0.19 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | -0.97 | -1.29 |
| 2013 | 0.22 | 1.26 | 0.86 |
| 2014 | 0.41 | 0.71 | 0.37 |
| 2015 | 0.76 | 2.29 | 2.00 |
| 2016 | 0.17 | -0.35 | -0.63 |
| 2017 | 0.09 | -0.34 | -0.67 |
| 2018 | 0.14 | 0.12 | -0.18 |
| 2019 | -0.65 | -1.39 | -1.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.40 | 0.13 |
