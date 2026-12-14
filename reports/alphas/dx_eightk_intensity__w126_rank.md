# dx_eightk_intensity__w126_rank

Minus the number of 8-K filings in the last w sessions (size and industry are removed by the default neutralisation) [w=126, rank].

Family D, catalogue idea FB3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.27% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.03 | 0.12 | 0.01 | -0.09 | 0.09 | 0.07 | 0.03 | 0.00 | -0.07 | -0.23 | -0.01 | -0.28 | 0.04 | 0.13 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.72 | -0.00% | 0.62% | 4.9% |
| 2 | 0.21 | 0.78 | 0.26% | 0.42% | 3.4% |
| 5 | 0.25 | 0.75 | 0.30% | 0.35% | 2.8% |
| 10 | 0.23 | 0.69 | 0.27% | 0.30% | 2.4% |
| 20 | 0.15 | 0.58 | 0.18% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.08 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -0.45 | -0.95 |
| 2013 | -0.20 | -0.49 | -1.01 |
| 2014 | -0.00 | 0.73 | 0.20 |
| 2015 | 0.25 | 2.07 | 1.59 |
| 2016 | 0.08 | 1.06 | 0.63 |
| 2017 | 0.10 | 0.74 | 0.10 |
| 2018 | 0.37 | 0.88 | 0.40 |
| 2019 | 0.42 | 1.21 | 0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.17 | -0.14 |
