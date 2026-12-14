# dx_short_term_inst_flow

Net buying by high-turnover 13F filers (top tercile of trailing 4-quarter turnover, active), summed over the last 2 quarter change(s), over market cap [n=2, rank].

Family D, catalogue idea O8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | -0.14% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | 0.13 | -0.05 | 0.01 | 0.09 | 0.18 | -0.03 | 0.02 | 0.10 | -0.06 | -0.03 | -0.10 | -0.02 | 0.03 | 0.10 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.10 | -0.52% | 0.40% | 3.2% |
| 2 | -0.27 | 0.23 | -0.35% | 0.41% | 3.2% |
| 5 | -0.20 | 0.27 | -0.27% | 0.38% | 3.0% |
| 10 | -0.18 | 0.28 | -0.24% | 0.36% | 2.9% |
| 20 | -0.13 | 0.30 | -0.18% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.01 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.05 | 0.05 | 0.02 | 0.01 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.16 | 0.25 | -0.18 |
| 2013 | -0.55 | -1.80 | -2.31 |
| 2014 | 0.10 | -0.15 | -0.57 |
| 2015 | 0.23 | 0.39 | -0.05 |
| 2016 | -0.15 | 0.08 | -0.30 |
| 2017 | -0.12 | -0.47 | -0.93 |
| 2018 | -0.12 | 1.17 | 0.73 |
| 2019 | 0.31 | 2.31 | 1.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.07 | 0.01 |
