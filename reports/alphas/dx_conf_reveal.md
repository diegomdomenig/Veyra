# dx_conf_reveal

Positions revealed by late 13F NEW HOLDINGS amendments (filed > 90 days after the quarter; confidential treatment ending): value over market cap, linearly decaying over 126 sessions from `known` (XML era: 2013-Q2 filings on) [h=126, rank].

Family D, catalogue idea O3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.04% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.23 | 0.08 | -0.04 | -0.13 | -0.31 | 0.01 | -0.15 | 0.04 | 0.18 | 0.17 | 0.28 | 0.22 | -0.18 | 0.24 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.06 | -0.46% | 0.34% | 2.7% |
| 2 | -0.25 | 0.07 | -0.40% | 0.30% | 2.4% |
| 5 | -0.23 | 0.08 | -0.36% | 0.28% | 2.2% |
| 10 | -0.21 | 0.08 | -0.34% | 0.27% | 2.1% |
| 20 | -0.25 | 0.04 | -0.40% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.18 | 0.17 | 0.15 | 0.18 | 0.20 | 0.20 | 0.18 | 0.19 | 0.20 | 0.20 | 0.18 | 0.21 | 0.20 | 0.20 | 0.17 | 0.14 | 0.15 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.44 | -0.34 | -0.61 |
| 2014 | 0.24 | 0.11 | -0.27 |
| 2015 | 0.15 | -0.31 | -0.64 |
| 2016 | 0.47 | 2.38 | 2.02 |
| 2017 | 0.24 | -0.31 | -0.68 |
| 2018 | -0.10 | -0.72 | -1.03 |
| 2019 | -0.03 | -0.04 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.24 | 0.15 |
