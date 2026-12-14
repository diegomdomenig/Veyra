# dx_implied_covering__h5_z

Implied covering (scaled short volume since the last report minus the change in short interest, over shares), held 5 sessions after the report is public: covering continues (THIN: 2018-2019 only) [h=5, z].

Family D, catalogue idea S11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **0.00** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 0.8% |
| cost-model cost a year | 0.16% |
| long leg / short leg excess return a year | -0.03% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 11% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.04 | -0.08 | -0.03 | 0.29 | 0.12 | 0.03 | -0.01 | -0.03 | -0.03 | -0.02 | -0.06 | -0.06 | 0.04 | 0.11 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.32 | -0.89% | 0.63% | 5.0% |
| 2 | -0.19 | 0.09 | -0.20% | 0.23% | 1.8% |
| 5 | -0.12 | 0.09 | -0.13% | 0.16% | 1.3% |
| 10 | -0.05 | 0.12 | -0.06% | 0.13% | 1.0% |
| 20 | 0.00 | 0.16 | 0.00% | 0.11% | 0.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.29 | 0.19 | 0.18 | 0.14 | 0.61 | 0.45 | 0.37 | 0.47 | 0.33 | 0.19 | 0.17 | 0.34 | 0.12 | 0.25 | 0.12 | 0.03 | 0.20 | 0.10 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.48 | 1.97 | 1.64 |
| 2019 | -0.46 | -1.27 | -1.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.90 | 0.05 | 1.21 |
