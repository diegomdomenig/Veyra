# dx_implied_covering__h20_z

Implied covering (scaled short volume since the last report minus the change in short interest, over shares), held 20 sessions after the report is public: covering continues (THIN: 2018-2019 only) [h=20, z].

Family D, catalogue idea S11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 0.9% |
| cost-model cost a year | 0.17% |
| long leg / short leg excess return a year | -0.08% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 22% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.05 | -0.08 | -0.04 | 0.29 | 0.12 | 0.03 | 0.00 | -0.03 | -0.03 | -0.02 | -0.07 | -0.07 | 0.05 | 0.11 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.04 | -0.34% | 0.32% | 2.6% |
| 2 | -0.24 | 0.07 | -0.25% | 0.26% | 2.1% |
| 5 | -0.20 | 0.05 | -0.21% | 0.20% | 1.6% |
| 10 | -0.15 | 0.05 | -0.16% | 0.15% | 1.2% |
| 20 | -0.09 | 0.08 | -0.10% | 0.12% | 0.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.34 | 0.30 | 0.38 | 0.30 | 0.23 | 0.23 | 0.22 | 0.27 | 0.26 | 0.21 | 0.18 | 0.19 | 0.14 | 0.19 | 0.17 | 0.19 | 0.16 | 0.22 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.90 | 1.82 | 1.47 |
| 2019 | -0.16 | -1.43 | -1.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.18 | 0.65 |
