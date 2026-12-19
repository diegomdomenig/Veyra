# r2_an57_bk_skill_rc__ls_h5

As ls with the skill over k'+1 .. k'+5.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.19 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.19 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 23% / -0% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.20 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.24 | 0.20 |
| residual Sharpe after momentum and reversal | 0.19 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.15 |
| rank IC x 100 | -0.00 | -0.00 |
| IC t-stat | -0.08 | -0.01 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.61 |
| Sharpe, gross, best-net half-life | 0.25 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.50 |
| best-net half-life | 5 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.25 | **0.19** | 0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.24 | 0.18 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.05 | 0.01 | -0.03 | 0.03 | 0.08 | -0.01 | 0.02 | -0.02 | -0.01 | -0.04 | -0.02 | -0.03 | 0.01 | 0.01 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.24 | -1.49% | 1.67% | 13.2% |
| 2 | -0.60 | 0.24 | -1.03% | 1.18% | 9.4% |
| 5 | -0.51 | 0.25 | -0.81% | 0.96% | 7.6% |
| 10 | -0.51 | 0.17 | -0.77% | 0.77% | 6.1% |
| 20 | -0.58 | 0.03 | -0.81% | 0.60% | 4.8% |
| 40 | -0.57 | -0.02 | -0.75% | 0.47% | 3.8% |
| 60 | -0.56 | -0.04 | -0.72% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.02 | 0.00 | 0.01 | -0.01 | -0.01 | 0.00 | -0.00 | -0.00 | -0.01 | -0.02 | -0.00 | -0.02 | -0.06 | -0.03 | -0.04 | -0.02 | -0.03 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.52 | -1.33 | -0.67 | -1.78 | -0.52 | -1.33 |
| 2013 | -0.06 | 0.33 | -0.56 | 0.60 | -0.70 | 0.33 | -0.56 |
| 2014 | -0.02 | 1.78 | 0.97 | 1.42 | 0.23 | 1.78 | 0.97 |
| 2015 | 0.10 | 0.95 | 0.19 | 1.37 | 0.32 | 0.95 | 0.19 |
| 2016 | -0.10 | -0.87 | -1.68 | -0.85 | -2.09 | -0.87 | -1.68 |
| 2017 | 0.08 | 1.29 | 0.49 | 0.97 | -0.16 | 1.29 | 0.49 |
| 2018 | -0.03 | -0.04 | -0.87 | -0.23 | -1.35 | -0.04 | -0.87 |
| 2019 | -0.00 | -0.83 | -1.59 | -1.39 | -2.50 | -0.83 | -1.59 |
| 2020 | 0.06 | 0.08 | -0.56 | 0.27 | -0.59 | 0.08 | -0.56 |
| 2021 | 0.04 | 0.36 | -0.24 | 0.72 | -0.16 | 0.36 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.25

- Top 1% of name-days: 109% of the gross P&L (23% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.30% against 0.39%).
- Against the market: long side 0.39% a year (Sharpe 0.26), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.26%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.06% | -0.08 | 0.17 |
| mid | -66% | -0.26% | -0.24 | 0.31 |
| high | 182% | 0.72% | 0.57 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | 0.076% | 19.2% | 967 |
| FSLR@2006-11-17 | FSLR | -0.076% | -19.2% | 2517 |
| AMC@2013-12-18 | AMC | -0.075% | -18.9% | 1443 |
| NVAX@2004-01-02 | NVAX | 0.072% | 18.2% | 464 |
| WLL@2004-01-02 | WLL | 0.064% | 16.2% | 1971 |
| OXY@2004-01-02 | OXY | -0.063% | -16.0% | 2517 |
| OIS@2004-01-02 | OIS | 0.062% | 15.8% | 2075 |
| MWK@2019-06-12 | ATER | -0.061% | -15.5% | 169 |
| CLR@2007-05-15 | CLR | -0.056% | -14.2% | 2517 |
| WDC@2004-01-02 | WDC | 0.056% | 14.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00419 | 82.0% | 0.3434% | 8.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00377 | -82.8% | 0.3119% | 7.9% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00359 | 85.8% | 0.3085% | 7.8% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00640 | -46.1% | -0.2952% | -7.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00418 | 70.0% | 0.2929% | 7.4% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00497 | 55.3% | -0.2745% | -7.0% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00514 | 52.4% | -0.2693% | -6.8% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.00561 | 45.5% | -0.2553% | -6.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00226 | 112.4% | -0.2535% | -6.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00290 | 87.0% | 0.2524% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 4% of the gross P&L (14% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.32% against 0.43%).
- Against the market: long side 0.57% a year (Sharpe 0.35), short side -0.14% (Sharpe -0.08; positive = its names lagged the market); long share 133%. Raw: long 8.45%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.13% | -0.14 | 0.16 |
| mid | -24% | -0.10% | -0.09 | 0.31 |
| high | 154% | 0.66% | 0.48 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.075% | 17.5% | 180 |
| SNAP@2017-03-02 | SNAP | 0.075% | 17.5% | 710 |
| FSLR@2006-11-17 | FSLR | -0.072% | -17.0% | 1872 |
| BCEI@2011-12-15 | BCEI | 0.072% | 17.0% | 444 |
| ARIA@2004-01-02 |  | 0.067% | 15.7% | 348 |
| OIS@2004-01-02 | OIS | 0.063% | 14.7% | 883 |
| WLL@2004-01-02 | WLL | 0.062% | 14.6% | 1248 |
| MWK@2019-06-12 | ATER | -0.062% | -14.5% | 65 |
| RUN@2015-08-05 | RUN | -0.061% | -14.3% | 487 |
| HOC@2004-01-02 | HFC | 0.060% | 14.0% | 1465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00427 | 130.4% | -0.5573% | -13.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00483 | 87.0% | 0.4198% | 9.9% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00690 | -54.2% | 0.3740% | 8.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00327 | 112.4% | -0.3676% | -8.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00514 | -66.0% | 0.3395% | 8.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00352 | 95.2% | 0.3356% | 7.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00396 | -82.8% | 0.3277% | 7.7% | yes |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00590 | 55.3% | -0.3259% | -7.7% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00667 | -46.1% | -0.3076% | -7.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00430 | 70.0% | 0.3010% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **93,655**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
