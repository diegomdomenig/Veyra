# dx_news_sent_mom_ev__w21_rank

NW4 with the w-session-return part removed on names with material news only (others 0): mean Jev sentiment of articles with materiality >= 2 over the last w sessions [w=21, rank].

Family D, catalogue idea NW4b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | -0.40 |
| **Sharpe, net of 5 bps/side** | **-0.96** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.65% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | -0.48% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | 0.15 | -0.04 | 0.08 | 0.04 | 0.50 | 0.03 | 0.26 | 0.02 | -0.23 | -0.22 | -0.23 | -0.20 | 0.21 | 0.35 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | -0.36 | -3.14% | 2.34% | 18.5% |
| 2 | -1.67 | -0.56 | -2.61% | 1.48% | 11.7% |
| 5 | -1.49 | -0.60 | -2.38% | 1.18% | 9.3% |
| 10 | -1.25 | -0.52 | -2.06% | 0.94% | 7.5% |
| 20 | -0.96 | -0.40 | -1.65% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | -0.03 | -0.01 | -0.05 | 0.04 | 0.04 | -0.00 | -0.00 | -0.00 | -0.00 | -0.05 | -0.02 | -0.01 | 0.04 | 0.06 | 0.14 | 0.14 | 0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | -1.29 | -1.87 |
| 2013 | 0.04 | 0.14 | -0.47 |
| 2014 | 0.16 | -0.61 | -1.33 |
| 2015 | 0.29 | 0.85 | 0.28 |
| 2016 | -0.37 | -2.40 | -2.87 |
| 2017 | 0.12 | 1.60 | 0.96 |
| 2018 | -0.22 | -0.66 | -1.30 |
| 2019 | 0.18 | -0.22 | -0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.01 | 0.15 |
