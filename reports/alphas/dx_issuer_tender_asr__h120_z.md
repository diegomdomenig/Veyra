# dx_issuer_tender_asr__h120_z

Issuer tender offers: number of original SC TO-I filings in the last h sessions (long; no size on the events table) [h=120, z].

Family D, catalogue idea CA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0119 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year | -1.43% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.03 | 0.04 | -0.03 | -0.07 | -0.12 | -0.03 | -0.10 | 0.02 | 0.04 | 0.11 | 0.02 | 0.11 | -0.08 | 0.04 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.23 | -2.28% | 0.73% | 5.8% |
| 2 | -0.43 | -0.28 | -2.40% | 0.60% | 4.7% |
| 5 | -0.45 | -0.30 | -2.46% | 0.53% | 4.2% |
| 10 | -0.41 | -0.28 | -2.23% | 0.48% | 3.8% |
| 20 | -0.35 | -0.21 | -1.70% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.08 | 0.12 | 0.15 | 0.13 | 0.13 | 0.17 | 0.20 | 0.26 | 0.24 | 0.28 | 0.21 | 0.22 | 0.21 | 0.16 | 0.23 | 0.26 | 0.25 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 0.29 | 0.20 |
| 2013 | 0.57 | -0.21 | -0.37 |
| 2014 | 0.05 | -0.83 | -0.97 |
| 2015 | 0.74 | 0.19 | 0.05 |
| 2016 | 0.64 | 1.39 | 1.19 |
| 2017 | -1.07 | -0.78 | -0.93 |
| 2018 | 0.09 | -0.41 | -0.58 |
| 2019 | -0.17 | -1.01 | -1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.07 | 0.05 |
