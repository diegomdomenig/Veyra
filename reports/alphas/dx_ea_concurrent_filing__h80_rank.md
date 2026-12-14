# dx_ea_concurrent_filing__h80_rank

Consensus EPS surprise (as EA1) x 1.5 when the 10-Q/10-K was known the same session as the release or the one before (concurrent filing), linear decay over h sessions [h=80, rank].

Family D, catalogue idea EA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | -0.04% / 0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.01 | 0.04 | 0.09 | 0.02 | 0.14 | 0.07 | 0.01 | 0.03 | -0.10 | -0.03 | -0.02 | -0.03 | 0.02 | 0.05 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.38 | -0.28% | 0.68% | 5.4% |
| 2 | -0.28 | 0.19 | -0.47% | 0.53% | 4.2% |
| 5 | -0.42 | 0.01 | -0.70% | 0.47% | 3.7% |
| 10 | -0.51 | -0.10 | -0.85% | 0.43% | 3.4% |
| 20 | -0.48 | -0.10 | -0.81% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.16 | 0.16 | 0.19 | 0.20 | 0.17 | 0.19 | 0.14 | 0.16 | 0.16 | 0.17 | 0.15 | 0.15 | 0.14 | 0.15 | 0.13 | 0.15 | 0.13 | 0.11 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | 0.64 | 0.28 |
| 2013 | 0.43 | 1.23 | 0.46 |
| 2014 | 0.46 | 1.11 | 0.42 |
| 2015 | 0.95 | 2.73 | 2.11 |
| 2016 | 0.24 | -0.48 | -1.13 |
| 2017 | 0.32 | -0.60 | -1.31 |
| 2018 | 0.14 | 0.31 | -0.38 |
| 2019 | -0.49 | -1.95 | -2.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.32 | 0.28 |
