# dx_buyback_announce_cond__h240_z

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=240, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0091 / -2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.85 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year | -1.02% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.08 | -0.01 | -0.00 | -0.02 | -0.36 | -0.01 | -0.20 | 0.04 | 0.06 | 0.17 | 0.24 | 0.20 | -0.09 | 0.19 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.29 | -1.50% | 0.46% | 3.7% |
| 2 | -0.56 | -0.33 | -1.53% | 0.38% | 3.0% |
| 5 | -0.56 | -0.34 | -1.53% | 0.35% | 2.7% |
| 10 | -0.58 | -0.36 | -1.58% | 0.33% | 2.6% |
| 20 | -0.60 | -0.40 | -1.63% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.19 | 0.21 | 0.22 | 0.24 | 0.24 | 0.22 | 0.20 | 0.23 | 0.24 | 0.24 | 0.23 | 0.23 | 0.25 | 0.27 | 0.25 | 0.24 | 0.25 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 0.28 | 0.02 |
| 2013 | -0.87 | 0.04 | -0.26 |
| 2014 | -0.37 | 0.14 | -0.13 |
| 2015 | 0.93 | -0.26 | -0.47 |
| 2016 | 0.04 | 0.90 | 0.66 |
| 2017 | 0.48 | -2.17 | -2.43 |
| 2018 | -0.28 | -1.59 | -1.87 |
| 2019 | 1.17 | 0.33 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.23 | 0.08 |
