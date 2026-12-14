# dx_short_exdiv_cover__k10_z

Declared dividends: yield x rank of persistent short volume (S1), long the 10 sessions before the ex-date, short the 10 after (used from the session after the declaration) [k=10, z].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -2.19 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.25 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.77 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **-0.90** |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 13.6% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year | 0.08% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.08 | 0.02 | 0.03 | 0.04 | 0.27 | -0.04 | 0.23 | 0.01 | -0.32 | -0.14 | -0.12 | -0.16 | 0.08 | 0.18 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.45 | -0.77 | -5.36% | 3.91% | 31.1% |
| 2 | -2.77 | -0.54 | -4.10% | 3.05% | 24.2% |
| 5 | -2.06 | -0.02 | -2.88% | 2.60% | 20.7% |
| 10 | -1.44 | 0.33 | -1.94% | 2.14% | 17.0% |
| 20 | -0.90 | 0.53 | -1.23% | 1.71% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.18 | -0.16 | -0.02 | 0.22 | 0.38 | 0.32 | 0.31 | 0.41 | 0.55 | 0.61 | 0.56 | 0.43 | 0.45 | 0.35 | 0.26 | 0.29 | 0.27 | 0.23 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 0.72 | -0.14 |
| 2013 | -0.04 | 0.44 | -1.00 |
| 2014 | -0.17 | -0.75 | -2.54 |
| 2015 | -0.68 | -0.20 | -1.61 |
| 2016 | -0.57 | -1.96 | -3.34 |
| 2017 | -0.91 | 2.21 | 0.64 |
| 2018 | -0.38 | 0.77 | -0.83 |
| 2019 | -0.20 | 3.01 | 1.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.41 | -0.15 |
