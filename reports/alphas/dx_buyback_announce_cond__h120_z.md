# dx_buyback_announce_cond__h120_z

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=120, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0100 / -2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year | -0.20% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | -0.06 | 0.01 | -0.04 | -0.01 | -0.25 | -0.01 | -0.12 | 0.05 | 0.03 | 0.12 | 0.18 | 0.16 | -0.07 | 0.10 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.09 | -1.21% | 0.66% | 5.3% |
| 2 | -0.37 | -0.14 | -1.21% | 0.50% | 4.0% |
| 5 | -0.39 | -0.18 | -1.26% | 0.45% | 3.5% |
| 10 | -0.44 | -0.23 | -1.39% | 0.41% | 3.2% |
| 20 | -0.53 | -0.33 | -1.61% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.12 | 0.13 | 0.12 | 0.15 | 0.18 | 0.13 | 0.11 | 0.12 | 0.14 | 0.14 | 0.12 | 0.06 | 0.07 | 0.08 | 0.07 | 0.01 | -0.04 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.83 | 0.61 |
| 2013 | -0.11 | 0.25 | -0.01 |
| 2014 | -0.04 | -0.59 | -0.82 |
| 2015 | -0.31 | -0.57 | -0.79 |
| 2016 | -0.05 | -0.31 | -0.55 |
| 2017 | -0.12 | -0.26 | -0.50 |
| 2018 | -0.10 | -1.76 | -1.99 |
| 2019 | 1.13 | 1.30 | 1.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.20 | -0.17 |
