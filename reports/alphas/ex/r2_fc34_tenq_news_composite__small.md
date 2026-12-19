# r2_fc34_tenq_news_composite__small

The main in the smaller half by market cap (previous session); other names neutral.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 17% / 81% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 1.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.12 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.12 |
| residual Sharpe after momentum and reversal | 0.61 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.08 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 2.15 | 1.78 |
| P&L t-stat, gross, unsmoothed | 1.17 | 0.42 |
| Sharpe, gross, best-net half-life | 0.59 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.61** | 0.05 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.35 | 0.37 | 0.05 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.01 | -0.00 | -0.02 | 0.00 | 0.08 | 0.04 | -0.12 | 0.02 | -0.04 | -0.03 | -0.01 | 0.00 | 0.07 | 0.04 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.35 | -2.24% | 3.74% | 29.7% |
| 2 | -0.58 | 0.03 | -2.34% | 2.22% | 17.7% |
| 5 | -0.54 | -0.01 | -1.57% | 1.31% | 10.4% |
| 10 | -0.07 | 0.34 | -0.18% | 0.83% | 6.6% |
| 20 | 0.18 | 0.48 | 0.51% | 0.59% | 4.7% |
| 40 | 0.31 | 0.56 | 0.86% | 0.48% | 3.8% |
| 60 | 0.35 | 0.59 | 1.01% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.00 | -0.01 | -0.04 | -0.03 | -0.04 | -0.03 | -0.05 | 0.01 | -0.05 | -0.05 | -0.04 | -0.02 | -0.02 | 0.03 | 0.08 | 0.07 | 0.07 | 0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.00 | 1.90 | 1.94 | 1.46 | 2.00 | 1.90 |
| 2013 | 0.22 | 1.73 | 1.41 | -0.63 | -1.30 | 1.73 | 1.41 |
| 2014 | 0.03 | 1.53 | 1.13 | -0.58 | -1.44 | 1.53 | 1.13 |
| 2015 | 0.08 | 0.58 | 0.22 | 0.39 | -0.60 | 0.58 | 0.22 |
| 2016 | -0.00 | 0.48 | 0.12 | -0.11 | -0.96 | 0.48 | 0.12 |
| 2017 | 0.24 | 0.02 | -0.30 | 1.79 | 0.83 | 0.02 | -0.30 |
| 2018 | -0.00 | 0.12 | -0.21 | 0.32 | -0.69 | 0.12 | -0.21 |
| 2019 | 0.04 | -0.51 | -0.85 | 0.66 | -0.18 | -0.51 | -0.85 |
| 2020 | -0.08 | -1.82 | -2.12 | 0.35 | -0.29 | -1.82 | -2.12 |
| 2021 | 0.23 | 0.59 | 0.28 | 0.42 | -0.55 | 0.59 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 77% of the gross P&L (17% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.47% against 1.70%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 1.72% (Sharpe 0.51; positive = its names lagged the market); long share -2%. Raw: long 7.60%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.26% | 0.56 | 0.57 |
| mid | 2% | 0.04% | 0.02 | 0.35 |
| high | 24% | 0.40% | 0.39 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 1.759% | 103.4% | 53 |
| CECO@2004-01-02 | PRDO | -0.586% | -34.4% | 658 |
| ESI@2004-01-02 | ESI | -0.240% | -14.1% | 597 |
| AKS@2004-01-02 | AKS | 0.180% | 10.6% | 730 |
| NVAX@2004-01-02 | NVAX | 0.156% | 9.1% | 912 |
| FSLR@2006-11-17 | FSLR | 0.131% | 7.7% | 2423 |
| PWN@2004-01-02 |  | -0.118% | -6.9% | 1102 |
| IMGN@2004-01-02 | IMGN | 0.094% | 5.5% | 1044 |
| SPWRA@2008-09-30 | SPWR | 0.093% | 5.5% | 2189 |
| GME@2004-01-02 | GME | -0.091% | -5.4% | 1077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-01 | EDMC@2009-10-02 | EDMC | -0.15234 | -16.0% | 2.4310% | 14.3% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | 0.11012 | -21.7% | -2.3849% | -14.0% |  |
| 2012-07-24 | EDMC@2009-10-02 | EDMC | -0.17350 | -11.5% | 1.9992% | 11.8% |  |
| 2012-05-25 | EDMC@2009-10-02 | EDMC | -0.19499 | 9.4% | -1.8273% | -10.8% |  |
| 2012-06-11 | EDMC@2009-10-02 | EDMC | -0.17455 | -10.4% | 1.8081% | 10.6% |  |
| 2012-05-25 | CECO@2004-01-02 | CECO | 0.15010 | 11.4% | 1.7128% | 10.1% |  |
| 2012-06-01 | EDMC@2009-10-02 | EDMC | -0.17008 | -9.7% | 1.6529% | 9.7% |  |
| 2012-05-22 | EDMC@2009-10-02 | EDMC | -0.18117 | -8.2% | 1.4805% | 8.7% |  |
| 2012-07-30 | EDMC@2009-10-02 | EDMC | -0.18254 | -7.8% | 1.4282% | 8.4% |  |
| 2012-07-27 | EDMC@2009-10-02 | EDMC | -0.17344 | 8.2% | -1.4224% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 25% of the gross P&L (22% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.48% against 1.71%).
- Against the market: long side 1.66% a year (Sharpe 0.39), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 8.84%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 2.73% | 0.74 | 0.53 |
| mid | -72% | -1.23% | -0.36 | 0.31 |
| high | 12% | 0.21% | 0.14 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.483% | -28.2% | 546 |
| WOR@2004-01-02 | WOR | 0.474% | 27.7% | 509 |
| AIR@2004-01-02 | AIR | 0.395% | 23.1% | 566 |
| CONN@2004-01-02 | CONN | 0.325% | 19.0% | 456 |
| RSC@2004-01-02 | REX | -0.324% | -18.9% | 469 |
| RAD@2004-01-02 | RAD | 0.292% | 17.1% | 128 |
| EXPR@2010-05-13 | EXPR | -0.290% | -16.9% | 440 |
| HIBB@2004-01-02 | HIBB | 0.280% | 16.4% | 619 |
| CMTL@2004-01-02 | CMTL | 0.254% | 14.8% | 657 |
| GIII@2004-01-02 | GIII | 0.233% | 13.6% | 659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.18294 | 27.8% | -5.0822% | -29.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01328 | 151.2% | 2.0084% | 11.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.05680 | 24.8% | -1.4092% | -8.2% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.04891 | 27.1% | 1.3250% | 7.8% |  |
| 2012-05-22 | EDMC@2009-10-02 | EDMC | -0.16203 | -8.2% | 1.3241% | 7.7% |  |
| 2012-05-17 | EDMC@2009-10-02 | EDMC | -0.17647 | -7.2% | 1.2735% | 7.5% |  |
| 2016-01-08 | CONN@2004-01-02 | CONN | -0.07802 | -15.2% | 1.1846% | 6.9% |  |
| 2016-10-06 | ZUMZ@2005-05-06 | ZUMZ | -0.07369 | 15.8% | -1.1616% | -6.8% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | 0.06392 | -17.8% | -1.1364% | -6.6% |  |
| 2015-10-08 | FRED@2004-01-02 | FRED | 0.08751 | 12.6% | 1.0984% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.12 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **82,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
