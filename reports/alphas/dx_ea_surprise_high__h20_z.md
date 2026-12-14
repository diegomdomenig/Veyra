# dx_ea_surprise_high__h20_z

EA1 consensus EPS surprise at the release with beats scaled by 0.5 + q, q = percentile of nearness to the 52-week high at the prior close (misses unchanged); linear decay over h sessions (catalogue section 4, interaction 8) [h=20, z].

Family D, catalogue idea EA1x4.8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | -0.35% / 0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | -0.01 | 0.04 | 0.10 | 0.05 | 0.30 | 0.08 | 0.07 | 0.04 | -0.14 | -0.11 | -0.05 | -0.13 | 0.03 | 0.14 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.28 | -2.20% | 2.60% | 20.6% |
| 2 | -1.02 | -0.06 | -2.12% | 1.76% | 14.0% |
| 5 | -0.93 | -0.09 | -1.76% | 1.35% | 10.7% |
| 10 | -0.63 | 0.06 | -1.12% | 0.99% | 7.8% |
| 20 | -0.30 | 0.24 | -0.51% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.05 | 0.03 | 0.12 | 0.07 | 0.03 | 0.08 | -0.04 | -0.02 | -0.01 | -0.03 | -0.04 | -0.04 | -0.14 | -0.15 | -0.16 | -0.10 | -0.14 | -0.22 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | -1.23 | -1.72 |
| 2013 | 0.31 | 1.03 | 0.36 |
| 2014 | 0.12 | 0.36 | -0.22 |
| 2015 | -0.29 | 2.00 | 1.52 |
| 2016 | -0.04 | -0.85 | -1.33 |
| 2017 | -0.23 | 0.82 | 0.21 |
| 2018 | 0.16 | 0.88 | 0.35 |
| 2019 | -0.40 | -1.36 | -1.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.07 | -0.01 |
