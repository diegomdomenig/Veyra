# r2_xs18_ea_drift_news_silence__asym

Diagnosis-driven: covered releases with S > 0 and silent releases with S < 0 only (the subsets that drifted), no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 19% / 31% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.43 |
| residual Sharpe after momentum and reversal | 0.48 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.58 |
| rank IC x 100 | 0.02 | 0.07 |
| IC t-stat | 0.36 | 1.40 |
| P&L t-stat, gross, unsmoothed | 1.10 | 1.38 |
| Sharpe, gross, best-net half-life | 0.64 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.48** | 0.31 | 0.02 | 0.36 |
| unsmoothed (h0) | 0.36 | 0.20 | 0.28 | 0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.21 | 0.06 | -0.08 | 0.16 | 0.54 | -0.04 | 0.44 | 0.07 | -0.38 | -0.35 | -0.26 | -0.25 | 0.45 | 0.51 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.36 | -1.71% | 2.49% | 19.8% |
| 2 | -0.38 | 0.31 | -1.00% | 1.56% | 12.4% |
| 5 | -0.25 | 0.28 | -0.62% | 1.06% | 8.4% |
| 10 | -0.06 | 0.34 | -0.15% | 0.72% | 5.7% |
| 20 | 0.12 | 0.45 | 0.28% | 0.53% | 4.2% |
| 40 | 0.30 | 0.58 | 0.69% | 0.41% | 3.3% |
| 60 | 0.38 | 0.64 | 0.88% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.02 | 0.01 | 0.01 | -0.01 | 0.02 | 0.03 | 0.05 | 0.03 | 0.05 | -0.01 | -0.00 | -0.02 | -0.01 | -0.01 | -0.02 | -0.02 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.20 | -0.12 | 1.04 | -0.17 | 0.20 | -0.12 |
| 2013 | -0.13 | -0.76 | -1.20 | -1.11 | -2.45 | -0.76 | -1.20 |
| 2014 | 0.05 | 1.29 | 0.80 | 0.31 | -1.04 | 1.29 | 0.80 |
| 2015 | -0.05 | 0.08 | -0.26 | 1.35 | 0.33 | 0.08 | -0.26 |
| 2016 | 0.13 | -0.41 | -0.69 | -0.76 | -2.00 | -0.41 | -0.69 |
| 2017 | 0.09 | 1.47 | 1.18 | 1.25 | 0.04 | 1.47 | 1.18 |
| 2018 | 0.16 | 1.87 | 1.61 | 1.41 | 0.38 | 1.87 | 1.61 |
| 2019 | -0.06 | -0.38 | -0.67 | 0.25 | -0.86 | -0.38 | -0.67 |
| 2020 | 0.01 | 1.52 | 1.35 | 0.59 | 0.04 | 1.52 | 1.35 |
| 2021 | 0.06 | 0.69 | 0.47 | -0.73 | -1.52 | 0.69 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 31% of the gross P&L (19% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.67% against 1.49%).
- Against the market: long side 1.70% a year (Sharpe 0.64), short side -0.23% (Sharpe -0.18; positive = its names lagged the market); long share 115%. Raw: long 9.58%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.14% | -0.12 | 0.30 |
| mid | 66% | 0.98% | 0.70 | 0.35 |
| high | 44% | 0.65% | 0.52 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.099% | 6.6% | 737 |
| VEEV@2013-10-16 | VEEV | 0.098% | 6.6% | 1784 |
| TRUP@2014-07-18 | TRUP | 0.076% | 5.1% | 857 |
| RDNT@2007-02-14 | RDNT | -0.068% | -4.6% | 453 |
| EPAM@2012-02-08 | EPAM | 0.066% | 4.4% | 1979 |
| SPSC@2010-04-22 | SPSC | 0.066% | 4.4% | 1486 |
| ANET@2014-06-06 | ANET | 0.065% | 4.4% | 1610 |
| FTNT@2009-11-18 | FTNT | 0.065% | 4.4% | 2372 |
| ESNT@2013-10-31 | ESNT | 0.064% | 4.3% | 1673 |
| KNDI@2008-03-18 | KNDI | -0.063% | -4.2% | 807 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00371 | 98.0% | 0.3639% | 2.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00481 | -69.4% | -0.3337% | -2.2% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.00554 | -58.7% | 0.3249% | 2.2% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00454 | 71.5% | -0.3244% | -2.2% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00896 | -32.6% | 0.2923% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2883% | -1.9% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01027 | 28.1% | -0.2882% | -1.9% |  |
| 2020-06-22 | NVTA@2015-02-12 | NVTA | 0.00621 | 44.6% | 0.2770% | 1.9% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.00604 | -45.4% | -0.2744% | -1.8% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00976 | 28.0% | -0.2733% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 111% of the gross P&L (18% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.12% against 1.03%).
- Against the market: long side 1.98% a year (Sharpe 0.53), short side -0.99% (Sharpe -0.41; positive = its names lagged the market); long share 201%. Raw: long 9.90%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.39% | 0.25 | 0.27 |
| mid | 5% | 0.05% | 0.03 | 0.34 |
| high | 58% | 0.60% | 0.35 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | 0.178% | 17.2% | 117 |
| KNDI@2008-03-18 | KNDI | -0.140% | -13.6% | 248 |
| ADBE@2004-01-02 | ADBE | 0.135% | 13.1% | 1048 |
| ZUO@2018-04-12 | ZUO | -0.123% | -11.9% | 338 |
| CLVS@2011-11-16 | CLVS | 0.120% | 11.6% | 800 |
| FINL@2004-01-02 | FINL | -0.112% | -10.8% | 328 |
| DBRN@2004-01-02 | ASNA | -0.109% | -10.5% | 387 |
| CHS@2004-01-02 | CHS | 0.099% | 9.6% | 778 |
| CRM@2004-06-23 | CRM | -0.094% | -9.1% | 1433 |
| UNFI@2004-01-02 | UNFI | 0.090% | 8.7% | 940 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00830 | 98.0% | 0.8136% | 7.9% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.03353 | 22.9% | 0.7688% | 7.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00631 | 121.7% | -0.7678% | -7.4% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.03798 | 20.1% | 0.7616% | 7.4% |  |
| 2015-01-12 | ARWR@2004-09-03 | ARWR | -0.02714 | -23.8% | 0.6469% | 6.3% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04220 | 12.2% | 0.5167% | 5.0% |  |
| 2014-07-14 | KNDI@2008-03-18 | KNDI | -0.01812 | 26.6% | -0.4825% | -4.7% |  |
| 2018-07-12 | AEOS@2004-01-02 | AEO | 0.13101 | -3.6% | -0.4759% | -4.6% |  |
| 2015-01-15 | CUDA@2013-11-06 | CUDA | 0.05640 | -8.4% | -0.4748% | -4.6% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01615 | 28.1% | -0.4534% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.11 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **27,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
