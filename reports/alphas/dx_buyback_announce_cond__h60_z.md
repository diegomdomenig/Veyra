# dx_buyback_announce_cond__h60_z

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=60, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0048 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year | 0.66% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | -0.11 | 0.03 | -0.03 | -0.03 | -0.21 | -0.01 | -0.11 | 0.06 | 0.06 | 0.08 | 0.17 | 0.12 | -0.07 | 0.08 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.28 | -0.25% | 1.06% | 8.5% |
| 2 | -0.03 | 0.24 | -0.10% | 0.78% | 6.2% |
| 5 | -0.09 | 0.15 | -0.34% | 0.65% | 5.1% |
| 10 | -0.20 | 0.02 | -0.73% | 0.56% | 4.4% |
| 20 | -0.32 | -0.10 | -1.05% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.13 | 0.23 | 0.21 | 0.16 | 0.21 | 0.26 | 0.17 | 0.12 | 0.10 | 0.10 | 0.09 | 0.06 | 0.02 | 0.07 | 0.05 | 0.06 | 0.01 | 0.01 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.94 | 1.28 | 1.04 |
| 2013 | 0.58 | -0.62 | -0.89 |
| 2014 | 0.13 | -1.15 | -1.47 |
| 2015 | 0.33 | -0.20 | -0.45 |
| 2016 | -0.16 | 1.18 | 0.89 |
| 2017 | 0.13 | 0.28 | -0.03 |
| 2018 | 0.08 | -0.92 | -1.21 |
| 2019 | -0.36 | 1.57 | 1.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.36 | 0.11 |
