# dx_issuer_tender_asr__h60_z

Issuer tender offers: number of original SC TO-I filings in the last h sessions (long; no size on the events table) [h=60, z].

Family D, catalogue idea CA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.04 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.74 |
| Sharpe, gross, best half-life | -0.41 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -3.54% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year | -2.90% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.02 | 0.04 | -0.02 | -0.06 | -0.09 | -0.02 | -0.08 | 0.03 | 0.04 | 0.09 | 0.01 | 0.09 | -0.06 | 0.02 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.74 | -5.69% | 1.01% | 8.0% |
| 2 | -1.01 | -0.83 | -6.07% | 0.82% | 6.5% |
| 5 | -0.91 | -0.76 | -5.77% | 0.71% | 5.6% |
| 10 | -0.65 | -0.53 | -4.72% | 0.62% | 4.9% |
| 20 | -0.53 | -0.41 | -3.54% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.25 | 0.31 | 0.24 | 0.23 | 0.21 | 0.30 | 0.28 | 0.34 | 0.34 | 0.34 | 0.27 | 0.25 | 0.20 | 0.15 | 0.09 | 0.10 | 0.11 | 0.14 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.07 | 0.57 | 0.51 |
| 2013 | 0.38 | -0.44 | -0.61 |
| 2014 | 0.58 | -1.24 | -1.35 |
| 2015 | -0.30 | -0.13 | -0.26 |
| 2016 | 1.26 | 0.88 | 0.68 |
| 2017 | 0.48 | -0.87 | -1.00 |
| 2018 | -0.48 | -2.13 | -2.30 |
| 2019 | -0.47 | -1.13 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.38 | 0.36 |
