# dx_unexplained_text_change__h32_rank

Unexplained MD&A change: minus the residual of (1 - cosine similarity of the latest 10-K Item 7 / 10-Q MD&A to the previous one) on the trailing-year count of substantive 8-Ks (1.01, 2.01, 2.03, 2.05, 5.02), |asset growth| and |revenue growth|; held h sessions [h=32, rank].

Family D, catalogue idea TX2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.44% / -0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | 0.07 | -0.07 | 0.07 | -0.02 | -0.05 | 0.01 | 0.07 | -0.06 | 0.02 | -0.01 | -0.07 | -0.01 | 0.02 | 0.03 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.59 | -1.83% | 2.75% | 21.9% |
| 2 | -0.67 | -0.01 | -0.80% | 0.54% | 4.3% |
| 5 | -0.62 | -0.04 | -0.75% | 0.45% | 3.5% |
| 10 | -0.55 | -0.02 | -0.67% | 0.39% | 3.1% |
| 20 | -0.43 | 0.04 | -0.54% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.33 | 0.31 | 0.21 | 0.10 | 0.13 | 0.17 | 0.13 | 0.14 | 0.11 | 0.05 | 0.10 | 0.12 | 0.09 | 0.06 | 0.05 | -0.02 | -0.03 | -0.08 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.97 | 0.01 | -0.48 |
| 2013 | 0.46 | -1.50 | -2.08 |
| 2014 | -0.04 | 0.41 | -0.14 |
| 2015 | 0.47 | 0.73 | 0.22 |
| 2016 | 0.44 | 0.12 | -0.25 |
| 2017 | 0.18 | 0.48 | -0.06 |
| 2018 | 0.71 | -0.16 | -0.62 |
| 2019 | 0.22 | 0.07 | -0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.04 | 0.13 |
