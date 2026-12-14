# dx_news_sent_mom_ev__w21_z

NW4 with the w-session-return part removed on names with material news only (others 0): mean Jev sentiment of articles with materiality >= 2 over the last w sessions [w=21, z].

Family D, catalogue idea NW4b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.83** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 5.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year | -0.25% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.16 | -0.05 | 0.08 | 0.06 | 0.48 | -0.00 | 0.26 | -0.00 | -0.22 | -0.22 | -0.24 | -0.21 | 0.21 | 0.33 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | -0.05 | -2.82% | 2.49% | 19.8% |
| 2 | -1.40 | -0.34 | -2.32% | 1.51% | 12.0% |
| 5 | -1.26 | -0.41 | -2.12% | 1.18% | 9.4% |
| 10 | -1.06 | -0.37 | -1.81% | 0.93% | 7.4% |
| 20 | -0.83 | -0.29 | -1.45% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.01 | 0.00 | 0.03 | -0.03 | 0.05 | 0.03 | 0.02 | -0.00 | -0.02 | 0.00 | -0.03 | -0.00 | 0.01 | 0.04 | 0.06 | 0.11 | 0.12 | 0.08 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | -1.16 | -1.75 |
| 2013 | 0.06 | 0.52 | -0.06 |
| 2014 | 0.25 | -0.80 | -1.47 |
| 2015 | 0.38 | 0.77 | 0.22 |
| 2016 | -0.46 | -2.39 | -2.84 |
| 2017 | 0.21 | 1.72 | 1.09 |
| 2018 | -0.11 | -0.34 | -0.95 |
| 2019 | 0.12 | 0.02 | -0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.03 | 0.25 |
