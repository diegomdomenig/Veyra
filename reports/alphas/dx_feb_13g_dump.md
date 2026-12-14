# dx_feb_13g_dump

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 42 sessions [h=42, rank].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | -0.18 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year | -0.87% / 0.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | 0.01 | -0.03 | -0.05 | 0.02 | -0.21 | -0.00 | -0.08 | -0.00 | 0.11 | 0.05 | -0.03 | 0.09 | -0.02 | 0.06 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.03 | -1.88% | 1.50% | 11.9% |
| 2 | -0.50 | -0.15 | -1.86% | 1.03% | 8.2% |
| 5 | -0.52 | -0.21 | -1.81% | 0.84% | 6.6% |
| 10 | -0.49 | -0.20 | -1.59% | 0.70% | 5.5% |
| 20 | -0.46 | -0.18 | -1.34% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.30 | 0.33 | 0.34 | 0.36 | 0.32 | 0.35 | 0.41 | 0.38 | 0.35 | 0.31 | 0.35 | 0.34 | 0.34 | 0.40 | 0.43 | 0.43 | 0.34 | 0.35 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | -0.70 | -1.09 |
| 2013 | 0.67 | 0.90 | 0.54 |
| 2014 | 0.67 | -0.55 | -0.85 |
| 2015 | 1.21 | -2.63 | -2.91 |
| 2016 | -0.01 | -0.06 | -0.30 |
| 2017 | -0.82 | -0.39 | -0.71 |
| 2018 | -0.08 | 0.29 | 0.08 |
| 2019 | 0.57 | 1.26 | 1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.25 | 0.31 |
