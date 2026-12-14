# dx_mda_tone_chg__h32_z

MD&A tone change: change of LM tone in the 10-K Item 7 / 10-Q MD&A against the previous one, z-scored against the firm's previous 8 changes; held h sessions [h=32, z].

Family D, catalogue idea TX4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.23% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.03 | 0.00 | 0.03 | 0.04 | 0.28 | -0.02 | 0.06 | 0.02 | -0.12 | -0.05 | -0.11 | -0.04 | 0.02 | 0.09 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.51 | -1.77% | 2.64% | 21.0% |
| 2 | -0.68 | -0.05 | -0.90% | 0.59% | 4.7% |
| 5 | -0.65 | -0.07 | -0.86% | 0.52% | 4.1% |
| 10 | -0.64 | -0.11 | -0.86% | 0.47% | 3.7% |
| 20 | -0.67 | -0.20 | -0.94% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.17 | 0.08 | 0.06 | 0.07 | 0.14 | 0.12 | 0.18 | 0.12 | 0.21 | 0.20 | 0.23 | 0.20 | 0.26 | 0.27 | 0.24 | 0.15 | 0.17 | 0.12 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | 0.31 | -0.23 |
| 2013 | 0.17 | -0.48 | -1.06 |
| 2014 | 0.05 | -0.59 | -1.23 |
| 2015 | 0.69 | 0.79 | 0.30 |
| 2016 | -0.64 | -0.46 | -0.97 |
| 2017 | 0.79 | -0.21 | -0.75 |
| 2018 | 0.09 | 0.19 | -0.31 |
| 2019 | 0.42 | -0.60 | -1.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.15 | 0.32 |
