# dx_llm_buyback_plan__h63_z

Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short suspensions, held h sessions or until the next filing states a plan [h=63, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -1.38 |
| IC t-stat (Newey-West, 10 lags) | -4.16 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.95% / -0.78% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.15 | 0.09 | -0.02 | -0.07 | -0.01 | 0.04 | 0.01 | 0.04 | 0.02 | 0.02 | 0.17 | 0.04 | -0.02 | 0.06 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.21 | -0.69% | 0.79% | 6.2% |
| 2 | -0.35 | 0.14 | -0.58% | 0.56% | 4.4% |
| 5 | -0.33 | 0.11 | -0.54% | 0.47% | 3.8% |
| 10 | -0.30 | 0.11 | -0.49% | 0.42% | 3.3% |
| 20 | -0.26 | 0.12 | -0.42% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.56 | -0.53 | -0.57 | -0.54 | -0.51 | -0.53 | -0.58 | -0.57 | -0.57 | -0.62 | -0.60 | -0.62 | -0.60 | -0.62 | -0.58 | -0.66 | -0.62 | -0.65 | -0.68 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.49 | 0.49 | 0.14 |
| 2013 | -0.78 | -0.84 | -1.27 |
| 2014 | -0.72 | 0.65 | 0.17 |
| 2015 | -1.08 | 0.19 | -0.17 |
| 2016 | 0.18 | -0.60 | -0.95 |
| 2017 | -0.54 | 1.47 | 1.07 |
| 2018 | -0.81 | -0.87 | -1.26 |
| 2019 | -0.22 | 0.46 | 0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.60 | -0.41 |
