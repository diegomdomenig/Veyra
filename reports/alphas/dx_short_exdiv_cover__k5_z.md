# dx_short_exdiv_cover__k5_z

Declared dividends: yield x rank of persistent short volume (S1), long the 5 sessions before the ex-date, short the 5 after (used from the session after the declaration) [k=5, z].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-1.79** |
| Sharpe, net, traded one session later | -1.62 |
| Sharpe, net of the cost model ($100M) | -2.54 |
| annual return, net of 5 bps | -2.53% |
| daily turnover | 21.5% |
| cost-model cost a year | 3.77% |
| long leg / short leg excess return a year | 0.15% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.02 | 0.01 | 0.01 | 0.03 | 0.15 | -0.01 | 0.13 | 0.02 | -0.17 | -0.09 | -0.05 | -0.10 | 0.03 | 0.06 | -1.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.17 | -0.43 | -7.58% | 6.56% | 52.1% |
| 2 | -3.74 | -0.50 | -6.05% | 4.99% | 39.6% |
| 5 | -2.96 | -0.12 | -4.37% | 3.94% | 31.2% |
| 10 | -2.30 | 0.16 | -3.26% | 3.25% | 25.8% |
| 20 | -1.79 | 0.31 | -2.53% | 2.71% | 21.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.04 | 0.08 | -0.01 | 0.01 | 0.32 | 0.20 | 0.16 | 0.29 | 0.43 | 0.55 | 0.34 | 0.25 | 0.31 | 0.17 | 0.00 | 0.08 | 0.21 | 0.30 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.85 | 0.16 | -0.91 |
| 2013 | 0.09 | 0.90 | -1.08 |
| 2014 | -0.07 | -1.25 | -3.88 |
| 2015 | -0.30 | -1.41 | -3.43 |
| 2016 | -0.25 | -1.40 | -3.42 |
| 2017 | -0.68 | 1.65 | -0.82 |
| 2018 | -0.04 | 0.45 | -1.97 |
| 2019 | -0.33 | 3.45 | 1.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.01 | -0.09 |
