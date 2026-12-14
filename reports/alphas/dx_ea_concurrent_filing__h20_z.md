# dx_ea_concurrent_filing__h20_z

Consensus EPS surprise (as EA1) x 1.5 when the 10-Q/10-K was known the same session as the release or the one before (concurrent filing), linear decay over h sessions [h=20, z].

Family D, catalogue idea EA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year | -0.62% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | -0.02 | 0.02 | 0.11 | 0.06 | 0.17 | 0.07 | 0.01 | 0.02 | -0.11 | -0.07 | -0.01 | -0.09 | 0.00 | 0.07 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.23 | -2.33% | 2.63% | 20.9% |
| 2 | -1.10 | -0.15 | -2.33% | 1.78% | 14.1% |
| 5 | -1.04 | -0.22 | -2.02% | 1.36% | 10.8% |
| 10 | -0.78 | -0.09 | -1.40% | 0.99% | 7.9% |
| 20 | -0.46 | 0.07 | -0.80% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | 0.06 | 0.13 | 0.08 | 0.03 | 0.07 | -0.04 | 0.00 | 0.02 | 0.02 | 0.01 | 0.04 | -0.09 | -0.09 | -0.09 | -0.04 | -0.08 | -0.15 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.40 | -1.19 | -1.66 |
| 2013 | 0.52 | 0.74 | 0.11 |
| 2014 | 0.25 | 0.29 | -0.29 |
| 2015 | -0.23 | 1.66 | 1.15 |
| 2016 | -0.11 | -0.82 | -1.29 |
| 2017 | -0.14 | 0.68 | 0.07 |
| 2018 | 0.18 | 0.57 | 0.03 |
| 2019 | -0.41 | -1.46 | -2.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.04 | 0.04 |
