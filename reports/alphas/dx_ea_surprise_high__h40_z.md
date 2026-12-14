# dx_ea_surprise_high__h40_z

EA1 consensus EPS surprise at the release with beats scaled by 0.5 + q, q = percentile of nearness to the 52-week high at the prior close (misses unchanged); linear decay over h sessions (catalogue section 4, interaction 8) [h=40, z].

Family D, catalogue idea EA1x4.8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | -0.19% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.00 | 0.04 | 0.10 | 0.05 | 0.34 | 0.06 | 0.08 | 0.02 | -0.15 | -0.11 | -0.04 | -0.13 | 0.03 | 0.16 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.43 | -1.03% | 1.68% | 13.3% |
| 2 | -0.57 | 0.14 | -1.13% | 1.17% | 9.3% |
| 5 | -0.50 | 0.11 | -0.96% | 0.92% | 7.3% |
| 10 | -0.34 | 0.16 | -0.64% | 0.71% | 5.6% |
| 20 | -0.16 | 0.24 | -0.31% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.09 | -0.06 | -0.09 | -0.08 | -0.02 | -0.07 | -0.02 | 0.02 | 0.02 | 0.09 | 0.07 | 0.06 | 0.07 | 0.06 | 0.15 | 0.15 | 0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | -1.29 | -1.67 |
| 2013 | 0.12 | 0.93 | 0.42 |
| 2014 | 0.41 | 0.27 | -0.18 |
| 2015 | 0.11 | 2.06 | 1.70 |
| 2016 | -0.23 | -0.39 | -0.74 |
| 2017 | -0.41 | 0.86 | 0.41 |
| 2018 | -0.18 | 0.58 | 0.19 |
| 2019 | -0.48 | -1.44 | -1.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.06 | 0.11 |
