# dx_gm_surprise

Gross-margin surprise: seasonal difference of quarterly gross margin over the std of the previous 8 such differences, from availability, held h sessions [h=40, rank].

Family D, catalogue idea EA17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.69% / -0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | 0.09 | 0.05 | -0.03 | -0.01 | 0.46 | -0.04 | 0.18 | 0.11 | -0.19 | -0.12 | -0.09 | -0.05 | 0.14 | 0.28 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.19 | -2.13% | 1.59% | 12.6% |
| 2 | -0.99 | -0.12 | -1.51% | 1.08% | 8.5% |
| 5 | -0.71 | -0.01 | -1.07% | 0.81% | 6.4% |
| 10 | -0.56 | 0.01 | -0.82% | 0.59% | 4.7% |
| 20 | -0.51 | -0.05 | -0.76% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | -0.00 | 0.04 | 0.07 | 0.08 | 0.13 | 0.16 | 0.12 | 0.09 | 0.12 | 0.12 | 0.09 | 0.14 | 0.11 | 0.06 | 0.08 | 0.13 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | 0.41 | -0.03 |
| 2013 | -0.17 | -1.06 | -1.61 |
| 2014 | 0.26 | -0.60 | -1.14 |
| 2015 | 0.30 | 0.95 | 0.41 |
| 2016 | 0.19 | -1.45 | -1.87 |
| 2017 | 0.29 | 2.48 | 2.02 |
| 2018 | 0.02 | 0.41 | 0.00 |
| 2019 | -0.29 | -1.45 | -1.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.11 | 0.09 |
