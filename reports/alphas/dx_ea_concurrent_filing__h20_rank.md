# dx_ea_concurrent_filing__h20_rank

Consensus EPS surprise (as EA1) x 1.5 when the 10-Q/10-K was known the same session as the release or the one before (concurrent filing), linear decay over h sessions [h=20, rank].

Family D, catalogue idea EA10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year | 0.19% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | 0.02 | 0.01 | 0.08 | 0.01 | 0.14 | 0.04 | 0.06 | 0.01 | -0.09 | -0.05 | -0.04 | -0.04 | 0.04 | 0.04 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.23 | -2.25% | 2.64% | 20.9% |
| 2 | -0.41 | 0.34 | -1.12% | 1.80% | 14.3% |
| 5 | -0.22 | 0.39 | -0.58% | 1.35% | 10.7% |
| 10 | -0.12 | 0.41 | -0.28% | 0.97% | 7.7% |
| 20 | -0.18 | 0.31 | -0.35% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.17 | -0.11 | -0.00 | 0.05 | -0.07 | -0.05 | -0.13 | -0.10 | -0.10 | -0.13 | -0.21 | -0.25 | -0.28 | -0.25 | -0.27 | -0.20 | -0.22 | -0.31 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.84 | 1.19 | 0.96 |
| 2013 | 0.35 | 0.96 | -0.12 |
| 2014 | 0.22 | 0.32 | -0.66 |
| 2015 | 0.05 | 1.42 | 0.67 |
| 2016 | -0.30 | -1.65 | -2.52 |
| 2017 | -0.61 | 0.43 | -0.57 |
| 2018 | -0.12 | 1.13 | 0.26 |
| 2019 | -0.15 | -1.66 | -2.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.12 | -0.10 |
