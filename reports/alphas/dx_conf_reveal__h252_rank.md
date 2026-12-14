# dx_conf_reveal__h252_rank

Positions revealed by late 13F NEW HOLDINGS amendments (filed > 90 days after the quarter; confidential treatment ending): value over market cap, linearly decaying over 252 sessions from `known` (XML era: 2013-Q2 filings on) [h=252, rank].

Family D, catalogue idea O3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | -0.01% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.24 | 0.09 | -0.03 | -0.14 | -0.32 | 0.02 | -0.17 | 0.05 | 0.19 | 0.17 | 0.29 | 0.23 | -0.18 | 0.25 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.04 | -0.43% | 0.30% | 2.4% |
| 2 | -0.25 | 0.05 | -0.39% | 0.27% | 2.1% |
| 5 | -0.23 | 0.06 | -0.37% | 0.25% | 2.0% |
| 10 | -0.24 | 0.05 | -0.38% | 0.24% | 1.9% |
| 20 | -0.29 | -0.01 | -0.46% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.14 | 0.13 | 0.11 | 0.14 | 0.16 | 0.16 | 0.14 | 0.15 | 0.16 | 0.16 | 0.14 | 0.16 | 0.16 | 0.16 | 0.13 | 0.11 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.44 | -0.27 | -0.53 |
| 2014 | 0.19 | 0.30 | -0.08 |
| 2015 | 0.07 | -0.53 | -0.86 |
| 2016 | 0.41 | 2.60 | 2.25 |
| 2017 | 0.23 | -0.15 | -0.52 |
| 2018 | -0.12 | -0.75 | -1.05 |
| 2019 | -0.12 | -0.41 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.21 | 0.10 |
