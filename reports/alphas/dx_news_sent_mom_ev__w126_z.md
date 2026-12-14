# dx_news_sent_mom_ev__w126_z

NW4 with the w-session-return part removed on names with material news only (others 0): mean Jev sentiment of articles with materiality >= 2 over the last w sessions [w=126, z].

Family D, catalogue idea NW4b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.19% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.13 | -0.01 | 0.04 | 0.05 | 0.32 | -0.05 | 0.26 | -0.04 | -0.19 | -0.17 | -0.15 | -0.14 | 0.18 | 0.19 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.08 | -1.23% | 0.86% | 6.9% |
| 2 | -0.77 | -0.21 | -1.08% | 0.53% | 4.2% |
| 5 | -0.73 | -0.23 | -1.02% | 0.44% | 3.5% |
| 10 | -0.67 | -0.21 | -0.93% | 0.39% | 3.1% |
| 20 | -0.61 | -0.17 | -0.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.16 | 0.16 | 0.16 | 0.18 | 0.19 | 0.17 | 0.17 | 0.17 | 0.15 | 0.16 | 0.16 | 0.17 | 0.16 | 0.16 | 0.18 | 0.17 | 0.16 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | -0.57 | -1.07 |
| 2013 | 0.08 | -0.29 | -0.80 |
| 2014 | 0.36 | 0.02 | -0.48 |
| 2015 | 0.54 | -0.26 | -0.75 |
| 2016 | -0.25 | -1.91 | -2.26 |
| 2017 | 0.55 | 1.64 | 1.20 |
| 2018 | 0.02 | 1.06 | 0.62 |
| 2019 | 0.27 | -0.35 | -0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.25 | 0.43 |
