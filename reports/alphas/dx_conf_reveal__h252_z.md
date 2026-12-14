# dx_conf_reveal__h252_z

Positions revealed by late 13F NEW HOLDINGS amendments (filed > 90 days after the quarter; confidential treatment ending): value over market cap, linearly decaying over 252 sessions from `known` (XML era: 2013-Q2 filings on) [h=252, z].

Family D, catalogue idea O3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | -0.32% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.22 | 0.08 | -0.02 | -0.12 | -0.32 | -0.01 | -0.17 | 0.01 | 0.16 | 0.16 | 0.25 | 0.24 | -0.20 | 0.24 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.16 | -0.80% | 0.31% | 2.4% |
| 2 | -0.40 | -0.15 | -0.74% | 0.27% | 2.1% |
| 5 | -0.40 | -0.15 | -0.73% | 0.25% | 2.0% |
| 10 | -0.41 | -0.17 | -0.75% | 0.24% | 1.9% |
| 20 | -0.44 | -0.21 | -0.81% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.05 | 0.07 | 0.06 | 0.06 | 0.05 | 0.07 | 0.08 | 0.09 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.08 | 0.08 | 0.09 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.19 | 0.28 | -0.04 |
| 2014 | -0.05 | 0.15 | -0.07 |
| 2015 | -0.02 | -0.90 | -1.19 |
| 2016 | 0.45 | 1.98 | 1.67 |
| 2017 | 0.03 | -0.09 | -0.43 |
| 2018 | -0.03 | -1.42 | -1.68 |
| 2019 | 0.01 | -0.66 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.18 | -0.01 |
