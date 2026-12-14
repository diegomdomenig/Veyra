# dx_conf_reveal__h63_rank

Positions revealed by late 13F NEW HOLDINGS amendments (filed > 90 days after the quarter; confidential treatment ending): value over market cap, linearly decaying over 63 sessions from `known` (XML era: 2013-Q2 filings on) [h=63, rank].

Family D, catalogue idea O3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -0.09% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.22 | 0.07 | -0.04 | -0.12 | -0.32 | -0.01 | -0.18 | 0.04 | 0.19 | 0.18 | 0.28 | 0.22 | -0.18 | 0.24 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.13 | -1.03% | 0.62% | 4.9% |
| 2 | -0.56 | -0.11 | -0.89% | 0.50% | 4.0% |
| 5 | -0.50 | -0.10 | -0.78% | 0.42% | 3.4% |
| 10 | -0.42 | -0.05 | -0.65% | 0.36% | 2.9% |
| 20 | -0.36 | -0.03 | -0.57% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.05 | 0.07 | 0.05 | 0.08 | 0.10 | 0.11 | 0.07 | 0.03 | 0.03 | 0.05 | 0.06 | 0.10 | 0.12 | 0.11 | 0.09 | 0.08 | 0.10 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.41 | -0.48 | -0.74 |
| 2014 | -0.05 | 0.05 | -0.36 |
| 2015 | 0.12 | -0.52 | -0.87 |
| 2016 | 0.46 | 2.24 | 1.84 |
| 2017 | -0.14 | -0.56 | -0.98 |
| 2018 | -0.18 | -1.01 | -1.36 |
| 2019 | 0.01 | 0.25 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.10 | 0.02 |
