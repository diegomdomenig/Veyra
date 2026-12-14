# dx_dom_seasonality__m96_rank

Mean industry-relative return on the coming session's trading day of the month (1-10 from the start, last 10 from the end) over the past M months (skip 21 sessions) [months=96, rank].

Family D, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 18.6% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year | 1.18% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.04 | 0.07 | 0.04 | 0.10 | 0.51 | 0.03 | 0.46 | 0.02 | -0.27 | -0.42 | -0.16 | -0.37 | 0.24 | 0.53 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.15 | 0.56 | -16.06% | 16.61% | 131.9% |
| 2 | -5.43 | 0.27 | -9.66% | 9.89% | 78.5% |
| 5 | -2.89 | 0.32 | -6.17% | 6.60% | 52.4% |
| 10 | -1.42 | 0.43 | -3.39% | 4.15% | 33.0% |
| 20 | -0.54 | 0.51 | -1.34% | 2.35% | 18.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.07 | 0.04 | -0.01 | 0.10 | 0.08 | 0.06 | -0.03 | 0.05 | 0.18 | -0.00 | 0.02 | 0.13 | 0.16 | 0.37 | 0.15 | 0.08 | 0.20 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | 0.60 | -0.52 |
| 2013 | 0.18 | -1.22 | -3.06 |
| 2014 | 0.08 | -0.11 | -1.89 |
| 2015 | 0.45 | 1.82 | 0.81 |
| 2016 | -0.20 | -0.96 | -1.81 |
| 2017 | 0.47 | 1.94 | 0.86 |
| 2018 | -0.02 | 0.67 | -0.16 |
| 2019 | 0.46 | 0.86 | 0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.21 | 0.25 |
