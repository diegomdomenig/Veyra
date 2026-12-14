# dx_insider_hedge

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=120, rank].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0264 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.96% / 1.83% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | 0.07 | -0.05 | -0.03 | -0.06 | -0.06 | 0.02 | -0.09 | -0.02 | 0.03 | 0.08 | 0.07 | 0.01 | -0.02 | 0.04 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.10 | -0.44% | 0.68% | 5.4% |
| 2 | -0.06 | 0.11 | -0.27% | 0.55% | 4.4% |
| 5 | -0.00 | 0.15 | -0.02% | 0.49% | 3.9% |
| 10 | 0.04 | 0.19 | 0.19% | 0.45% | 3.5% |
| 20 | -0.01 | 0.13 | -0.06% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.15 | -0.15 | -0.14 | -0.10 | -0.12 | -0.10 | -0.12 | -0.13 | -0.19 | -0.18 | -0.23 | -0.25 | -0.27 | -0.33 | -0.28 | -0.33 | -0.33 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 0.00 | -0.15 |
| 2013 | -1.06 | 1.25 | 1.11 |
| 2014 | -1.14 | 0.71 | 0.57 |
| 2015 | 0.05 | -1.36 | -1.51 |
| 2016 | 0.33 | 1.46 | 1.34 |
| 2017 | 0.09 | -0.40 | -0.59 |
| 2018 | 0.19 | -0.08 | -0.23 |
| 2019 | -0.02 | -0.94 | -1.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.18 | 0.04 |
