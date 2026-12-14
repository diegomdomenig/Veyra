# dx_eightk_intensity__w126_z

Minus the number of 8-K filings in the last w sessions (size and industry are removed by the default neutralisation) [w=126, z].

Family D, catalogue idea FB3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, best half-life | 1.09 |
| **Sharpe, net of 5 bps/side** | **0.64** |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.17% / 1.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.02 | 0.10 | 0.03 | -0.09 | 0.11 | 0.09 | 0.04 | -0.00 | -0.06 | -0.26 | 0.01 | -0.32 | 0.05 | 0.15 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 1.06 | 0.52% | 0.65% | 5.1% |
| 2 | 0.59 | 1.10 | 0.79% | 0.43% | 3.4% |
| 5 | 0.64 | 1.09 | 0.85% | 0.35% | 2.8% |
| 10 | 0.63 | 1.05 | 0.84% | 0.31% | 2.4% |
| 20 | 0.57 | 0.96 | 0.77% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.13 | 0.12 | 0.11 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -0.70 | -1.17 |
| 2013 | -0.12 | 0.05 | -0.43 |
| 2014 | 0.04 | 1.54 | 1.05 |
| 2015 | 0.36 | 2.24 | 1.84 |
| 2016 | 0.11 | 1.26 | 0.85 |
| 2017 | 0.01 | 1.32 | 0.76 |
| 2018 | 0.30 | 1.41 | 0.99 |
| 2019 | 0.32 | 1.31 | 0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.17 | -0.14 |
