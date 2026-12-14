# dx_issuer_tender_asr__h60_z

Issuer tender offers: number of original SC TO-I filings in the last h sessions (long; no size on the events table) [h=60, z].

Family D, catalogue idea CA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | n/a |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -1.86% / 1.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 0% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | 0.06 | -0.04 | -0.04 | 0.01 | -0.06 | -0.04 | -0.11 | 0.01 | 0.02 | 0.13 | 0.04 | 0.10 | -0.06 | 0.04 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 2 | -0.26 | -0.11 | -0.95% | 0.30% | 2.4% |
| 5 | -0.33 | -0.17 | -1.19% | 0.30% | 2.4% |
| 10 | -0.36 | -0.21 | -1.31% | 0.30% | 2.4% |
| 20 | -0.37 | -0.22 | -1.37% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 1.33 | 1.18 |
| 2013 | nan | -0.53 | -0.70 |
| 2014 | nan | -0.63 | -0.82 |
| 2015 | nan | 1.09 | 0.93 |
| 2016 | nan | -0.25 | -0.40 |
| 2017 | nan | -1.79 | -1.93 |
| 2018 | nan | 0.39 | 0.25 |
| 2019 | nan | -0.39 | -0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
