# dx_short_exdiv_cover__k3_rank

Declared dividends: yield x rank of persistent short volume (S1), long the 3 sessions before the ex-date, short the 3 after (used from the session after the declaration) [k=3, rank].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-2.83** |
| Sharpe, net, traded one session later | -2.57 |
| Sharpe, net of the cost model ($100M) | -4.20 |
| annual return, net of 5 bps | -4.19% |
| daily turnover | 31.1% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year | 0.04% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.04 | -0.01 | 0.05 | 0.07 | 0.13 | 0.00 | 0.10 | 0.03 | -0.12 | -0.08 | -0.04 | -0.09 | 0.01 | 0.04 | -2.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.64 | -0.44 | -11.20% | 10.08% | 80.0% |
| 2 | -4.92 | -0.43 | -7.75% | 6.82% | 54.1% |
| 5 | -4.03 | -0.22 | -5.79% | 5.23% | 41.5% |
| 10 | -3.36 | -0.04 | -4.74% | 4.43% | 35.2% |
| 20 | -2.83 | -0.01 | -4.19% | 3.92% | 31.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.03 | -0.19 | -0.09 | 0.20 | 0.20 | 0.08 | -0.08 | -0.01 | 0.35 | 0.29 | 0.17 | 0.19 | 0.01 | 0.02 | 0.14 | 0.07 | 0.21 | 0.18 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.91 | -0.68 | -2.09 |
| 2013 | 0.46 | 0.97 | -1.40 |
| 2014 | -0.07 | -1.38 | -4.86 |
| 2015 | 0.45 | -0.48 | -2.99 |
| 2016 | -0.71 | -1.30 | -4.07 |
| 2017 | 0.00 | 1.06 | -2.63 |
| 2018 | 0.32 | 0.23 | -3.24 |
| 2019 | -0.09 | 1.33 | -1.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.14 | 0.15 |
