# r2_ow23_forced_vs_chosen_selling__mf_h42_cdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 42 sessions, chosen sales only of quarter losers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 27% / 0% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.70 |
| residual Sharpe after momentum and reversal | 0.63 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.73 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.36 | 0.47 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.16 |
| Sharpe, gross, best-net half-life | 0.61 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.63** | 0.16 | -0.00 | 0.10 |
| unsmoothed (h0) | 0.72 | 0.63 | 0.16 | -0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.05 | -0.00 | -0.03 | 0.04 | 0.00 | 0.49 | -0.04 | 0.20 | 0.09 | -0.18 | -0.18 | -0.13 | -0.13 | 0.13 | 0.28 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.72 | -0.70% | 2.09% | 16.6% |
| 2 | -0.04 | 0.65 | -0.09% | 1.29% | 10.2% |
| 5 | 0.03 | 0.58 | 0.06% | 0.92% | 7.3% |
| 10 | 0.11 | 0.58 | 0.22% | 0.68% | 5.4% |
| 20 | 0.22 | 0.62 | 0.40% | 0.52% | 4.1% |
| 40 | 0.24 | 0.62 | 0.43% | 0.42% | 3.3% |
| 60 | 0.25 | 0.61 | 0.43% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.04 | 0.03 | 0.03 | 0.07 | 0.14 | 0.12 | 0.07 | 0.06 | 0.08 | 0.02 | 0.07 | 0.16 | 0.17 | 0.11 | 0.05 | 0.10 | 0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.29 | -1.60 | -0.29 | -1.60 | 1.32 | 0.86 |
| 2013 | 0.46 | 0.27 | -1.09 | 0.27 | -1.09 | 0.15 | -0.30 |
| 2014 | 0.18 | 0.90 | -0.15 | 0.90 | -0.15 | 1.22 | 0.78 |
| 2015 | 0.24 | 0.67 | -0.41 | 0.67 | -0.41 | 1.57 | 1.25 |
| 2016 | 0.20 | 0.97 | -0.22 | 0.97 | -0.22 | -1.06 | -1.41 |
| 2017 | 0.20 | 1.45 | 0.26 | 1.45 | 0.26 | 0.60 | 0.16 |
| 2018 | -0.12 | 0.73 | -0.33 | 0.73 | -0.33 | 0.33 | -0.00 |
| 2019 | -0.08 | 1.01 | -0.02 | 1.01 | -0.02 | 0.54 | 0.19 |
| 2020 | -0.18 | 0.46 | -0.21 | 0.46 | -0.21 | -0.33 | -0.68 |
| 2021 | -0.54 | 1.10 | 0.24 | 1.10 | 0.24 | 1.96 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 73% of the gross P&L (27% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.58% against 1.64%).
- Against the market: long side 0.30% a year (Sharpe 0.17), short side 1.34% (Sharpe 0.73; positive = its names lagged the market); long share 18%. Raw: long 8.22%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.07 | 0.32 |
| mid | 78% | 1.29% | 0.79 | 0.34 |
| high | 15% | 0.25% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.102% | 6.2% | 1593 |
| ILMN@2004-01-02 | ILMN | -0.080% | -4.9% | 2512 |
| AIMT@2015-08-06 |  | -0.076% | -4.6% | 945 |
| UPWK@2018-10-03 | UPWK | 0.073% | 4.5% | 568 |
| CCXI@2012-02-08 | CCXI | -0.065% | -4.0% | 483 |
| TDCw@2007-09-12 | TDC | -0.061% | -3.7% | 2512 |
| HOME@2016-08-04 |  | -0.060% | -3.7% | 670 |
| PRLB@2012-02-24 | PRLB | 0.057% | 3.5% | 2223 |
| EHTH@2006-10-13 | EHTH | 0.057% | 3.5% | 1821 |
| ESPR@2013-06-26 | ESPR | 0.057% | 3.4% | 1759 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00463 | 193.5% | 0.8965% | 5.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00459 | 171.6% | -0.7877% | -4.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01535 | 46.3% | -0.7115% | -4.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00356 | 145.0% | 0.5163% | 3.2% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.01173 | 43.6% | 0.5109% | 3.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00513 | 96.0% | -0.4921% | -3.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00820 | -59.5% | 0.4879% | 3.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00719 | 65.4% | -0.4702% | -2.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00836 | 52.9% | -0.4424% | -2.7% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00692 | -55.8% | 0.3856% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **27,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
