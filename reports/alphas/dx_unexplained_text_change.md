# dx_unexplained_text_change

Unexplained MD&A change: minus the residual of (1 - cosine similarity of the latest 10-K Item 7 / 10-Q MD&A to the previous one) on the trailing-year count of substantive 8-Ks (1.01, 2.01, 2.03, 2.05, 5.02), |asset growth| and |revenue growth|; held h sessions [h=63, rank].

Family D, catalogue idea TX2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.41% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | 0.06 | -0.06 | 0.07 | -0.03 | -0.05 | 0.01 | 0.06 | -0.06 | 0.01 | -0.01 | -0.06 | 0.00 | 0.01 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.08 | -1.13% | 0.98% | 7.7% |
| 2 | -0.62 | 0.01 | -0.75% | 0.51% | 4.1% |
| 5 | -0.57 | 0.00 | -0.69% | 0.45% | 3.5% |
| 10 | -0.53 | 0.01 | -0.64% | 0.40% | 3.2% |
| 20 | -0.44 | 0.05 | -0.54% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | 0.02 | -0.01 | -0.01 | 0.01 | -0.00 | -0.00 | -0.03 | -0.02 | -0.02 | -0.02 | -0.03 | -0.05 | -0.05 | -0.05 | -0.02 | -0.02 | -0.02 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | -0.07 | -0.55 |
| 2013 | 0.22 | -1.47 | -2.07 |
| 2014 | -0.19 | 0.63 | 0.06 |
| 2015 | 0.14 | 0.63 | 0.10 |
| 2016 | 0.43 | 0.41 | 0.00 |
| 2017 | 0.09 | 0.88 | 0.32 |
| 2018 | 0.10 | -0.35 | -0.82 |
| 2019 | -0.14 | -0.29 | -0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.11 | -0.06 |
