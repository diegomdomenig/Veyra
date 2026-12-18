# r2_nw4_overnight_news_gap_drift__neg_pre_h42

As __neg_pre_h21 held 42 sessions (long hold).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.60 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.47 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 22% / -18% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.99% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.65 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.65 |
| residual Sharpe after momentum and reversal | 0.60 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.52 |
| rank IC x 100 | -0.21 | -0.15 |
| IC t-stat | -1.29 | -1.10 |
| P&L t-stat, gross, unsmoothed | 1.92 | 2.14 |
| Sharpe, gross, best-net half-life | 0.62 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.31 |
| best-net half-life | 60 | 40 |
| style R² | 0.08 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.60** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.59 | 0.63 | 0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | -0.08 | 0.08 | -0.07 | -0.15 | 0.13 | 0.02 | 0.01 | 0.06 | -0.01 | 0.00 | 0.10 | 0.05 | -0.02 | 0.08 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.59 | 0.10% | 1.02% | 8.1% |
| 2 | 0.07 | 0.50 | 0.15% | 0.74% | 5.8% |
| 5 | 0.05 | 0.45 | 0.11% | 0.63% | 5.0% |
| 10 | 0.07 | 0.46 | 0.15% | 0.56% | 4.4% |
| 20 | 0.18 | 0.56 | 0.34% | 0.47% | 3.7% |
| 40 | 0.26 | 0.63 | 0.45% | 0.39% | 3.1% |
| 60 | 0.27 | 0.62 | 0.45% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.24 | -0.21 | -0.22 | -0.21 | -0.20 | -0.20 | -0.17 | -0.16 | -0.15 | -0.15 | -0.16 | -0.11 | -0.08 | -0.06 | -0.04 | -0.05 | -0.03 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.94 | -1.43 | -0.37 | -1.07 | -1.23 | -1.71 |
| 2013 | -0.80 | 0.02 | -0.43 | 1.89 | 1.25 | -0.40 | -0.85 |
| 2014 | -0.29 | 2.49 | 2.05 | 1.02 | 0.34 | 2.40 | 1.97 |
| 2015 | 0.49 | 0.58 | 0.19 | 1.10 | 0.52 | 0.48 | 0.10 |
| 2016 | -0.69 | 0.78 | 0.42 | -0.49 | -1.02 | 0.89 | 0.53 |
| 2017 | -0.23 | 1.86 | 1.51 | 1.06 | 0.48 | 2.06 | 1.72 |
| 2018 | 0.03 | 0.53 | 0.17 | 1.26 | 0.73 | 0.70 | 0.36 |
| 2019 | -0.01 | 0.19 | -0.20 | -0.66 | -1.19 | 0.20 | -0.19 |
| 2020 | 0.44 | 0.32 | -0.01 | 1.02 | 0.58 | 0.21 | -0.12 |
| 2021 | -1.15 | 0.41 | 0.13 | 0.26 | -0.18 | 0.59 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: -126% of the gross P&L (22% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.78% against 1.09%).
- Against the market: long side 0.09% a year (Sharpe 0.07), short side 1.02% (Sharpe 0.48; positive = its names lagged the market); long share 8%. Raw: long 7.95%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.13% | 0.13 | 0.26 |
| mid | 111% | 1.21% | 1.08 | 0.32 |
| high | -23% | -0.25% | -0.23 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.129% | -11.8% | 1826 |
| GME@2004-01-02 | GME | 0.103% | 9.4% | 2285 |
| FCEL@2004-01-02 | FCEL | -0.094% | -8.6% | 273 |
| CGEN@2004-01-02 | CGEN | -0.075% | -6.9% | 421 |
| ICPT@2012-10-11 | ICPT | 0.074% | 6.7% | 2014 |
| LLY@2004-01-02 | LLY | -0.073% | -6.7% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.068% | 6.2% | 442 |
| VRX@2004-01-02 | BHC | 0.067% | 6.1% | 2517 |
| SHOP@2015-05-21 | SHOP | -0.067% | -6.1% | 1407 |
| FCX@2004-01-02 | FCX | -0.063% | -5.8% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00308 | 193.5% | -0.5958% | -5.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00660 | -64.0% | 0.4222% | 3.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00560 | -68.0% | 0.3806% | 3.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00491 | 74.6% | -0.3666% | -3.4% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | -0.00908 | 37.0% | -0.3357% | -3.1% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.00618 | 50.7% | -0.3134% | -2.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00483 | -60.6% | 0.2925% | 2.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00350 | 78.6% | -0.2756% | -2.5% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00606 | 45.2% | -0.2741% | -2.5% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.00731 | 37.0% | -0.2706% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: -177% of the gross P&L (32% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.98% against 1.38%).
- Against the market: long side -0.23% a year (Sharpe -0.15), short side 1.62% (Sharpe 0.57; positive = its names lagged the market); long share -16%. Raw: long 7.63%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.31% | 0.22 | 0.25 |
| mid | 86% | 1.19% | 0.79 | 0.32 |
| high | -9% | -0.12% | -0.08 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.119% | -8.6% | 1826 |
| FCEL@2004-01-02 | FCEL | -0.104% | -7.6% | 273 |
| PCG@2004-01-02 | PCG | -0.101% | -7.3% | 2517 |
| MWK@2019-06-12 | ATER | 0.096% | 7.0% | 169 |
| WFR@2004-01-02 | SUNE | 0.093% | 6.8% | 671 |
| ALNY@2004-05-28 | ALNY | -0.088% | -6.4% | 2517 |
| LE@2014-04-07 | LE | -0.088% | -6.4% | 1701 |
| ARIA@2004-01-02 |  | 0.083% | 6.1% | 1257 |
| NUE@2004-01-02 | NUE | -0.082% | -6.0% | 2517 |
| SPR@2006-11-21 | SPR | 0.079% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00937 | -64.0% | 0.5997% | 4.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00656 | 88.3% | -0.5795% | -4.2% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00856 | -60.6% | 0.5186% | 3.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00794 | -61.8% | 0.4907% | 3.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00622 | -68.0% | 0.4229% | 3.1% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00793 | 52.5% | -0.4162% | -3.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00560 | -72.0% | 0.4031% | 2.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00731 | 54.5% | -0.3983% | -2.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00602 | 65.2% | -0.3922% | -2.9% |  |
| 2014-05-16 | WWE@2004-01-02 | WWE | -0.00884 | -43.5% | 0.3842% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.23 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **45,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
