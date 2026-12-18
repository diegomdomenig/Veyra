# r2_ow73_activist_track_record__drift

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; record of the drift AR(k + 1, k + 126) only.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.04 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.11 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 226% / 58% / 77% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0087 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.13 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.10 | 0.11 |
| residual Sharpe after momentum and reversal | 0.04 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.12 |
| rank IC x 100 | -0.13 | -0.17 |
| IC t-stat | -0.66 | -1.00 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.36 |
| Sharpe, gross, best-net half-life | 0.11 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.11 | **0.04** | 0.11 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.03 | 0.12 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.02 | -0.00 | 0.03 | 0.05 | 0.08 | -0.06 | 0.03 | 0.04 | -0.05 | 0.01 | -0.03 | 0.01 | 0.01 | 0.02 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.10 | -0.45% | 0.78% | 6.2% |
| 2 | -0.07 | 0.08 | -0.40% | 0.62% | 4.9% |
| 5 | -0.05 | 0.09 | -0.28% | 0.55% | 4.4% |
| 10 | -0.03 | 0.11 | -0.15% | 0.50% | 4.0% |
| 20 | -0.05 | 0.08 | -0.28% | 0.46% | 3.7% |
| 40 | -0.12 | 0.02 | -0.58% | 0.43% | 3.4% |
| 60 | -0.16 | -0.02 | -0.73% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.06 | -0.00 | -0.08 | -0.05 | 0.04 | 0.00 | 0.03 | -0.03 | -0.06 | -0.03 | -0.07 | -0.06 | -0.06 | -0.09 | -0.12 | -0.15 | -0.12 | -0.14 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.80 | 0.66 | 0.35 | 0.16 | 0.80 | 0.66 |
| 2013 | -0.03 | -1.66 | -1.79 | -1.49 | -1.67 | -1.66 | -1.79 |
| 2014 | 0.87 | 0.30 | 0.11 | 0.52 | 0.26 | 0.30 | 0.11 |
| 2015 | -0.61 | 0.10 | -0.09 | -0.24 | -0.49 | 0.10 | -0.09 |
| 2016 | -0.17 | 0.82 | 0.69 | 0.50 | 0.34 | 0.82 | 0.69 |
| 2017 | -0.17 | -0.27 | -0.40 | -0.10 | -0.28 | -0.27 | -0.40 |
| 2018 | -0.50 | 0.68 | 0.51 | 0.48 | 0.25 | 0.68 | 0.51 |
| 2019 | 0.85 | -0.44 | -0.58 | -0.56 | -0.74 | -0.44 | -0.58 |
| 2020 | -2.04 | 0.76 | 0.65 | 0.90 | 0.76 | 0.76 | 0.65 |
| 2021 | 0.57 | -0.19 | -0.33 | 0.22 | 0.02 | -0.19 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.11

- Top 1% of name-days: 226% of the gross P&L (58% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.59% against 0.60%).
- Against the market: long side -0.11% a year (Sharpe -0.03), short side 0.69% (Sharpe 0.17; positive = its names lagged the market); long share -20%. Raw: long 7.71%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.54% | 0.16 | 0.28 |
| mid | 156% | 0.94% | 0.21 | 0.38 |
| high | -145% | -0.87% | -0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.574% | -95.4% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.495% | -82.4% | 1824 |
| EVH@2015-06-05 | EVH | 0.492% | 81.8% | 1300 |
| REZI@2018-10-29 | REZI | 0.444% | 73.9% | 103 |
| CSTR@2004-01-02 |  | -0.365% | -60.7% | 1196 |
| BETR@2015-08-05 |  | 0.329% | 54.8% | 356 |
| GDOT@2010-07-22 | GDOT | 0.322% | 53.5% | 2517 |
| CSU@2004-01-02 | CSU | 0.321% | 53.4% | 796 |
| GMS@2016-05-26 | GMS | -0.319% | -53.1% | 1090 |
| AOL@2009-12-10 |  | 0.311% | 51.8% | 879 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04492 | 71.6% | 3.2147% | 53.5% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05441 | 42.2% | -2.2975% | -38.3% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04461 | -45.5% | -2.0290% | -33.8% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | -0.13073 | 14.4% | -1.8809% | -31.3% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09600 | 19.5% | 1.8750% | 31.2% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04632 | -37.6% | -1.7412% | -29.0% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.04927 | -34.7% | 1.7086% | 28.5% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.03850 | 43.3% | 1.6681% | 27.8% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.04624 | 33.7% | -1.5581% | -25.9% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07143 | 20.5% | -1.4677% | -24.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 258% of the gross P&L (59% of the absolute contributions); top 10 names: -344%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.56% against 0.58%).
- Against the market: long side 0.18% a year (Sharpe 0.04), short side 0.36% (Sharpe 0.08; positive = its names lagged the market); long share 34%. Raw: long 8.03%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 151% | 0.87% | 0.25 | 0.28 |
| mid | 126% | 0.73% | 0.16 | 0.38 |
| high | -178% | -1.03% | -0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.577% | -99.8% | 1824 |
| NFLX@2004-01-02 | NFLX | -0.573% | -99.0% | 2517 |
| CSTR@2004-01-02 |  | -0.447% | -77.3% | 1196 |
| CLDR@2017-04-28 |  | -0.447% | -77.3% | 883 |
| REZI@2018-10-29 | REZI | 0.425% | 73.4% | 103 |
| ACHC@2011-11-01 | ACHC | -0.412% | -71.3% | 2266 |
| EVH@2015-06-05 | EVH | 0.397% | 68.6% | 1300 |
| SWIR@2004-01-02 | SWIR | 0.366% | 63.2% | 1887 |
| LNG@2004-01-02 | LNG | -0.363% | -62.8% | 2517 |
| GMS@2016-05-26 | GMS | -0.357% | -61.8% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04216 | 71.6% | 3.0175% | 52.2% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05504 | 42.2% | -2.3242% | -40.2% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.08252 | 24.4% | 2.0105% | 34.8% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04269 | -45.5% | -1.9420% | -33.6% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.10960 | 17.3% | -1.8939% | -32.8% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04958 | -37.6% | -1.8640% | -32.3% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | -0.12910 | 14.4% | -1.8574% | -32.2% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04217 | 43.3% | 1.8269% | 31.6% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.05213 | -34.7% | 1.8078% | 31.3% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09141 | 19.5% | 1.7855% | 30.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.28 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **64,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
