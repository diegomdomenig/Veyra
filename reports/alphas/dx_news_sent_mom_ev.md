# dx_news_sent_mom_ev

NW4 with the w-session-return part removed on names with material news only (others 0): mean Jev sentiment of articles with materiality >= 2 over the last w sessions [w=63, rank].

Family D, catalogue idea NW4b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | -0.35 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | -0.15% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.16 | -0.03 | 0.06 | 0.06 | 0.46 | -0.03 | 0.28 | -0.01 | -0.25 | -0.21 | -0.19 | -0.19 | 0.21 | 0.31 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.08 | -1.33% | 1.19% | 9.5% |
| 2 | -0.92 | -0.24 | -1.30% | 0.72% | 5.7% |
| 5 | -0.92 | -0.34 | -1.31% | 0.58% | 4.6% |
| 10 | -0.89 | -0.37 | -1.28% | 0.50% | 3.9% |
| 20 | -0.81 | -0.35 | -1.20% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.19 | 0.20 | 0.18 | 0.18 | 0.18 | 0.20 | 0.19 | 0.20 | 0.18 | 0.18 | 0.17 | 0.17 | 0.16 | 0.16 | 0.13 | 0.16 | 0.15 | 0.13 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | -1.23 | -1.75 |
| 2013 | 0.37 | -0.41 | -0.95 |
| 2014 | 0.18 | 0.34 | -0.22 |
| 2015 | 0.71 | 1.03 | 0.52 |
| 2016 | -0.11 | -2.26 | -2.64 |
| 2017 | 0.54 | 1.50 | 0.97 |
| 2018 | 0.01 | -0.36 | -0.84 |
| 2019 | 0.18 | -0.42 | -0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.30 | 0.44 |
