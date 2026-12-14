# dx_goodwill_impairment_risk__top17_rank

Impairments waiting to happen: minus pct(goodwill / assets) x pct(-operating ROA) among names in the top `top`% of book-to-price (0 elsewhere) [top=17, rank].

Family D, catalogue idea EV5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **0.27** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | -0.29% / 1.71% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 74% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | 0.07 | -0.03 | 0.08 | 0.12 | 0.55 | 0.03 | 0.43 | 0.00 | -0.22 | -0.67 | -0.22 | -0.39 | 0.21 | 0.75 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.39 | 0.08% | 0.90% | 7.2% |
| 2 | 0.12 | 0.36 | 0.37% | 0.49% | 3.9% |
| 5 | 0.17 | 0.37 | 0.52% | 0.39% | 3.1% |
| 10 | 0.22 | 0.41 | 0.68% | 0.34% | 2.7% |
| 20 | 0.27 | 0.45 | 0.85% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.16 | -0.15 | -0.16 | -0.12 | -0.14 | -0.15 | -0.15 | -0.14 | -0.16 | -0.15 | -0.14 | -0.17 | -0.20 | -0.19 | -0.17 | -0.14 | -0.16 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.53 | -0.23 | -0.43 |
| 2013 | -0.38 | -0.44 | -0.68 |
| 2014 | 0.16 | 1.39 | 1.16 |
| 2015 | -0.12 | 0.94 | 0.79 |
| 2016 | 0.35 | -0.70 | -0.85 |
| 2017 | -0.05 | 1.38 | 1.20 |
| 2018 | -0.35 | 0.81 | 0.60 |
| 2019 | 0.03 | 0.72 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.03 | -0.18 |
