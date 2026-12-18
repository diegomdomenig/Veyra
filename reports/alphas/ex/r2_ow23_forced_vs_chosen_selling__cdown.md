# r2_ow23_forced_vs_chosen_selling__cdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); chosen sales only of names whose quarter sector-relative return < 0 (not profit-taking).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.19 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.08 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 18% / 179% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.22 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.09 | 0.11 |
| residual Sharpe after momentum and reversal | -0.19 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.17 |
| rank IC x 100 | 0.26 | 0.10 |
| IC t-stat | 3.42 | 1.12 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.37 |
| Sharpe, gross, best-net half-life | 0.08 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.11 | **-0.19** | 0.28 | 0.02 | 0.38 |
| unsmoothed (h0) | 0.09 | -0.17 | 0.27 | -0.00 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.00 | 0.13 | 0.05 | -0.07 | 0.24 | 0.61 | -0.14 | 0.27 | 0.10 | -0.28 | -0.18 | -0.15 | -0.05 | 0.21 | 0.49 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.09 | -0.92% | 0.85% | 6.7% |
| 2 | -0.33 | 0.10 | -0.67% | 0.62% | 4.9% |
| 5 | -0.28 | 0.11 | -0.57% | 0.54% | 4.3% |
| 10 | -0.25 | 0.10 | -0.52% | 0.48% | 3.8% |
| 20 | -0.23 | 0.10 | -0.47% | 0.43% | 3.4% |
| 40 | -0.22 | 0.08 | -0.45% | 0.37% | 3.0% |
| 60 | -0.21 | 0.08 | -0.43% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.25 | 0.27 | 0.27 | 0.28 | 0.27 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.62 | -1.14 | -0.93 | -1.62 | -0.15 | -0.51 |
| 2013 | 0.20 | 0.68 | 0.13 | 0.77 | -0.03 | 0.94 | 0.53 |
| 2014 | 0.28 | -0.32 | -0.80 | -0.15 | -0.82 | -1.23 | -1.59 |
| 2015 | 0.53 | 0.53 | 0.13 | 0.19 | -0.36 | -0.09 | -0.36 |
| 2016 | -0.32 | -1.94 | -2.35 | -1.65 | -2.22 | -1.61 | -1.92 |
| 2017 | 0.61 | 0.56 | 0.20 | 0.71 | 0.20 | 0.79 | 0.48 |
| 2018 | 0.19 | 0.98 | 0.54 | 0.95 | 0.34 | 0.30 | -0.01 |
| 2019 | 0.21 | -0.10 | -0.54 | -0.20 | -0.79 | -0.03 | -0.40 |
| 2020 | 0.43 | 0.53 | 0.27 | 0.41 | 0.05 | 0.40 | 0.21 |
| 2021 | 0.30 | 0.37 | -0.00 | 0.42 | -0.10 | 1.14 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.11

- Top 1% of name-days: 22% of the gross P&L (18% of the absolute contributions); top 10 names: 179%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.16% against 0.22%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.26% (Sharpe 0.17; positive = its names lagged the market); long share -2%. Raw: long 7.84%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -218% | -0.48% | -0.35 | 0.33 |
| mid | 238% | 0.52% | 0.40 | 0.35 |
| high | 80% | 0.18% | 0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.069% | 31.3% | 1574 |
| PLCE@2004-01-02 | PLCE | 0.053% | 24.2% | 2517 |
| LCC@2005-09-27 | AAL | 0.052% | 23.7% | 2516 |
| GDP@2004-01-02 | GDP | -0.050% | -22.9% | 755 |
| ANF@2004-01-02 | ANF | 0.049% | 22.5% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.048% | 22.0% | 1740 |
| GME@2004-01-02 | GME | 0.045% | 20.4% | 2285 |
| OSTK@2004-01-02 | OSTK | 0.043% | 19.5% | 2181 |
| PRLB@2012-02-24 | PRLB | 0.042% | 19.2% | 2226 |
| P@2011-06-15 |  | 0.042% | 19.1% | 1635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00245 | 172.2% | 0.4214% | 19.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00272 | 99.8% | 0.2711% | 12.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2072% | -9.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00297 | 68.6% | 0.2038% | 9.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00184 | 109.7% | 0.2013% | 9.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00186 | 106.0% | 0.1966% | 9.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00301 | 65.2% | -0.1959% | -8.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00201 | 96.0% | -0.1933% | -8.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00268 | 70.5% | -0.1894% | -8.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00306 | 60.8% | -0.1860% | -8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 100% of the gross P&L (18% of the absolute contributions); top 10 names: 216%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.12% against 0.18%).
- Against the market: long side -0.06% a year (Sharpe -0.04), short side 0.27% (Sharpe 0.18; positive = its names lagged the market); long share -30%. Raw: long 7.78%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -213% | -0.38% | -0.28 | 0.33 |
| mid | 234% | 0.41% | 0.32 | 0.35 |
| high | 78% | 0.14% | 0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.069% | 39.1% | 1574 |
| OSTK@2004-01-02 | OSTK | 0.055% | 30.9% | 2181 |
| P@2011-06-15 |  | 0.046% | 25.8% | 1635 |
| BLUE@2013-06-19 | BLUE | 0.045% | 25.6% | 1868 |
| WVE@2015-11-11 | WVE | -0.045% | -25.5% | 632 |
| ANF@2004-01-02 | ANF | 0.045% | 25.3% | 2517 |
| LCC@2005-09-27 | AAL | 0.043% | 24.3% | 2516 |
| IPOA@2017-09-29 | SPCE | 0.042% | 23.9% | 545 |
| PRLB@2012-02-24 | PRLB | 0.042% | 23.5% | 2226 |
| DDS@2004-01-02 | DDS | 0.041% | 23.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00244 | 172.2% | 0.4198% | 23.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00267 | 99.8% | 0.2667% | 15.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00135 | 171.6% | -0.2324% | -13.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00218 | 106.0% | 0.2315% | 13.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00213 | 103.9% | 0.2211% | 12.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00308 | 68.6% | 0.2112% | 12.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00226 | 92.5% | 0.2093% | 11.8% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00276 | -71.8% | 0.1986% | 11.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00279 | 70.5% | -0.1971% | -11.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00201 | 96.0% | -0.1927% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.14 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **25,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
