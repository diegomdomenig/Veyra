# r2_ow23_forced_vs_chosen_selling__mf_cdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, chosen sales only of names with quarter sector-relative return < 0.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 24% / -19% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.57 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.62 | 0.57 |
| residual Sharpe after momentum and reversal | 0.50 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.56 |
| rank IC x 100 | 0.20 | 0.22 |
| IC t-stat | 2.04 | 2.45 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.83 |
| Sharpe, gross, best-net half-life | 0.58 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.27 |
| best-net half-life | 20 | 60 |
| style R² | 0.19 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.50** | 0.16 | 0.02 | 0.12 |
| unsmoothed (h0) | 0.62 | 0.50 | 0.16 | 0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.03 | -0.04 | 0.06 | -0.02 | 0.40 | -0.05 | 0.12 | 0.09 | -0.12 | -0.12 | -0.08 | -0.09 | 0.07 | 0.19 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.62 | 0.17% | 0.89% | 7.1% |
| 2 | 0.12 | 0.56 | 0.26% | 0.66% | 5.2% |
| 5 | 0.14 | 0.54 | 0.28% | 0.57% | 4.5% |
| 10 | 0.17 | 0.55 | 0.34% | 0.50% | 4.0% |
| 20 | 0.21 | 0.58 | 0.40% | 0.44% | 3.5% |
| 40 | 0.20 | 0.55 | 0.35% | 0.37% | 3.0% |
| 60 | 0.19 | 0.54 | 0.33% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.14 | 0.12 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.19 | 0.20 | 0.21 | 0.22 | 0.20 | 0.21 | 0.18 | 0.20 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.77 | 0.11 | 0.77 | 0.11 | 1.22 | 0.76 |
| 2013 | 0.24 | 0.33 | -0.37 | 0.33 | -0.37 | 0.56 | 0.11 |
| 2014 | 0.32 | 1.77 | 1.11 | 1.77 | 1.11 | 1.19 | 0.73 |
| 2015 | -0.23 | 0.69 | 0.15 | 0.69 | 0.15 | 1.28 | 0.93 |
| 2016 | 0.42 | -0.18 | -0.79 | -0.18 | -0.79 | -1.30 | -1.69 |
| 2017 | 0.44 | 1.21 | 0.66 | 1.21 | 0.66 | 1.18 | 0.76 |
| 2018 | 0.11 | 0.63 | 0.10 | 0.63 | 0.10 | -0.03 | -0.36 |
| 2019 | 0.14 | 1.14 | 0.60 | 1.14 | 0.60 | 0.68 | 0.31 |
| 2020 | 0.68 | -1.16 | -1.61 | -1.16 | -1.61 | -0.53 | -0.86 |
| 2021 | -0.26 | 1.60 | 1.18 | 1.60 | 1.18 | 1.90 | 1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 58% of the gross P&L (24% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.25% against 1.31%).
- Against the market: long side 0.33% a year (Sharpe 0.20), short side 0.98% (Sharpe 0.61; positive = its names lagged the market); long share 25%. Raw: long 8.19%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.51% | 0.36 | 0.33 |
| mid | 38% | 0.50% | 0.34 | 0.35 |
| high | 23% | 0.30% | 0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.096% | -7.3% | 1913 |
| ITCI@2014-01-31 | ITCI | 0.086% | 6.5% | 1595 |
| AIMT@2015-08-06 |  | -0.076% | -5.8% | 945 |
| PRLB@2012-02-24 | PRLB | 0.065% | 5.0% | 2226 |
| LXU@2004-01-02 | LXU | 0.063% | 4.8% | 1592 |
| HOME@2016-08-04 |  | -0.059% | -4.5% | 670 |
| CCXI@2012-02-08 | CCXI | -0.058% | -4.4% | 483 |
| AM@2014-11-05 | AM | -0.057% | -4.3% | 589 |
| ABX@2004-01-02 | GOLD | -0.056% | -4.3% | 2517 |
| QLYS@2012-09-28 | QLYS | -0.055% | -4.2% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00456 | 193.5% | 0.8820% | 6.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00459 | 171.6% | -0.7877% | -6.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00356 | 145.0% | 0.5163% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00206 | 230.9% | 0.4764% | 3.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00432 | 96.0% | -0.4145% | -3.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00389 | 92.5% | 0.3601% | 2.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00518 | -61.8% | 0.3200% | 2.4% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00457 | 65.0% | -0.2970% | -2.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00420 | -69.6% | -0.2924% | -2.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00401 | -72.0% | 0.2886% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.22 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **26,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
