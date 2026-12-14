# dx_implied_covering__h10_z

Implied covering (scaled short volume since the last report minus the change in short interest, over shares), held 10 sessions after the report is public: covering continues (THIN: 2018-2019 only) [h=10, z].

Family D, catalogue idea S11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 0.9% |
| cost-model cost a year | 0.17% |
| long leg / short leg excess return a year | -0.07% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.05 | -0.08 | -0.04 | 0.29 | 0.12 | 0.03 | 0.00 | -0.03 | -0.03 | -0.02 | -0.07 | -0.07 | 0.05 | 0.11 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.12 | -0.46% | 0.52% | 4.1% |
| 2 | -0.24 | 0.07 | -0.25% | 0.26% | 2.0% |
| 5 | -0.20 | 0.05 | -0.21% | 0.20% | 1.6% |
| 10 | -0.15 | 0.05 | -0.16% | 0.15% | 1.2% |
| 20 | -0.08 | 0.08 | -0.09% | 0.12% | 0.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.39 | 0.29 | 0.33 | 0.30 | 0.41 | 0.27 | 0.32 | 0.33 | 0.25 | 0.13 | 0.14 | 0.28 | 0.18 | 0.15 | 0.16 | 0.07 | 0.24 | 0.28 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.96 | 1.84 | 1.49 |
| 2019 | -0.30 | -1.42 | -1.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.21 | 0.55 |
