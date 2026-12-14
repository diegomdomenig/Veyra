# dx_acq_vs_organic_growth__lag504_rank

Minus acquired growth: change in goodwill + intangibles over `lag` sessions over total assets `lag` sessions ago (the acquisition leg of the asset-growth split) [lag=504, rank].

Family D, catalogue idea EV4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **0.38** |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.96% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.09 | -0.04 | 0.00 | -0.01 | -0.07 | -0.19 | 0.03 | -0.37 | 0.08 | 0.13 | 0.15 | 0.09 | 0.16 | -0.27 | 0.23 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.72 | 0.43% | 0.31% | 2.5% |
| 2 | 0.28 | 0.65 | 0.38% | 0.27% | 2.1% |
| 5 | 0.30 | 0.66 | 0.41% | 0.26% | 2.0% |
| 10 | 0.32 | 0.68 | 0.45% | 0.25% | 2.0% |
| 20 | 0.38 | 0.74 | 0.53% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.11 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.10 | -0.11 | -0.11 | -0.11 | -0.11 | -0.10 | -0.10 | -0.11 | -0.11 | -0.10 | -0.10 | -0.09 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 1.06 | 0.71 |
| 2013 | -0.01 | 1.42 | 1.03 |
| 2014 | -0.14 | 0.38 | -0.01 |
| 2015 | -0.25 | -0.01 | -0.32 |
| 2016 | 0.57 | 2.01 | 1.71 |
| 2017 | -0.39 | 1.05 | 0.66 |
| 2018 | -0.25 | -0.08 | -0.52 |
| 2019 | -0.40 | -0.15 | -0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.00 | -0.11 |
