# dx_buyback_announce_cond__h240_rank

Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a new/larger programme): headline amount / market cap (3% if none) x rank of minus the 126-session return x rank of 63-session residual volatility, zero when insiders were net open-market sellers over the last 63 sessions; held h sessions [h=240, rank].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | -0.20 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | -0.24% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | -0.10 | 0.01 | -0.01 | -0.01 | -0.34 | -0.01 | -0.21 | 0.05 | 0.03 | 0.21 | 0.21 | 0.21 | -0.11 | 0.19 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.21 | -1.06% | 0.39% | 3.1% |
| 2 | -0.52 | -0.23 | -1.03% | 0.32% | 2.6% |
| 5 | -0.50 | -0.22 | -0.99% | 0.30% | 2.4% |
| 10 | -0.48 | -0.21 | -0.95% | 0.28% | 2.3% |
| 20 | -0.47 | -0.20 | -0.91% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.15 | -0.12 | -0.12 | -0.11 | -0.12 | -0.14 | -0.15 | -0.12 | -0.12 | -0.14 | -0.15 | -0.15 | -0.14 | -0.13 | -0.14 | -0.16 | -0.14 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.75 | 0.17 | -0.10 |
| 2013 | -1.11 | 0.57 | 0.27 |
| 2014 | -0.37 | 0.23 | -0.07 |
| 2015 | 0.20 | -0.44 | -0.68 |
| 2016 | 0.35 | 0.32 | 0.07 |
| 2017 | -0.30 | -1.53 | -1.79 |
| 2018 | 0.23 | -1.38 | -1.64 |
| 2019 | 0.75 | 0.70 | 0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.08 | -0.37 |
