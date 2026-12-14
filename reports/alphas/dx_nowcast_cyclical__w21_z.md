# dx_nowcast_cyclical__w21_z

GDPNow revisions summed over 21 sessions (scaled by their expanding RMS) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=21, z].

Family D, catalogue idea R10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year | 0.21% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 62% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.03 | 0.01 | 0.00 | 0.05 | 0.05 | 0.06 | 0.09 | -0.05 | -0.05 | -0.05 | -0.03 | -0.02 | 0.07 | 0.03 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.17 | -1.74% | 2.04% | 16.2% |
| 2 | -0.39 | 0.20 | -1.07% | 1.44% | 11.4% |
| 5 | -0.21 | 0.22 | -0.57% | 1.00% | 8.0% |
| 10 | -0.32 | 0.06 | -0.88% | 0.87% | 6.9% |
| 20 | -0.45 | -0.15 | -1.29% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | 0.04 | 0.16 | 0.15 | 0.00 | -0.00 | -0.20 | 0.01 | -0.09 | 0.09 | 0.10 | 0.03 | -0.02 | -0.08 | -0.05 | -0.07 | -0.11 | -0.13 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.11 | 0.92 | 0.13 |
| 2015 | -0.12 | 0.12 | -0.29 |
| 2016 | -0.51 | 0.41 | 0.08 |
| 2017 | 0.53 | 1.17 | 0.71 |
| 2018 | 0.22 | -1.22 | -1.97 |
| 2019 | 0.47 | 0.43 | -0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.10 | 0.13 |
