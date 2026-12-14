# dx_insider_plan_redflag__h60_rank

Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 footnote) whose first observed sale came within 30 days of adoption or amendment (short cooling-off), from the known session of the first Form 4 citing the plan, summed over the last h sessions [h=60, rank].

Family D, catalogue idea IN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **0.06** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year | 0.02% / 0.97% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | 0.02 | -0.02 | 0.03 | 0.08 | -0.15 | -0.01 | -0.08 | -0.06 | 0.09 | 0.06 | 0.02 | -0.01 | -0.04 | 0.05 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.33 | -0.11% | 0.91% | 7.2% |
| 2 | 0.01 | 0.30 | 0.04% | 0.64% | 5.1% |
| 5 | 0.06 | 0.32 | 0.18% | 0.54% | 4.3% |
| 10 | 0.05 | 0.30 | 0.15% | 0.47% | 3.7% |
| 20 | -0.06 | 0.18 | -0.15% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.14 | 0.12 | 0.15 | 0.19 | 0.17 | 0.13 | 0.16 | 0.22 | 0.15 | 0.13 | 0.16 | 0.16 | 0.13 | 0.15 | 0.13 | 0.18 | 0.19 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 2.07 | 1.73 |
| 2013 | 0.45 | -0.56 | -0.85 |
| 2014 | -0.02 | -0.55 | -0.85 |
| 2015 | 1.23 | 0.75 | 0.52 |
| 2016 | -1.21 | 0.38 | 0.12 |
| 2017 | 0.02 | 1.10 | 0.83 |
| 2018 | -0.48 | 0.03 | -0.21 |
| 2019 | 0.62 | -0.42 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.04 | 0.41 |
