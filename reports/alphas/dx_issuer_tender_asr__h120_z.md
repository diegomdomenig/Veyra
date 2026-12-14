# dx_issuer_tender_asr__h120_z

Issuer tender offers: number of original SC TO-I filings in the last h sessions (long; no size on the events table) [h=120, z].

Family D, catalogue idea CA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.28 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 1.4% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | -0.34% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.02 | 0.03 | 0.01 | -0.04 | -0.08 | 0.01 | -0.04 | 0.03 | -0.01 | 0.02 | 0.00 | 0.03 | -0.03 | 0.01 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.28 | -0.57% | 0.17% | 1.4% |
| 2 | -0.79 | -0.63 | -3.08% | 0.37% | 3.0% |
| 5 | -0.80 | -0.64 | -3.07% | 0.37% | 2.9% |
| 10 | -0.83 | -0.67 | -3.09% | 0.36% | 2.8% |
| 20 | -0.89 | -0.72 | -3.12% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.31 | -0.13 | -0.07 | 0.23 | 0.00 | 0.12 | 0.23 | 0.14 | 0.44 | 0.39 | 0.12 | -0.02 | -0.39 | -0.08 | -0.06 | -0.10 | -0.05 | 0.13 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.53 | -1.60 | -1.82 |
| 2013 | 0.65 | -0.19 | -0.38 |
| 2014 | nan | n/a | n/a |
| 2015 | -0.72 | -0.25 | -0.52 |
| 2016 | -0.13 | 1.55 | 1.25 |
| 2017 | nan | n/a | n/a |
| 2018 | nan | n/a | n/a |
| 2019 | nan | n/a | n/a |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.55 | 0.10 |
