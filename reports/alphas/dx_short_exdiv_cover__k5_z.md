# dx_short_exdiv_cover__k5_z

Declared dividends: yield x rank of persistent short volume (S1), long the 5 sessions before the ex-date, short the 5 after (used from the session after the declaration) [k=5, z].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-1.86** |
| Sharpe, net, traded one session later | -1.66 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -2.53% |
| daily turnover | 21.2% |
| cost-model cost a year | 3.61% |
| long leg / short leg excess return a year | 0.27% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.00 | 0.00 | 0.02 | 0.05 | 0.16 | -0.01 | 0.15 | 0.02 | -0.17 | -0.09 | -0.05 | -0.11 | 0.03 | 0.06 | -1.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.45 | -0.52 | -7.84% | 6.67% | 52.9% |
| 2 | -3.96 | -0.59 | -6.16% | 5.00% | 39.6% |
| 5 | -3.12 | -0.18 | -4.44% | 3.93% | 31.2% |
| 10 | -2.43 | 0.12 | -3.32% | 3.24% | 25.7% |
| 20 | -1.86 | 0.29 | -2.53% | 2.68% | 21.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.08 | 0.06 | -0.03 | -0.02 | 0.29 | 0.22 | 0.17 | 0.30 | 0.40 | 0.54 | 0.36 | 0.26 | 0.33 | 0.12 | -0.05 | 0.10 | 0.19 | 0.33 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.03 | -0.11 | -1.26 |
| 2013 | 0.15 | 1.05 | -0.87 |
| 2014 | -0.02 | -1.34 | -4.02 |
| 2015 | -0.12 | -1.07 | -3.13 |
| 2016 | -0.18 | -1.62 | -3.68 |
| 2017 | -0.62 | 1.47 | -1.03 |
| 2018 | -0.00 | 0.55 | -1.98 |
| 2019 | -0.30 | 3.53 | 1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.07 | 0.01 |
