# dx_short_report_drift__h20_rank

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=20, rank].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.44% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year | 0.19% / 3.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.06 | 0.03 | -0.00 | -0.08 | -0.09 | 0.02 | -0.03 | 0.01 | 0.03 | -0.01 | 0.01 | 0.02 | -0.03 | 0.02 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.30 | -4.33% | 1.18% | 9.4% |
| 2 | -0.26 | -0.12 | -3.14% | 1.41% | 11.2% |
| 5 | 0.08 | 0.19 | 0.81% | 1.01% | 8.0% |
| 10 | 0.20 | 0.31 | 1.99% | 0.83% | 6.6% |
| 20 | 0.28 | 0.39 | 2.44% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.25 | -0.34 | -0.16 | -0.15 | -0.16 | -0.07 | 0.03 | 0.16 | 0.19 | 0.07 | 0.00 | 0.17 | -0.14 | -0.42 | -0.44 | -0.45 | -0.38 | -0.52 | -0.64 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.14 | 0.94 | 0.86 |
| 2013 | -1.56 | -0.43 | -0.54 |
| 2014 | 1.48 | 2.30 | 2.18 |
| 2015 | -0.65 | 0.11 | 0.03 |
| 2016 | -1.28 | -0.24 | -0.36 |
| 2017 | -0.54 | -1.41 | -1.54 |
| 2018 | -1.36 | 1.81 | 1.66 |
| 2019 | 1.44 | -0.21 | -0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.47 | -0.07 |
