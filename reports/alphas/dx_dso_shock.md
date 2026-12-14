# dx_dso_shock

DSO shock: minus the relative change of days sales outstanding (receivables / quarterly revenue x 91) against the same quarter a year earlier, held h sessions after the filing [h=63, rank].

Family D, catalogue idea FN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.58% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 49% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.02 | -0.01 | 0.08 | -0.03 | 0.06 | 0.01 | -0.06 | 0.02 | -0.02 | -0.10 | 0.02 | -0.03 | 0.10 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.58 | -0.08% | 0.84% | 6.7% |
| 2 | -0.04 | 0.38 | -0.06% | 0.42% | 3.3% |
| 5 | -0.09 | 0.30 | -0.15% | 0.38% | 3.0% |
| 10 | -0.11 | 0.26 | -0.19% | 0.36% | 2.8% |
| 20 | -0.08 | 0.27 | -0.14% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.18 | 0.19 | 0.18 | 0.19 | 0.19 | 0.19 | 0.17 | 0.18 | 0.11 | 0.12 | 0.11 | 0.08 | 0.06 | 0.05 | 0.05 | 0.03 | 0.02 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | 1.59 | 1.17 |
| 2013 | 0.69 | 1.76 | 1.31 |
| 2014 | 0.25 | 1.07 | 0.68 |
| 2015 | -0.03 | -1.15 | -1.56 |
| 2016 | 0.58 | 1.61 | 1.23 |
| 2017 | 0.07 | -0.77 | -1.22 |
| 2018 | 0.50 | -0.50 | -0.96 |
| 2019 | -0.37 | -0.70 | -1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.31 | 0.25 |
