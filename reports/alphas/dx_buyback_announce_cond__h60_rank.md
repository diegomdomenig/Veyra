# dx_buyback_announce_cond__h60_rank

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=60, rank].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | -0.03% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | -0.12 | 0.01 | -0.03 | -0.01 | -0.22 | -0.01 | -0.11 | 0.07 | 0.04 | 0.09 | 0.15 | 0.11 | -0.09 | 0.08 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.14 | -0.80% | 1.00% | 8.0% |
| 2 | -0.22 | 0.08 | -0.73% | 0.73% | 5.8% |
| 5 | -0.27 | -0.00 | -0.88% | 0.61% | 4.8% |
| 10 | -0.37 | -0.11 | -1.12% | 0.53% | 4.2% |
| 20 | -0.46 | -0.21 | -1.26% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.02 | -0.04 | -0.03 | 0.02 | 0.02 | -0.02 | -0.05 | -0.11 | -0.16 | -0.18 | -0.17 | -0.20 | -0.18 | -0.24 | -0.22 | -0.27 | -0.28 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 1.32 | 1.02 |
| 2013 | 0.10 | -0.29 | -0.59 |
| 2014 | 0.14 | -1.09 | -1.44 |
| 2015 | -0.42 | -0.49 | -0.75 |
| 2016 | -0.37 | 0.59 | 0.26 |
| 2017 | -0.12 | -0.44 | -0.75 |
| 2018 | 0.22 | -1.01 | -1.35 |
| 2019 | -0.45 | 1.44 | 1.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.12 | -0.18 |
