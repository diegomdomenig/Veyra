# dx_guidance_stop__h60_z

Guidance stop: minus 1 for h sessions after an earnings release (8-K EX-99) without a numeric outlook after 4 straight releases with one (regex: outlook/guidance word plus an expectation verb followed by a numeric range) [h=60, z].

Family D, catalogue idea TX10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.14 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.73 |
| Sharpe, gross, best half-life | -0.27 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.12% / -0.84% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | 0.06 | -0.00 | -0.03 | -0.01 | 0.08 | 0.01 | 0.08 | -0.02 | 0.00 | -0.01 | -0.05 | -0.08 | 0.01 | 0.02 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | -0.73 | -3.26% | 0.98% | 7.8% |
| 2 | -1.01 | -0.66 | -2.80% | 0.70% | 5.6% |
| 5 | -0.90 | -0.59 | -2.50% | 0.60% | 4.7% |
| 10 | -0.75 | -0.46 | -2.02% | 0.53% | 4.2% |
| 20 | -0.56 | -0.27 | -1.37% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.17 | -0.16 | -0.15 | -0.10 | -0.12 | -0.14 | -0.16 | -0.15 | -0.08 | -0.09 | -0.11 | -0.07 | -0.06 | -0.08 | -0.06 | 0.01 | 0.03 | 0.03 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.77 | 0.45 | 0.16 |
| 2013 | 0.02 | -1.46 | -1.77 |
| 2014 | -0.11 | -0.80 | -1.10 |
| 2015 | 0.98 | 1.32 | 1.03 |
| 2016 | -0.21 | -0.89 | -1.20 |
| 2017 | -0.98 | 0.69 | 0.38 |
| 2018 | 0.07 | -0.66 | -0.96 |
| 2019 | 0.23 | -0.81 | -1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.03 | -0.40 |
