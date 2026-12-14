# dx_news_sent_mom_ev__w63_z

NW4 with the w-session-return part removed on names with material news only (others 0): mean Jev sentiment of articles with materiality >= 2 over the last w sessions [w=63, z].

Family D, catalogue idea NW4b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | -0.16% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.16 | -0.03 | 0.05 | 0.06 | 0.44 | -0.03 | 0.27 | -0.02 | -0.23 | -0.20 | -0.20 | -0.17 | 0.21 | 0.29 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.08 | -1.34% | 1.21% | 9.6% |
| 2 | -0.85 | -0.19 | -1.26% | 0.73% | 5.8% |
| 5 | -0.83 | -0.27 | -1.23% | 0.58% | 4.6% |
| 10 | -0.78 | -0.28 | -1.16% | 0.50% | 4.0% |
| 20 | -0.69 | -0.24 | -1.03% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.18 | 0.17 | 0.16 | 0.15 | 0.17 | 0.17 | 0.15 | 0.15 | 0.16 | 0.15 | 0.14 | 0.13 | 0.13 | 0.14 | 0.12 | 0.15 | 0.15 | 0.13 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | -0.72 | -1.25 |
| 2013 | 0.30 | -0.21 | -0.73 |
| 2014 | 0.23 | 0.10 | -0.44 |
| 2015 | 0.66 | 0.96 | 0.45 |
| 2016 | -0.12 | -2.25 | -2.63 |
| 2017 | 0.54 | 1.67 | 1.15 |
| 2018 | 0.02 | -0.21 | -0.68 |
| 2019 | 0.11 | -0.31 | -0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.31 | 0.44 |
