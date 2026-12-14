# dx_segment_mix_shift__h252_rank

Segment mix shift (a): change in the revenue share of the prior year's highest-margin business segment, both years from the same 10-K, held h sessions after it [h=252, rank].

Family D, catalogue idea SG4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.58 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.37% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 18% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.01 | -0.03 | 0.07 | -0.05 | -0.00 | 0.04 | 0.04 | 0.04 | 0.01 | -0.02 | 0.03 | -0.05 | 0.02 | 0.02 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.58 | -2.16% | 0.42% | 3.3% |
| 2 | -0.19 | 0.09 | -0.36% | 0.28% | 2.2% |
| 5 | -0.16 | 0.10 | -0.32% | 0.27% | 2.1% |
| 10 | -0.14 | 0.12 | -0.28% | 0.26% | 2.1% |
| 20 | -0.13 | 0.13 | -0.25% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.21 | -0.21 | -0.18 | -0.20 | -0.22 | -0.21 | -0.21 | -0.21 | -0.21 | -0.18 | -0.15 | -0.14 | -0.14 | -0.15 | -0.14 | -0.13 | -0.14 | -0.16 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -1.45 | -1.70 |
| 2013 | 0.08 | 0.01 | -0.27 |
| 2014 | 0.43 | 0.83 | 0.57 |
| 2015 | -0.24 | -0.41 | -0.67 |
| 2016 | -0.18 | -0.18 | -0.42 |
| 2017 | -0.54 | 1.39 | 1.11 |
| 2018 | -0.34 | 1.77 | 1.50 |
| 2019 | -0.93 | -0.12 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.10 | -0.04 |
