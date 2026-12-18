# r2_ow73_activist_track_record__sgn

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; value v sign(tr - 0.5).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.25 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.19 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 57% / 16% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0079 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / -0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.15 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.20 | -0.19 |
| residual Sharpe after momentum and reversal | -0.25 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.19 | -0.15 |
| rank IC x 100 | -0.19 | -0.24 |
| IC t-stat | -0.96 | -1.45 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.62 |
| Sharpe, gross, best-net half-life | -0.20 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.26 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.20 | **-0.25** | -0.02 | 0.10 | 0.01 |
| unsmoothed (h0) | -0.20 | -0.25 | -0.02 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.02 | -0.00 | 0.04 | 0.05 | -0.02 | -0.09 | -0.01 | 0.02 | -0.01 | 0.06 | 0.01 | 0.04 | -0.04 | 0.02 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.20 | -2.14% | 0.77% | 6.1% |
| 2 | -0.39 | -0.23 | -2.12% | 0.61% | 4.8% |
| 5 | -0.37 | -0.22 | -1.98% | 0.54% | 4.3% |
| 10 | -0.34 | -0.20 | -1.79% | 0.50% | 3.9% |
| 20 | -0.36 | -0.22 | -1.80% | 0.46% | 3.6% |
| 40 | -0.41 | -0.26 | -1.87% | 0.42% | 3.3% |
| 60 | -0.43 | -0.28 | -1.84% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.15 | -0.13 | -0.19 | -0.19 | -0.13 | -0.16 | -0.14 | -0.13 | -0.14 | -0.10 | -0.14 | -0.14 | -0.16 | -0.19 | -0.23 | -0.29 | -0.26 | -0.26 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.80 | 0.66 | 0.35 | 0.16 | 0.80 | 0.66 |
| 2013 | -0.06 | -1.69 | -1.83 | -1.47 | -1.65 | -1.69 | -1.83 |
| 2014 | 0.18 | 0.08 | -0.10 | 0.03 | -0.21 | 0.08 | -0.10 |
| 2015 | -1.21 | -0.18 | -0.36 | 0.10 | -0.14 | -0.18 | -0.36 |
| 2016 | -0.05 | -0.57 | -0.73 | -0.86 | -1.04 | -0.57 | -0.73 |
| 2017 | -0.14 | -0.13 | -0.25 | 0.25 | 0.08 | -0.13 | -0.25 |
| 2018 | -0.46 | 0.50 | 0.33 | 0.32 | 0.09 | 0.50 | 0.33 |
| 2019 | 0.82 | -0.37 | -0.51 | -0.54 | -0.72 | -0.37 | -0.51 |
| 2020 | -2.09 | 0.11 | -0.01 | -0.07 | -0.21 | 0.11 | -0.01 |
| 2021 | 1.21 | -0.47 | -0.61 | -0.03 | -0.21 | -0.47 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.20

- Top 1% of name-days: -52% of the gross P&L (57% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.97% against -1.04%).
- Against the market: long side -0.65% a year (Sharpe -0.14), short side -0.42% (Sharpe -0.11; positive = its names lagged the market); long share 61%. Raw: long 7.18%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.29% | -0.08 | 0.28 |
| mid | -36% | 0.38% | 0.09 | 0.38 |
| high | 109% | -1.13% | -0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.576% | 55.2% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.450% | 43.2% | 1824 |
| REZI@2018-10-29 | REZI | 0.427% | -40.9% | 103 |
| EVH@2015-06-05 | EVH | 0.419% | -40.2% | 1300 |
| CSTR@2004-01-02 |  | -0.351% | 33.7% | 1196 |
| BETR@2015-08-05 |  | 0.329% | -31.6% | 356 |
| CSU@2004-01-02 | CSU | 0.323% | -31.0% | 796 |
| AOL@2009-12-10 |  | 0.311% | -29.9% | 879 |
| CLDR@2017-04-28 |  | -0.302% | 29.0% | 883 |
| HLF@2004-12-16 | HLF | -0.301% | 28.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04485 | 71.6% | 3.2096% | -30.8% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05440 | 42.2% | -2.2971% | 22.1% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04388 | -45.5% | -1.9961% | 19.2% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09600 | 19.5% | 1.8750% | -18.0% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.05193 | -34.7% | -1.8008% | 17.3% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.03856 | 43.3% | 1.6705% | -16.0% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04300 | -37.6% | -1.6167% | 15.5% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | 0.10353 | 14.4% | 1.4896% | -14.3% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07144 | 20.5% | -1.4679% | 14.1% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.05189 | -28.2% | 1.4619% | -14.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -61% of the gross P&L (58% of the absolute contributions); top 10 names: 235%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.06% against -1.12%).
- Against the market: long side -0.53% a year (Sharpe -0.11), short side -0.63% (Sharpe -0.16; positive = its names lagged the market); long share 46%. Raw: long 7.32%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | 0.07% | 0.02 | 0.28 |
| mid | 25% | -0.28% | -0.06 | 0.38 |
| high | 82% | -0.92% | -0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.574% | 51.1% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.539% | 48.1% | 1824 |
| CLDR@2017-04-28 |  | -0.447% | 39.9% | 883 |
| CSTR@2004-01-02 |  | -0.418% | 37.2% | 1196 |
| REZI@2018-10-29 | REZI | 0.402% | -35.8% | 103 |
| ACHC@2011-11-01 | ACHC | -0.380% | 33.9% | 2266 |
| LNG@2004-01-02 | LNG | -0.363% | 32.4% | 2517 |
| CSU@2004-01-02 | CSU | 0.347% | -30.9% | 796 |
| FMI@2013-09-25 |  | -0.331% | 29.5% | 862 |
| GMS@2016-05-26 | GMS | -0.329% | 29.3% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04212 | 71.6% | 3.0148% | -26.9% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05499 | 42.2% | -2.3217% | 20.7% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.05568 | -34.7% | -1.9308% | 17.2% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04221 | 43.3% | 1.8288% | -16.3% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09141 | 19.5% | 1.7855% | -15.9% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03845 | -45.5% | -1.7490% | 15.6% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04422 | -37.6% | -1.6623% | 14.8% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07899 | 20.5% | -1.6231% | 14.5% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.06629 | 24.4% | 1.6150% | -14.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.08686 | 17.3% | -1.5009% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.43 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **64,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
