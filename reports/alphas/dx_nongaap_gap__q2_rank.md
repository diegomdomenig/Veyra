# dx_nongaap_gap__q2_rank

Minus the street-minus-GAAP EPS gap (Benzinga actual vs SEC quarterly EPS, over the close before the release), mean of the last q releases, known at the later of the release and the 10-Q/10-K; held to the next release (max 126 sessions) [q=2, rank].

Family D, catalogue idea EA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | 0.12% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | 0.08 | -0.01 | 0.02 | -0.09 | 0.22 | 0.04 | 0.22 | 0.08 | -0.00 | -0.12 | -0.00 | -0.17 | 0.11 | 0.13 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.11 | -0.52% | 0.43% | 3.4% |
| 2 | -0.32 | 0.10 | -0.46% | 0.35% | 2.8% |
| 5 | -0.30 | 0.10 | -0.43% | 0.32% | 2.5% |
| 10 | -0.27 | 0.11 | -0.39% | 0.30% | 2.4% |
| 20 | -0.22 | 0.14 | -0.33% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.07 | 0.08 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.08 | 0.07 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.27 | -0.23 | -0.55 |
| 2013 | -0.21 | -1.32 | -1.75 |
| 2014 | -0.32 | -1.46 | -1.87 |
| 2015 | 0.37 | 0.86 | 0.48 |
| 2016 | 0.15 | 0.54 | 0.22 |
| 2017 | 0.23 | 1.05 | 0.68 |
| 2018 | 0.29 | 0.54 | 0.12 |
| 2019 | 0.35 | 0.62 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.11 | 0.10 |
