# dx_nongaap_gap__q4_z

Minus the street-minus-GAAP EPS gap (Benzinga actual vs SEC quarterly EPS, over the close before the release), mean of the last q releases, known at the later of the release and the 10-Q/10-K; held to the next release (max 126 sessions) [q=4, z].

Family D, catalogue idea EA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **0.06** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | -0.16% / 0.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | 0.03 | 0.02 | -0.00 | -0.06 | 0.25 | 0.05 | 0.27 | 0.10 | -0.07 | -0.24 | 0.07 | -0.24 | 0.14 | 0.22 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.38 | 0.14% | 0.42% | 3.4% |
| 2 | 0.05 | 0.33 | 0.12% | 0.34% | 2.7% |
| 5 | 0.02 | 0.29 | 0.05% | 0.32% | 2.5% |
| 10 | -0.01 | 0.25 | -0.01% | 0.30% | 2.4% |
| 20 | -0.03 | 0.22 | -0.06% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.06 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.05 | 0.04 | 0.05 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.05 | 0.04 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.25 | 0.90 |
| 2013 | -0.30 | -1.65 | -2.01 |
| 2014 | -0.42 | -1.37 | -1.74 |
| 2015 | 0.15 | 1.08 | 0.75 |
| 2016 | 0.34 | -0.19 | -0.47 |
| 2017 | 0.25 | 1.74 | 1.43 |
| 2018 | 0.25 | 0.76 | 0.38 |
| 2019 | 0.07 | 0.75 | 0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.07 | 0.10 |
