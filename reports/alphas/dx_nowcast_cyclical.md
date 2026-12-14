# dx_nowcast_cyclical

GDPNow revisions summed over 21 sessions (scaled by their expanding RMS) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=21, rank].

Family D, catalogue idea R10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 7.8% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year | 0.23% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.03 | 0.02 | 0.00 | 0.04 | 0.06 | 0.05 | 0.08 | -0.04 | -0.04 | -0.05 | -0.05 | -0.01 | 0.06 | 0.02 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.17 | -1.78% | 1.96% | 15.5% |
| 2 | -0.61 | 0.14 | -1.29% | 1.41% | 11.2% |
| 5 | -0.46 | 0.07 | -0.99% | 0.98% | 7.8% |
| 10 | -0.54 | -0.07 | -1.18% | 0.85% | 6.7% |
| 20 | -0.60 | -0.21 | -1.31% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.07 | -0.06 | 0.09 | 0.08 | 0.02 | -0.05 | -0.28 | -0.16 | -0.25 | -0.08 | -0.00 | -0.09 | -0.14 | -0.20 | -0.20 | -0.22 | -0.25 | -0.26 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.22 | 0.19 | -0.65 |
| 2015 | -0.25 | -0.40 | -0.96 |
| 2016 | -0.53 | 0.18 | -0.26 |
| 2017 | 0.40 | 1.49 | 0.93 |
| 2018 | 0.19 | -1.14 | -2.04 |
| 2019 | 0.29 | 0.30 | -0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.00 | 0.06 |
