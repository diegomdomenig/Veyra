# dx_footprint_rev__n126_rank

Conditioner K4: minus today's industry-relative return x today's intraday R^2 with the sector ETF over its W-session norm [norm window=126, rank].

Family D, catalogue idea K4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.92 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 29.1% |
| cost-model cost a year | 5.75% |
| long leg / short leg excess return a year | 1.63% / 1.07% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.31 | 0.05 | -0.13 | -0.04 | 0.13 | -0.46 | -0.51 | -0.19 | -0.14 | 0.16 | 0.25 | 0.15 | 0.22 | -0.10 | 0.55 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.78 | 0.81 | -15.31% | 16.88% | 134.0% |
| 2 | -2.73 | 1.37 | -6.86% | 10.06% | 79.9% |
| 5 | -1.32 | 1.44 | -3.42% | 6.91% | 54.8% |
| 10 | -0.67 | 1.29 | -1.81% | 5.05% | 40.1% |
| 20 | -0.42 | 0.92 | -1.22% | 3.67% | 29.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.16 | 0.13 | 0.17 | -0.12 | -0.03 | 0.11 | 0.12 | 0.00 | -0.11 | 0.08 | 0.14 | 0.11 | 0.07 | -0.17 | -0.13 | 0.12 | 0.10 | -0.17 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 1.91 | 0.38 |
| 2013 | 0.62 | 2.23 | 0.21 |
| 2014 | 1.36 | -0.72 | -1.94 |
| 2015 | 1.06 | -0.34 | -1.39 |
| 2016 | 0.70 | 1.98 | 0.68 |
| 2017 | 0.53 | 0.74 | -0.76 |
| 2018 | 0.81 | 0.59 | -0.71 |
| 2019 | 0.68 | 1.93 | 0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.92 | 1.13 |
