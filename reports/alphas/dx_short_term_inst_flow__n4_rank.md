# dx_short_term_inst_flow__n4_rank

Net buying by high-turnover 13F filers (top tercile of trailing 4-quarter turnover, active), summed over the last 4 quarter change(s), over market cap [n=4, rank].

Family D, catalogue idea O8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.18** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | -0.16% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.14 | -0.07 | -0.03 | 0.11 | 0.18 | -0.07 | -0.00 | 0.08 | -0.07 | -0.02 | -0.14 | -0.00 | 0.09 | 0.11 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.26 | -0.24% | 0.35% | 2.8% |
| 2 | -0.20 | 0.24 | -0.27% | 0.34% | 2.7% |
| 5 | -0.21 | 0.21 | -0.29% | 0.33% | 2.6% |
| 10 | -0.24 | 0.17 | -0.33% | 0.31% | 2.4% |
| 20 | -0.28 | 0.12 | -0.38% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.00 | -0.00 | -0.00 | -0.00 | 0.01 | 0.01 | 0.02 | 0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.01 | 0.01 | 0.02 | 0.00 | -0.01 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 0.94 | 0.48 |
| 2013 | -0.36 | -0.40 | -0.88 |
| 2014 | -0.22 | -0.67 | -1.10 |
| 2015 | 0.28 | -0.11 | -0.56 |
| 2016 | 0.04 | 0.20 | -0.22 |
| 2017 | -0.13 | 1.25 | 0.72 |
| 2018 | -0.33 | -0.88 | -1.36 |
| 2019 | 0.32 | 1.68 | 1.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.08 | 0.04 |
