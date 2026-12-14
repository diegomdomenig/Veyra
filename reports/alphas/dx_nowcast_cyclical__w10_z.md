# dx_nowcast_cyclical__w10_z

GDPNow revisions summed over 10 sessions (scaled by their expanding RMS) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=10, z].

Family D, catalogue idea R10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -1.68 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 23.0% |
| cost-model cost a year | 6.92% |
| long leg / short leg excess return a year | 1.08% / 1.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 63% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.02 | 0.01 | -0.03 | 0.01 | -0.02 | 0.02 | 0.00 | 0.03 | -0.01 | 0.03 | 0.00 | 0.03 | -0.01 | 0.01 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.79 | -0.89% | 2.89% | 23.0% |
| 2 | -0.60 | 0.25 | -1.65% | 2.17% | 17.2% |
| 5 | -0.58 | 0.08 | -1.61% | 1.66% | 13.2% |
| 10 | -0.50 | 0.04 | -1.38% | 1.31% | 10.4% |
| 20 | -0.51 | -0.10 | -1.46% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | -0.13 | -0.02 | -0.10 | 0.12 | -0.16 | -0.12 | 0.01 | 0.00 | -0.10 | -0.36 | -0.16 | 0.03 | -0.18 | -0.20 | -0.09 | -0.08 | -0.18 | -0.27 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.53 | -0.48 | -2.36 |
| 2015 | -0.10 | -0.10 | -1.47 |
| 2016 | 0.28 | 1.16 | 0.33 |
| 2017 | 0.47 | 0.65 | -1.03 |
| 2018 | 0.57 | 2.33 | 0.50 |
| 2019 | 0.74 | 1.47 | 0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.23 | 0.27 |
