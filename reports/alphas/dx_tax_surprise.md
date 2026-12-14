# dx_tax_surprise

Tax-expense surprise: quarterly income tax expense minus the same quarter a year earlier, over assets a year earlier, held h sessions after the 10-Q/10-K, rank residualised on the recent EPS surprise (sue); quarters touched by the 2017 tax act dropped [h=63, rank].

Family D, catalogue idea FN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.55% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.03 | 0.02 | -0.04 | -0.03 | 0.28 | -0.00 | 0.17 | -0.02 | -0.10 | -0.12 | -0.03 | -0.17 | 0.16 | 0.13 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.41 | -0.43% | 0.97% | 7.7% |
| 2 | 0.03 | 0.56 | 0.04% | 0.47% | 3.7% |
| 5 | 0.03 | 0.53 | 0.04% | 0.42% | 3.3% |
| 10 | 0.01 | 0.48 | 0.02% | 0.38% | 3.0% |
| 20 | -0.00 | 0.43 | -0.00% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.40 | 0.41 | 0.37 | 0.40 | 0.44 | 0.44 | 0.43 | 0.44 | 0.40 | 0.39 | 0.36 | 0.34 | 0.34 | 0.35 | 0.32 | 0.30 | 0.31 | 0.29 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.52 | 0.12 | -0.37 |
| 2013 | 0.07 | -1.67 | -2.31 |
| 2014 | 0.50 | 1.09 | 0.48 |
| 2015 | 0.97 | 1.73 | 1.27 |
| 2016 | -0.14 | -0.88 | -1.32 |
| 2017 | 0.42 | 1.38 | 0.78 |
| 2018 | 0.60 | 0.49 | 0.11 |
| 2019 | 0.23 | 1.89 | 1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.53 | 0.23 |
