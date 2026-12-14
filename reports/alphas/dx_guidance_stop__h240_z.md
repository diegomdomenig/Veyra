# dx_guidance_stop__h240_z

Guidance stop: minus 1 for h sessions after an earnings release (8-K EX-99) without a numeric outlook after 4 straight releases with one (regex: outlook/guidance word plus an expectation verb followed by a numeric range) [h=240, z].

Family D, catalogue idea TX10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | -0.23% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.06 | -0.03 | 0.01 | -0.04 | 0.11 | 0.03 | 0.12 | -0.01 | 0.03 | -0.04 | -0.09 | -0.16 | 0.01 | 0.06 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.36 | -1.18% | 0.38% | 3.0% |
| 2 | -0.69 | -0.32 | -1.07% | 0.32% | 2.6% |
| 5 | -0.62 | -0.26 | -0.95% | 0.30% | 2.4% |
| 10 | -0.51 | -0.16 | -0.78% | 0.29% | 2.3% |
| 20 | -0.38 | -0.04 | -0.58% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.07 | -0.09 | -0.08 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.07 | -0.10 | -0.10 | -0.09 | -0.07 | -0.06 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | 2.06 | 1.72 |
| 2013 | 0.36 | -2.16 | -2.54 |
| 2014 | 0.29 | -0.75 | -1.13 |
| 2015 | -0.11 | 0.84 | 0.52 |
| 2016 | -0.51 | -0.53 | -0.87 |
| 2017 | -0.67 | 0.62 | 0.26 |
| 2018 | 0.04 | -0.79 | -1.12 |
| 2019 | -0.10 | 0.09 | -0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.02 | -0.27 |
