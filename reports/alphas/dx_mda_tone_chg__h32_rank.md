# dx_mda_tone_chg__h32_rank

MD&A tone change: change of LM tone in the 10-K Item 7 / 10-Q MD&A against the previous one, z-scored against the firm's previous 8 changes; held h sessions [h=32, rank].

Family D, catalogue idea TX4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.39% / -0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.02 | 0.02 | 0.02 | 0.03 | 0.26 | 0.01 | 0.03 | 0.02 | -0.11 | -0.05 | -0.09 | -0.04 | 0.02 | 0.08 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.68 | -1.50% | 2.58% | 20.4% |
| 2 | -0.59 | 0.10 | -0.69% | 0.56% | 4.4% |
| 5 | -0.56 | 0.08 | -0.65% | 0.50% | 3.9% |
| 10 | -0.55 | 0.04 | -0.65% | 0.46% | 3.6% |
| 20 | -0.58 | -0.05 | -0.73% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.23 | 0.15 | 0.12 | 0.13 | 0.17 | 0.16 | 0.25 | 0.19 | 0.27 | 0.28 | 0.28 | 0.25 | 0.30 | 0.24 | 0.23 | 0.15 | 0.18 | 0.11 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 0.15 | -0.44 |
| 2013 | 0.24 | -0.29 | -0.93 |
| 2014 | 0.10 | -0.38 | -1.07 |
| 2015 | 0.87 | 1.17 | 0.62 |
| 2016 | -0.55 | -0.27 | -0.84 |
| 2017 | 0.82 | -0.29 | -0.88 |
| 2018 | -0.04 | 0.31 | -0.23 |
| 2019 | 0.45 | -0.25 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.19 | 0.32 |
