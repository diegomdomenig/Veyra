# dx_buyback_announce_cond

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=120, rank].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0065 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.27 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | -0.08% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.07 | 0.01 | -0.05 | 0.01 | -0.25 | -0.00 | -0.12 | 0.03 | 0.02 | 0.16 | 0.15 | 0.17 | -0.08 | 0.10 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.24 | -1.46% | 0.60% | 4.8% |
| 2 | -0.58 | -0.30 | -1.48% | 0.46% | 3.7% |
| 5 | -0.57 | -0.30 | -1.43% | 0.41% | 3.3% |
| 10 | -0.54 | -0.29 | -1.33% | 0.37% | 3.0% |
| 20 | -0.52 | -0.27 | -1.23% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.19 | -0.19 | -0.21 | -0.22 | -0.18 | -0.18 | -0.20 | -0.21 | -0.20 | -0.20 | -0.22 | -0.25 | -0.31 | -0.31 | -0.32 | -0.34 | -0.41 | -0.43 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | 0.32 | 0.06 |
| 2013 | -0.62 | 0.89 | 0.60 |
| 2014 | 0.04 | -0.08 | -0.32 |
| 2015 | -0.69 | -1.22 | -1.46 |
| 2016 | -0.11 | -0.51 | -0.74 |
| 2017 | -0.50 | -0.52 | -0.78 |
| 2018 | 0.28 | -1.73 | -1.97 |
| 2019 | 0.47 | 0.97 | 0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.14 | -0.51 |
