# dx_issuer_tender_asr__h240_z

Issuer tender offers: number of original SC TO-I filings in the last h sessions (long; no size on the events table) [h=240, z].

Family D, catalogue idea CA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0159 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -1.74% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | -1.06% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.03 | 0.03 | -0.05 | -0.05 | -0.11 | -0.01 | -0.15 | -0.02 | 0.05 | 0.14 | 0.02 | 0.15 | -0.08 | 0.06 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.37 | -2.23% | 0.51% | 4.1% |
| 2 | -0.51 | -0.33 | -1.94% | 0.43% | 3.4% |
| 5 | -0.49 | -0.32 | -1.86% | 0.39% | 3.1% |
| 10 | -0.50 | -0.33 | -1.83% | 0.37% | 2.9% |
| 20 | -0.49 | -0.32 | -1.74% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.02 | -0.04 | -0.05 | -0.05 | -0.01 | -0.01 | -0.01 | -0.00 | -0.04 | -0.03 | -0.05 | -0.04 | -0.01 | -0.04 | -0.02 | -0.01 | 0.02 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | -0.20 | -0.34 |
| 2013 | 0.17 | 0.40 | 0.21 |
| 2014 | -0.18 | -0.37 | -0.54 |
| 2015 | 0.62 | 0.56 | 0.41 |
| 2016 | 0.17 | 0.52 | 0.32 |
| 2017 | -1.19 | -1.20 | -1.39 |
| 2018 | -0.23 | 0.18 | -0.00 |
| 2019 | -0.06 | -2.15 | -2.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.12 | -0.15 |
