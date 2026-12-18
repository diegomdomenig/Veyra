# r2_xs18_ea_drift_news_silence__small

Catalogue (c): as main, small half only (market-cap rank > 1,000 at the start row).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -183% / 17% / -3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.25 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.00 | 0.10 |
| residual Sharpe after momentum and reversal | -0.05 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.34 |
| rank IC x 100 | 0.25 | 0.26 |
| IC t-stat | 3.82 | 3.95 |
| P&L t-stat, gross, unsmoothed | -0.00 | 0.33 |
| Sharpe, gross, best-net half-life | 0.27 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **-0.05** | 0.49 | 0.05 | 0.47 |
| unsmoothed (h0) | -0.00 | -0.28 | 0.45 | 0.05 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.15 | 0.02 | -0.01 | 0.08 | 0.61 | -0.08 | 0.36 | 0.11 | -0.36 | -0.35 | -0.17 | -0.22 | 0.51 | 0.58 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.00 | -2.61% | 2.36% | 18.7% |
| 2 | -0.48 | -0.02 | -1.80% | 1.48% | 11.8% |
| 5 | -0.23 | 0.14 | -0.79% | 1.01% | 8.0% |
| 10 | -0.03 | 0.26 | -0.11% | 0.70% | 5.6% |
| 20 | 0.03 | 0.27 | 0.10% | 0.52% | 4.2% |
| 40 | 0.05 | 0.25 | 0.15% | 0.43% | 3.4% |
| 60 | 0.07 | 0.27 | 0.23% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.20 | 0.24 | 0.22 | 0.20 | 0.19 | 0.19 | 0.19 | 0.20 | 0.23 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.23 | 0.19 | 0.22 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.49 | -0.78 | -0.12 | -1.13 | -0.49 | -0.78 |
| 2013 | 0.23 | -0.27 | -0.61 | -1.47 | -2.53 | -0.27 | -0.61 |
| 2014 | 0.19 | 1.63 | 1.27 | 0.06 | -1.09 | 1.63 | 1.27 |
| 2015 | 0.35 | 1.04 | 0.83 | 0.64 | -0.13 | 1.04 | 0.83 |
| 2016 | 0.09 | -1.63 | -1.81 | -1.66 | -2.41 | -1.63 | -1.81 |
| 2017 | 0.54 | 0.62 | 0.38 | 1.62 | 0.80 | 0.62 | 0.38 |
| 2018 | 0.52 | 1.00 | 0.73 | 0.76 | -0.19 | 1.00 | 0.73 |
| 2019 | 0.12 | -0.84 | -1.08 | -0.83 | -1.71 | -0.84 | -1.08 |
| 2020 | 0.08 | 0.84 | 0.72 | 0.42 | 0.05 | 0.84 | 0.72 |
| 2021 | 0.38 | 0.76 | 0.58 | -0.13 | -0.65 | 0.76 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -183% of the gross P&L (17% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.16% against 0.87%).
- Against the market: long side 1.22% a year (Sharpe 0.47), short side -0.36% (Sharpe -0.13; positive = its names lagged the market); long share 142%. Raw: long 9.08%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.81% | 0.45 | 0.58 |
| mid | 40% | 0.35% | 0.19 | 0.37 |
| high | -33% | -0.29% | -0.36 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.113% | 13.0% | 986 |
| STRP@2013-08-01 |  | -0.105% | -12.1% | 556 |
| NVAX@2004-01-02 | NVAX | -0.097% | -11.2% | 919 |
| GME@2004-01-02 | GME | -0.093% | -10.8% | 1022 |
| SGMS@2004-01-02 | SGMS | -0.084% | -9.7% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.084% | 9.7% | 922 |
| XON@2013-08-08 |  | 0.077% | 8.8% | 1331 |
| NVTA@2015-02-12 | NVTA | 0.076% | 8.7% | 789 |
| BOOT@2014-10-30 | BOOT | 0.074% | 8.6% | 1413 |
| PBYI@2012-10-19 | PBYI | -0.073% | -8.4% | 1859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00163 | 295.4% | -0.4815% | -5.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00312 | 151.2% | -0.4719% | -5.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00390 | 108.0% | -0.4216% | -4.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00497 | -84.5% | 0.4204% | 4.8% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00566 | -69.4% | -0.3929% | -4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00289 | 134.8% | -0.3900% | -4.5% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00563 | -61.1% | -0.3443% | -4.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00262 | 121.7% | -0.3191% | -3.7% |  |
| 2012-05-08 | DNDN@2004-01-02 | DNDN | 0.01197 | -25.1% | -0.3010% | -3.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00499 | 59.9% | -0.2988% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 23669% of the gross P&L (19% of the absolute contributions); top 10 names: 20308%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.29% against -0.01%).
- Against the market: long side 1.53% a year (Sharpe 0.49), short side -1.59% (Sharpe -0.42; positive = its names lagged the market); long share -2336%. Raw: long 9.40%, short -9.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22213% | 1.33% | 0.56 | 0.60 |
| mid | 15484% | -0.92% | -0.40 | 0.35 |
| high | 6828% | -0.41% | -0.31 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | 0.302% | -5054.5% | 312 |
| GME@2004-01-02 | GME | -0.274% | 4586.9% | 511 |
| PRGS@2004-01-02 | PRGS | -0.224% | 3758.8% | 1600 |
| STRP@2013-08-01 | STRP | -0.207% | 3463.8% | 318 |
| FIZ@2004-01-02 | FIZZ | -0.161% | 2697.6% | 411 |
| KNDI@2008-03-18 | KNDI | -0.150% | 2508.0% | 626 |
| URBN@2004-01-02 | URBN | -0.135% | 2258.1% | 568 |
| BBBY@2004-01-02 | BBBY | -0.131% | 2195.9% | 387 |
| CMTL@2004-01-02 | CMTL | -0.122% | 2038.0% | 1600 |
| DBRN@2004-01-02 | ASNA | -0.111% | 1855.0% | 466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.05756 | 22.9% | 1.3199% | -2213.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00718 | 151.2% | -1.0859% | 1820.9% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.04403 | 20.1% | 0.8829% | -1480.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00754 | 92.7% | -0.6993% | 1172.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00623 | 108.0% | -0.6730% | 1128.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01261 | 51.1% | -0.6442% | 1080.1% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.01574 | 40.2% | -0.6325% | 1060.5% |  |
| 2020-01-22 | CVM@2004-01-02 | CVM | 0.05433 | 11.4% | 0.6213% | -1041.8% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01190 | 52.1% | -0.6205% | 1040.5% |  |
| 2012-01-24 | PRGS@2004-01-02 | PRGS | -0.11781 | 5.2% | -0.6170% | 1034.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.18 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **26,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
