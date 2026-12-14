# dx_nongaap_gap__q8_rank

Minus the street-minus-GAAP EPS gap (Benzinga actual vs SEC quarterly EPS, over the close before the release), mean of the last q releases, known at the later of the release and the 10-Q/10-K; held to the next release (max 126 sessions) [q=8, rank].

Family D, catalogue idea EA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 0.02% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | 0.05 | -0.02 | 0.01 | -0.09 | 0.09 | 0.00 | 0.12 | 0.10 | 0.03 | -0.08 | 0.02 | -0.14 | 0.08 | 0.08 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.16 | -0.34% | 0.36% | 2.9% |
| 2 | -0.13 | 0.20 | -0.21% | 0.30% | 2.4% |
| 5 | -0.09 | 0.22 | -0.16% | 0.28% | 2.3% |
| 10 | -0.08 | 0.23 | -0.13% | 0.27% | 2.2% |
| 20 | -0.06 | 0.24 | -0.10% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.01 | 0.02 | 0.01 | 0.01 | 0.02 | 0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.00 | -0.03 | -0.02 | -0.03 | -0.00 | -0.02 | -0.00 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.20 | 0.35 | 0.14 |
| 2013 | -0.19 | -0.27 | -0.68 |
| 2014 | -0.36 | -1.85 | -2.21 |
| 2015 | 0.31 | 0.66 | 0.28 |
| 2016 | 0.07 | 0.28 | -0.05 |
| 2017 | 0.51 | 1.79 | 1.46 |
| 2018 | 0.16 | 0.49 | 0.14 |
| 2019 | 0.02 | 0.24 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.08 | 0.17 |
