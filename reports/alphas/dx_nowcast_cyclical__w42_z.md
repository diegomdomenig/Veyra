# dx_nowcast_cyclical__w42_z

GDPNow revisions summed over 42 sessions (scaled by their expanding RMS) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=42, z].

Family D, catalogue idea R10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.08% |
| long leg / short leg excess return a year | 0.04% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 61% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.05 | -0.01 | -0.00 | 0.08 | 0.05 | 0.05 | 0.10 | -0.07 | -0.07 | -0.01 | -0.04 | -0.02 | 0.07 | 0.03 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.05 | -1.89% | 1.86% | 14.8% |
| 2 | -0.48 | 0.05 | -1.35% | 1.33% | 10.6% |
| 5 | -0.49 | -0.08 | -1.35% | 0.96% | 7.6% |
| 10 | -0.64 | -0.31 | -1.74% | 0.74% | 5.9% |
| 20 | -0.67 | -0.41 | -1.83% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.09 | 0.19 | 0.16 | 0.05 | -0.15 | -0.25 | -0.24 | -0.15 | -0.06 | 0.05 | 0.08 | 0.07 | -0.05 | -0.15 | -0.12 | -0.01 | -0.16 | -0.12 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | 0.14 | 0.25 | -0.78 |
| 2015 | -0.67 | -0.20 | -0.71 |
| 2016 | 0.20 | 0.17 | -0.22 |
| 2017 | 0.80 | 1.89 | 1.15 |
| 2018 | -0.16 | -1.21 | -2.16 |
| 2019 | -0.29 | -0.24 | -0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.08 | -0.01 |
