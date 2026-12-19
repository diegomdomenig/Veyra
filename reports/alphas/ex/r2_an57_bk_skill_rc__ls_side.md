# r2_an57_bk_skill_rc__ls_side

As ls with the side-specific skill.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 13% / 40% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.47 |
| residual Sharpe after momentum and reversal | 0.50 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.49 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 2.55 | 2.17 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.57 |
| Sharpe, gross, best-net half-life | 0.46 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.28 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.50** | 0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.50 | 0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | 0.06 | -0.08 | 0.01 | 0.03 | 0.11 | -0.04 | 0.03 | 0.02 | -0.02 | -0.06 | -0.00 | -0.01 | 0.01 | 0.03 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.55 | -0.93% | 1.68% | 13.4% |
| 2 | -0.31 | 0.52 | -0.54% | 1.19% | 9.4% |
| 5 | -0.27 | 0.46 | -0.45% | 0.96% | 7.6% |
| 10 | -0.41 | 0.25 | -0.63% | 0.77% | 6.1% |
| 20 | -0.54 | 0.04 | -0.79% | 0.60% | 4.7% |
| 40 | -0.56 | -0.04 | -0.77% | 0.47% | 3.7% |
| 60 | -0.53 | -0.04 | -0.72% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.08 | 0.12 | 0.11 | 0.11 | 0.09 | 0.08 | 0.09 | 0.12 | 0.12 | 0.10 | 0.07 | 0.07 | 0.08 | 0.07 | 0.02 | 0.02 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.14 | 0.07 | 1.14 | 0.07 | 1.50 | 0.75 |
| 2013 | -0.19 | -0.14 | -1.40 | -0.14 | -1.40 | -0.55 | -1.44 |
| 2014 | 0.04 | 0.67 | -0.42 | 0.67 | -0.42 | 0.97 | 0.26 |
| 2015 | 0.33 | 2.86 | 1.82 | 2.86 | 1.82 | 1.49 | 0.76 |
| 2016 | 0.14 | -0.14 | -1.16 | -0.14 | -1.16 | -0.16 | -0.83 |
| 2017 | 0.15 | 0.58 | -0.56 | 0.58 | -0.56 | 0.35 | -0.42 |
| 2018 | -0.05 | -0.61 | -1.70 | -0.61 | -1.70 | -0.37 | -1.12 |
| 2019 | -0.04 | -1.24 | -2.38 | -1.24 | -2.38 | -0.67 | -1.48 |
| 2020 | 0.11 | 0.77 | -0.14 | 0.77 | -0.14 | 0.67 | 0.03 |
| 2021 | 0.32 | 1.27 | 0.29 | 1.27 | 0.29 | 1.08 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 9% of the gross P&L (13% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.99% against 1.00%).
- Against the market: long side 0.69% a year (Sharpe 0.43), short side 0.32% (Sharpe 0.19; positive = its names lagged the market); long share 68%. Raw: long 8.56%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.28% | 0.29 | 0.16 |
| mid | 26% | 0.26% | 0.22 | 0.31 |
| high | 47% | 0.47% | 0.34 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.102% | 10.2% | 1674 |
| CLR@2007-05-15 | CLR | -0.081% | -8.1% | 1920 |
| SPWRA@2008-09-30 | SPWR | 0.071% | 7.1% | 1105 |
| FSLR@2006-11-17 | FSLR | 0.071% | 7.1% | 1897 |
| XEC@2004-01-02 |  | 0.068% | 6.8% | 1634 |
| WLL@2004-01-02 | WLL | 0.061% | 6.1% | 1248 |
| MWK@2019-06-12 | ATER | 0.060% | 6.0% | 65 |
| SOLR@2008-07-24 |  | -0.059% | -5.9% | 270 |
| NVAX@2004-01-02 | NVAX | 0.057% | 5.7% | 180 |
| FOLD@2007-05-31 | FOLD | 0.055% | 5.5% | 364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00465 | -92.8% | -0.4315% | -4.3% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00430 | 95.2% | 0.4098% | 4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00276 | 134.8% | -0.3723% | -3.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00411 | 85.8% | -0.3526% | -3.5% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00638 | -53.5% | 0.3415% | 3.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00595 | 54.5% | -0.3239% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00330 | 92.7% | -0.3062% | -3.1% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00543 | -54.2% | 0.2939% | 2.9% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00494 | -59.5% | 0.2938% | 2.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00392 | 74.6% | 0.2923% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **93,697**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
