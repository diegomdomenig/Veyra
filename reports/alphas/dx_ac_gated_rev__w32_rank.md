# dx_ac_gated_rev__w32_rank

Conditioner K19: minus today's industry-relative return x the negative part of its W-session first-order autocorrelation [W=32, rank].

Family D, catalogue idea K19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.66 |
| IC t-stat (Newey-West, 10 lags) | 5.77 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.47 |
| Sharpe, gross, best half-life | 1.12 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 28.9% |
| cost-model cost a year | 5.65% |
| long leg / short leg excess return a year | 1.69% / 0.89% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.27 | 0.04 | -0.09 | -0.02 | 0.09 | -0.45 | -0.45 | -0.18 | -0.14 | 0.13 | 0.23 | 0.13 | 0.21 | -0.10 | 0.46 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.23 | 1.47 | -12.91% | 15.30% | 121.4% |
| 2 | -3.32 | 1.77 | -6.87% | 10.28% | 81.6% |
| 5 | -1.69 | 1.75 | -3.58% | 7.03% | 55.8% |
| 10 | -0.89 | 1.56 | -1.94% | 5.08% | 40.4% |
| 20 | -0.56 | 1.12 | -1.30% | 3.64% | 28.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.12 | 0.07 | 0.01 | 0.01 | 0.09 | 0.13 | 0.03 | 0.01 | -0.04 | 0.01 | 0.14 | 0.07 | -0.00 | -0.07 | -0.07 | 0.16 | 0.24 | -0.20 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 2.44 | 0.65 |
| 2013 | 0.64 | 1.41 | -0.91 |
| 2014 | 1.47 | 1.42 | -0.40 |
| 2015 | 1.28 | 0.01 | -1.36 |
| 2016 | 0.60 | 1.44 | -0.11 |
| 2017 | 0.34 | 0.61 | -1.08 |
| 2018 | 0.89 | 0.51 | -1.22 |
| 2019 | 0.61 | 1.51 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.95 | 0.93 |
