# dx_buyback_announce_cond__h240_z

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=240, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | -0.39 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -1.10% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.09 | -0.00 | -0.00 | -0.02 | -0.35 | -0.02 | -0.20 | 0.05 | 0.04 | 0.18 | 0.24 | 0.20 | -0.10 | 0.19 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.36 | -1.59% | 0.45% | 3.5% |
| 2 | -0.64 | -0.39 | -1.59% | 0.36% | 2.9% |
| 5 | -0.63 | -0.39 | -1.56% | 0.33% | 2.7% |
| 10 | -0.64 | -0.41 | -1.57% | 0.32% | 2.5% |
| 20 | -0.65 | -0.43 | -1.60% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.12 | 0.14 | 0.15 | 0.17 | 0.17 | 0.15 | 0.13 | 0.17 | 0.17 | 0.17 | 0.16 | 0.17 | 0.19 | 0.20 | 0.19 | 0.18 | 0.18 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 0.07 | -0.16 |
| 2013 | -0.87 | 0.17 | -0.10 |
| 2014 | -0.41 | -0.01 | -0.27 |
| 2015 | 0.80 | -0.62 | -0.82 |
| 2016 | 0.07 | 0.58 | 0.37 |
| 2017 | 0.38 | -1.92 | -2.16 |
| 2018 | -0.34 | -1.89 | -2.14 |
| 2019 | 1.02 | 0.52 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.17 | -0.01 |
