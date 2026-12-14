# dx_guide_own_drift__h10_rank

Own guidance news: Jev guidance-category articles scored by the mean of direction (P(up) - P(down)) and centred surprise, from the known session, linear decay over h sessions [h=10, rank].

Family D, catalogue idea NW9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.00 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | 0.72% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | 0.17 | -0.01 | 0.00 | 0.05 | 0.46 | -0.05 | 0.18 | 0.03 | -0.16 | -0.11 | -0.15 | -0.08 | 0.13 | 0.25 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.52 | -2.93% | 3.88% | 30.8% |
| 2 | -1.07 | 0.36 | -2.11% | 2.56% | 20.3% |
| 5 | -0.95 | 0.26 | -1.63% | 1.83% | 14.5% |
| 10 | -0.71 | 0.25 | -1.12% | 1.27% | 10.1% |
| 20 | -0.39 | 0.33 | -0.60% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.13 | 0.25 | 0.39 | 0.24 | 0.13 | 0.13 | 0.01 | -0.02 | 0.08 | 0.08 | 0.08 | 0.12 | 0.05 | 0.00 | -0.10 | -0.10 | -0.04 | 0.03 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.56 | -0.01 | -0.83 |
| 2013 | -0.31 | -1.04 | -2.02 |
| 2014 | -0.03 | -0.59 | -1.37 |
| 2015 | 0.94 | 1.80 | 1.12 |
| 2016 | 0.11 | -0.49 | -1.12 |
| 2017 | -0.14 | 2.77 | 1.92 |
| 2018 | 0.21 | 0.81 | 0.04 |
| 2019 | -0.23 | -0.26 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.09 | -0.09 |
