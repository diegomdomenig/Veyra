# dx_acq_vs_organic_growth

Minus acquired growth: change in goodwill + intangibles over `lag` sessions over total assets `lag` sessions ago (the acquisition leg of the asset-growth split) [lag=252, rank].

Family D, catalogue idea EV4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.82% / -0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | -0.06 | 0.01 | -0.00 | -0.09 | -0.24 | -0.01 | -0.36 | 0.05 | 0.16 | 0.15 | 0.11 | 0.17 | -0.21 | 0.21 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.23 | -0.31% | 0.36% | 2.9% |
| 2 | -0.29 | 0.14 | -0.37% | 0.30% | 2.4% |
| 5 | -0.33 | 0.08 | -0.42% | 0.28% | 2.2% |
| 10 | -0.35 | 0.05 | -0.45% | 0.27% | 2.1% |
| 20 | -0.30 | 0.09 | -0.38% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.09 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.11 | -0.12 | -0.10 | -0.10 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -0.45 | -0.93 |
| 2013 | 0.07 | 0.90 | 0.37 |
| 2014 | -0.14 | -0.36 | -0.89 |
| 2015 | -0.10 | 0.68 | 0.26 |
| 2016 | 0.51 | 2.13 | 1.70 |
| 2017 | -0.24 | -1.19 | -1.80 |
| 2018 | -0.09 | 0.10 | -0.41 |
| 2019 | -0.29 | -0.45 | -0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.02 | -0.01 |
