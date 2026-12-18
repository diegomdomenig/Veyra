# r2_ow23_forced_vs_chosen_selling__mf_h21_cdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, chosen sales only of quarter losers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 29% / -11% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.70 |
| residual Sharpe after momentum and reversal | 0.59 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.72 |
| rank IC x 100 | -0.16 | -0.13 |
| IC t-stat | -1.00 | -1.01 |
| P&L t-stat, gross, unsmoothed | 1.89 | 2.18 |
| Sharpe, gross, best-net half-life | 0.57 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.59** | 0.12 | -0.03 | 0.07 |
| unsmoothed (h0) | 0.62 | 0.59 | 0.12 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.07 | 0.02 | -0.01 | 0.03 | 0.02 | 0.54 | -0.04 | 0.25 | 0.09 | -0.22 | -0.21 | -0.15 | -0.16 | 0.16 | 0.33 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.62 | -1.16% | 2.30% | 18.3% |
| 2 | -0.29 | 0.54 | -0.63% | 1.59% | 12.6% |
| 5 | -0.12 | 0.59 | -0.27% | 1.35% | 10.7% |
| 10 | -0.06 | 0.48 | -0.13% | 0.86% | 6.8% |
| 20 | 0.12 | 0.55 | 0.22% | 0.56% | 4.4% |
| 40 | 0.17 | 0.56 | 0.30% | 0.43% | 3.5% |
| 60 | 0.21 | 0.57 | 0.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.11 | -0.13 | -0.06 | -0.01 | -0.02 | 0.06 | -0.06 | -0.13 | -0.01 | -0.09 | -0.13 | -0.04 | -0.06 | -0.04 | 0.00 | -0.02 | -0.01 | -0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.80 | -2.19 | -0.80 | -2.19 | 1.05 | 0.57 |
| 2013 | 0.04 | -0.29 | -1.80 | -0.29 | -1.80 | -0.07 | -0.53 |
| 2014 | -0.25 | 0.99 | -0.35 | 0.99 | -0.35 | 0.78 | 0.32 |
| 2015 | 0.06 | 0.31 | -0.85 | 0.31 | -0.85 | 1.56 | 1.22 |
| 2016 | -0.39 | 0.99 | -0.30 | 0.99 | -0.30 | -1.02 | -1.36 |
| 2017 | 0.32 | 0.95 | -0.50 | 0.95 | -0.50 | 0.68 | 0.21 |
| 2018 | 0.06 | 1.66 | 0.47 | 1.66 | 0.47 | 0.46 | 0.11 |
| 2019 | -0.15 | 0.44 | -0.76 | 0.44 | -0.76 | 0.51 | 0.16 |
| 2020 | -0.84 | 0.43 | -0.33 | 0.43 | -0.33 | -0.04 | -0.37 |
| 2021 | -0.61 | 1.36 | 0.31 | 1.36 | 0.31 | 1.90 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 46% of the gross P&L (29% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.28% against 1.33%).
- Against the market: long side 0.55% a year (Sharpe 0.33), short side 0.77% (Sharpe 0.41; positive = its names lagged the market); long share 42%. Raw: long 6.01%, short -4.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.29% | -0.22 | 0.22 |
| mid | 117% | 1.55% | 0.99 | 0.24 |
| high | 5% | 0.07% | 0.05 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.076% | -5.7% | 700 |
| ILMN@2004-01-02 | ILMN | -0.072% | -5.4% | 1840 |
| UPWK@2018-10-03 | UPWK | 0.070% | 5.3% | 433 |
| TDCw@2007-09-12 | TDC | -0.064% | -4.9% | 1840 |
| CPA@2005-12-15 | CPA | -0.064% | -4.8% | 1840 |
| RIG@2004-01-02 | RIG | 0.062% | 4.6% | 1411 |
| WTW@2004-01-02 | WW | 0.059% | 4.5% | 1767 |
| NCLH@2013-01-18 | NCLH | -0.057% | -4.3% | 1496 |
| CLVS@2011-11-16 | CLVS | -0.056% | -4.2% | 1404 |
| NOI@2004-01-02 | NOV | 0.055% | 4.1% | 1840 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00485 | 171.6% | -0.8326% | -6.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01535 | 46.3% | -0.7115% | -5.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00396 | 145.0% | 0.5738% | 4.3% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.01173 | 43.6% | 0.5109% | 3.9% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00820 | -59.5% | 0.4879% | 3.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00836 | 52.9% | -0.4424% | -3.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00432 | 92.5% | 0.3997% | 3.0% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00692 | -55.8% | 0.3856% | 2.9% |  |
| 2018-02-01 | EGOV@2004-01-02 | EGOV | -0.01936 | -19.9% | 0.3848% | 2.9% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01001 | -36.9% | 0.3696% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.17 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **27,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
