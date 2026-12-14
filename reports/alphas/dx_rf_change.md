# dx_rf_change

Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K Item 1A (low = large edits = sell), held h sessions after the 10-K [h=126, rank].

Family D, catalogue idea TX1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.63% / 0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.04 | -0.00 | 0.03 | -0.03 | 0.13 | 0.05 | 0.09 | -0.01 | -0.12 | -0.14 | 0.02 | -0.26 | 0.03 | 0.09 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.28 | -0.48% | 0.87% | 6.9% |
| 2 | 0.09 | 0.54 | 0.11% | 0.28% | 2.2% |
| 5 | 0.07 | 0.50 | 0.08% | 0.26% | 2.1% |
| 10 | 0.04 | 0.46 | 0.05% | 0.25% | 2.0% |
| 20 | 0.02 | 0.43 | 0.03% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.23 | 0.24 | 0.23 | 0.23 | 0.24 | 0.21 | 0.22 | 0.26 | 0.18 | 0.13 | 0.10 | 0.10 | 0.10 | 0.14 | 0.16 | 0.21 | 0.21 | 0.22 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | 0.77 | 0.34 |
| 2013 | 0.18 | -0.14 | -0.61 |
| 2014 | 0.23 | 0.35 | -0.10 |
| 2015 | 0.62 | 1.29 | 0.85 |
| 2016 | 0.03 | -0.52 | -0.94 |
| 2017 | 0.28 | 1.53 | 1.05 |
| 2018 | 0.79 | 1.29 | 0.85 |
| 2019 | 0.33 | -0.22 | -0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.42 | 0.05 |
