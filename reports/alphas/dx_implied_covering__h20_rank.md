# dx_implied_covering__h20_rank

Implied covering (scaled short volume since the last report minus the change in short interest, over shares), held 20 sessions after the report is public: covering continues (THIN: 2018-2019 only) [h=20, rank].

Family D, catalogue idea S11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 0.9% |
| cost-model cost a year | 0.13% |
| long leg / short leg excess return a year | 0.13% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 22% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.04 | -0.05 | 0.04 | 0.31 | 0.16 | 0.03 | 0.04 | -0.05 | -0.00 | -0.08 | -0.09 | -0.11 | 0.10 | 0.14 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.02 | -0.38% | 0.31% | 2.5% |
| 2 | -0.44 | -0.03 | -0.34% | 0.25% | 2.0% |
| 5 | -0.34 | -0.01 | -0.26% | 0.20% | 1.6% |
| 10 | -0.23 | 0.04 | -0.18% | 0.15% | 1.2% |
| 20 | -0.14 | 0.08 | -0.11% | 0.11% | 0.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.06 | 0.12 | 0.11 | 0.07 | 0.06 | 0.09 | 0.13 | 0.15 | 0.11 | 0.11 | 0.14 | 0.11 | 0.15 | 0.13 | 0.15 | 0.10 | 0.12 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.42 | 1.16 | 0.72 |
| 2019 | -0.11 | -0.86 | -1.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.03 | 0.18 |
