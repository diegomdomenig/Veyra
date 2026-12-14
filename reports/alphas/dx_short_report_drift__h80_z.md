# dx_short_report_drift__h80_z

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=80, z].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **0.41** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 0.5% |
| cost-model cost a year | 0.22% |
| long leg / short leg excess return a year | 0.13% / 0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.02 | -0.02 | -0.03 | 0.01 | -0.01 | 0.00 | -0.03 | 0.03 | 0.03 | -0.02 | -0.00 | -0.01 | 0.01 | 0.01 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.47 | 0.48% | 0.06% | 0.5% |
| 2 | -0.14 | -0.05 | -0.37% | 0.15% | 1.2% |
| 5 | -0.20 | -0.10 | -0.48% | 0.15% | 1.2% |
| 10 | -0.26 | -0.17 | -0.64% | 0.14% | 1.1% |
| 20 | -0.32 | -0.23 | -0.77% | 0.14% | 1.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.32 | -0.29 | -0.20 | 0.25 | -0.51 | -0.56 | -0.69 | -0.80 | -0.77 | -0.73 | -1.25 | -1.36 | -1.27 | -1.22 | -0.84 | -0.76 | -0.95 | -0.52 | -0.93 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | 1.19 | 0.92 | 0.80 |
| 2018 | nan | n/a | n/a |
| 2019 | -0.45 | 1.06 | 0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.44 | 1.61 |
