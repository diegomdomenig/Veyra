# dx_news_sent_mom_ev__w126_rank

NW4 with the w-session-return part removed on names with material news only (others 0): mean Jev sentiment of articles with materiality >= 2 over the last w sessions [w=126, rank].

Family D, catalogue idea NW4b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.15% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.13 | -0.01 | 0.05 | 0.04 | 0.35 | -0.04 | 0.27 | -0.03 | -0.19 | -0.19 | -0.14 | -0.16 | 0.18 | 0.21 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.12 | -1.27% | 0.86% | 6.9% |
| 2 | -0.84 | -0.27 | -1.14% | 0.53% | 4.2% |
| 5 | -0.80 | -0.30 | -1.08% | 0.43% | 3.4% |
| 10 | -0.75 | -0.28 | -1.01% | 0.38% | 3.0% |
| 20 | -0.68 | -0.24 | -0.91% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.18 | 0.17 | 0.17 | 0.18 | 0.20 | 0.21 | 0.19 | 0.20 | 0.19 | 0.17 | 0.18 | 0.19 | 0.19 | 0.19 | 0.18 | 0.20 | 0.19 | 0.18 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | -1.08 | -1.56 |
| 2013 | 0.11 | -0.49 | -1.00 |
| 2014 | 0.41 | 0.36 | -0.15 |
| 2015 | 0.54 | 0.10 | -0.38 |
| 2016 | -0.22 | -1.87 | -2.22 |
| 2017 | 0.55 | 1.32 | 0.87 |
| 2018 | 0.04 | 1.01 | 0.54 |
| 2019 | 0.32 | -0.41 | -0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.24 | 0.46 |
