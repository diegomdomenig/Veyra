# dx_implied_covering__h5_rank

Implied covering (scaled short volume since the last report minus the change in short interest, over shares), held 5 sessions after the report is public: covering continues (THIN: 2018-2019 only) [h=5, rank].

Family D, catalogue idea S11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 0.8% |
| cost-model cost a year | 0.12% |
| long leg / short leg excess return a year | 0.18% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 11% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.03 | -0.04 | 0.04 | 0.30 | 0.16 | 0.03 | 0.03 | -0.05 | -0.01 | -0.07 | -0.08 | -0.10 | 0.09 | 0.13 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.05 | -0.68% | 0.62% | 4.9% |
| 2 | -0.34 | 0.04 | -0.26% | 0.23% | 1.8% |
| 5 | -0.21 | 0.07 | -0.16% | 0.16% | 1.3% |
| 10 | -0.13 | 0.11 | -0.10% | 0.12% | 1.0% |
| 20 | -0.06 | 0.14 | -0.05% | 0.10% | 0.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.10 | 0.15 | 0.09 | 0.17 | 0.31 | 0.13 | 0.02 | 0.10 | 0.03 | -0.01 | 0.09 | 0.18 | 0.14 | 0.17 | 0.07 | 0.20 | 0.05 | 0.14 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.51 | 1.31 | 0.89 |
| 2019 | -0.44 | -0.73 | -1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.15 | 0.41 |
