# dx_unexplained_text_change__h32_z

Unexplained MD&A change: minus the residual of (1 - cosine similarity of the latest 10-K Item 7 / 10-Q MD&A to the previous one) on the trailing-year count of substantive 8-Ks (1.01, 2.01, 2.03, 2.05, 5.02), |asset growth| and |revenue growth|; held h sessions [h=32, z].

Family D, catalogue idea TX2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.78 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.43% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | 0.07 | -0.05 | 0.05 | -0.04 | -0.04 | 0.01 | 0.04 | -0.04 | 0.01 | -0.00 | -0.07 | 0.02 | 0.02 | 0.03 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.62 | -1.64% | 2.69% | 21.4% |
| 2 | -0.40 | 0.22 | -0.52% | 0.55% | 4.4% |
| 5 | -0.35 | 0.19 | -0.45% | 0.46% | 3.6% |
| 10 | -0.30 | 0.19 | -0.39% | 0.40% | 3.1% |
| 20 | -0.26 | 0.19 | -0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.38 | 0.34 | 0.26 | 0.17 | 0.19 | 0.22 | 0.14 | 0.14 | 0.14 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.13 | 0.07 | 0.00 | -0.04 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.97 | -0.29 | -0.77 |
| 2013 | 0.51 | -0.70 | -1.22 |
| 2014 | -0.10 | 0.46 | -0.01 |
| 2015 | 0.55 | 1.09 | 0.61 |
| 2016 | 0.44 | 0.10 | -0.27 |
| 2017 | 0.35 | 0.85 | 0.34 |
| 2018 | 0.54 | -0.12 | -0.54 |
| 2019 | 0.20 | 0.21 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.06 | 0.17 |
