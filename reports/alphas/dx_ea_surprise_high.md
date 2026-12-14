# dx_ea_surprise_high

EA1 consensus EPS surprise at the release with beats scaled by 0.5 + q, q = percentile of nearness to the 52-week high at the prior close (misses unchanged); linear decay over h sessions (catalogue section 4, interaction 8) [h=40, rank].

Family D, catalogue idea EA1x4.8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year | 0.64% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.02 | 0.01 | 0.07 | 0.00 | 0.13 | 0.04 | 0.04 | 0.02 | -0.08 | -0.04 | -0.05 | -0.04 | 0.02 | 0.04 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.63 | -0.34% | 1.66% | 13.2% |
| 2 | -0.12 | 0.50 | -0.27% | 1.17% | 9.3% |
| 5 | -0.14 | 0.41 | -0.30% | 0.92% | 7.3% |
| 10 | -0.26 | 0.25 | -0.48% | 0.70% | 5.6% |
| 20 | -0.34 | 0.10 | -0.60% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.18 | -0.16 | -0.11 | -0.09 | -0.11 | -0.09 | -0.11 | -0.10 | -0.03 | 0.05 | 0.04 | 0.05 | 0.05 | 0.08 | 0.06 | 0.10 | 0.15 | 0.06 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.26 | 1.09 | 0.83 |
| 2013 | 0.44 | 2.02 | 0.67 |
| 2014 | 0.24 | 0.19 | -0.98 |
| 2015 | 0.60 | 1.70 | 0.78 |
| 2016 | -0.29 | -1.32 | -2.33 |
| 2017 | -0.17 | 0.52 | -0.66 |
| 2018 | -0.25 | 1.12 | 0.07 |
| 2019 | -0.42 | -1.38 | -2.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.14 | 0.07 |
