# dx_conf_reveal__h63_z

Positions revealed by late 13F NEW HOLDINGS amendments (filed > 90 days after the quarter; confidential treatment ending): value over market cap, linearly decaying over 63 sessions from `known` (XML era: 2013-Q2 filings on) [h=63, z].

Family D, catalogue idea O3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.30% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 79% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.20 | 0.04 | -0.03 | -0.08 | -0.30 | -0.01 | -0.15 | 0.01 | 0.15 | 0.18 | 0.24 | 0.20 | -0.17 | 0.20 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.11 | -1.01% | 0.62% | 4.9% |
| 2 | -0.44 | -0.05 | -0.79% | 0.50% | 3.9% |
| 5 | -0.40 | -0.05 | -0.71% | 0.43% | 3.4% |
| 10 | -0.33 | -0.01 | -0.58% | 0.36% | 2.9% |
| 20 | -0.34 | -0.05 | -0.59% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.22 | 0.22 | 0.20 | 0.21 | 0.20 | 0.20 | 0.21 | 0.20 | 0.20 | 0.16 | 0.14 | 0.16 | 0.14 | 0.17 | 0.12 | 0.11 | 0.11 | 0.18 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.20 | 0.29 | -0.05 |
| 2014 | 0.13 | 0.19 | -0.17 |
| 2015 | 0.00 | -0.43 | -0.78 |
| 2016 | 0.76 | 0.74 | 0.35 |
| 2017 | -0.26 | 0.29 | -0.13 |
| 2018 | 0.28 | -0.99 | -1.35 |
| 2019 | 0.18 | 0.08 | -0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.25 | 0.22 |
