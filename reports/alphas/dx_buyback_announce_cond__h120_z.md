# dx_buyback_announce_cond__h120_z

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=120, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.31 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | -0.32% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.06 | 0.01 | -0.04 | 0.01 | -0.26 | -0.01 | -0.11 | 0.02 | 0.02 | 0.15 | 0.17 | 0.16 | -0.07 | 0.11 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.28 | -1.69% | 0.66% | 5.2% |
| 2 | -0.57 | -0.31 | -1.63% | 0.49% | 3.9% |
| 5 | -0.54 | -0.30 | -1.54% | 0.43% | 3.4% |
| 10 | -0.54 | -0.31 | -1.50% | 0.39% | 3.1% |
| 20 | -0.56 | -0.34 | -1.52% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.08 | -0.08 | -0.10 | -0.06 | -0.05 | -0.09 | -0.09 | -0.07 | -0.05 | -0.05 | -0.10 | -0.15 | -0.16 | -0.16 | -0.17 | -0.21 | -0.25 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 0.25 | 0.02 |
| 2013 | -0.54 | 0.84 | 0.57 |
| 2014 | 0.07 | -0.43 | -0.66 |
| 2015 | -0.17 | -1.19 | -1.40 |
| 2016 | -0.08 | -0.52 | -0.73 |
| 2017 | -0.70 | -0.27 | -0.53 |
| 2018 | -0.09 | -2.14 | -2.36 |
| 2019 | 0.77 | 1.41 | 1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.03 | -0.36 |
