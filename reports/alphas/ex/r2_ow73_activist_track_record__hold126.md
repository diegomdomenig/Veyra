# r2_ow73_activist_track_record__hold126

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; HOLD 126 (d).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.18 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 57% / 18% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0083 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.59% / -0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.14 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.19 | -0.17 |
| residual Sharpe after momentum and reversal | -0.23 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.14 |
| rank IC x 100 | -0.19 | -0.14 |
| IC t-stat | -0.97 | -0.85 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.56 |
| Sharpe, gross, best-net half-life | -0.18 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.18 | **-0.23** | -0.02 | 0.10 | 0.01 |
| unsmoothed (h0) | -0.19 | -0.23 | -0.02 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.02 | -0.00 | 0.04 | 0.05 | -0.02 | -0.09 | -0.01 | 0.02 | -0.01 | 0.06 | 0.01 | 0.04 | -0.04 | 0.02 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.19 | -2.04% | 0.77% | 6.1% |
| 2 | -0.36 | -0.21 | -2.00% | 0.61% | 4.8% |
| 5 | -0.35 | -0.20 | -1.87% | 0.54% | 4.3% |
| 10 | -0.33 | -0.18 | -1.72% | 0.50% | 3.9% |
| 20 | -0.35 | -0.21 | -1.75% | 0.46% | 3.6% |
| 40 | -0.40 | -0.26 | -1.85% | 0.42% | 3.3% |
| 60 | -0.43 | -0.27 | -1.81% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.16 | -0.14 | -0.20 | -0.20 | -0.14 | -0.17 | -0.14 | -0.13 | -0.14 | -0.10 | -0.14 | -0.14 | -0.16 | -0.19 | -0.23 | -0.28 | -0.25 | -0.25 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.80 | 0.65 | 0.35 | 0.16 | 0.80 | 0.65 |
| 2013 | -0.06 | -1.70 | -1.83 | -1.47 | -1.66 | -1.70 | -1.83 |
| 2014 | 0.16 | 0.27 | 0.09 | 0.28 | 0.05 | 0.27 | 0.09 |
| 2015 | -1.21 | -0.18 | -0.36 | 0.10 | -0.14 | -0.18 | -0.36 |
| 2016 | -0.05 | -0.57 | -0.72 | -0.86 | -1.03 | -0.57 | -0.72 |
| 2017 | -0.14 | -0.13 | -0.25 | 0.25 | 0.08 | -0.13 | -0.25 |
| 2018 | -0.45 | 0.51 | 0.34 | 0.33 | 0.10 | 0.51 | 0.34 |
| 2019 | 0.82 | -0.37 | -0.51 | -0.54 | -0.72 | -0.37 | -0.51 |
| 2020 | -2.09 | 0.11 | -0.01 | -0.07 | -0.21 | 0.11 | -0.01 |
| 2021 | 1.21 | -0.47 | -0.61 | -0.03 | -0.21 | -0.47 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.18

- Top 1% of name-days: -67% of the gross P&L (57% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.89% against -0.97%).
- Against the market: long side -0.59% a year (Sharpe -0.13), short side -0.40% (Sharpe -0.11; positive = its names lagged the market); long share 60%. Raw: long 7.24%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.29% | -0.08 | 0.28 |
| mid | -47% | 0.45% | 0.10 | 0.38 |
| high | 117% | -1.13% | -0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.577% | 59.6% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.450% | 46.5% | 1824 |
| REZI@2018-10-29 | REZI | 0.426% | -44.0% | 103 |
| EVH@2015-06-05 | EVH | 0.419% | -43.3% | 1300 |
| CSTR@2004-01-02 |  | -0.350% | 36.2% | 1196 |
| BETR@2015-08-05 |  | 0.330% | -34.0% | 356 |
| CSU@2004-01-02 | CSU | 0.323% | -33.4% | 796 |
| AOL@2009-12-10 |  | 0.310% | -32.1% | 879 |
| CLDR@2017-04-28 |  | -0.302% | 31.2% | 883 |
| HLF@2004-12-16 | HLF | -0.301% | 31.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04486 | 71.6% | 3.2103% | -33.2% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05447 | 42.2% | -2.2997% | 23.8% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04395 | -45.5% | -1.9992% | 20.7% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09598 | 19.5% | 1.8747% | -19.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.05185 | -34.7% | -1.7980% | 18.6% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.03839 | 43.3% | 1.6632% | -17.2% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04314 | -37.6% | -1.6219% | 16.8% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | 0.10350 | 14.4% | 1.4892% | -15.4% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07141 | 20.5% | -1.4674% | 15.2% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.05180 | -28.2% | 1.4595% | -15.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: -78% of the gross P&L (58% of the absolute contributions); top 10 names: 257%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.96% against -1.02%).
- Against the market: long side -0.49% a year (Sharpe -0.10), short side -0.57% (Sharpe -0.14; positive = its names lagged the market); long share 46%. Raw: long 7.36%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.07% | 0.02 | 0.28 |
| mid | 15% | -0.16% | -0.03 | 0.38 |
| high | 91% | -0.94% | -0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.575% | 56.2% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.540% | 52.7% | 1824 |
| CLDR@2017-04-28 |  | -0.447% | 43.7% | 883 |
| CSTR@2004-01-02 |  | -0.418% | 40.8% | 1196 |
| REZI@2018-10-29 | REZI | 0.402% | -39.2% | 103 |
| ACHC@2011-11-01 | ACHC | -0.382% | 37.3% | 2266 |
| LNG@2004-01-02 | LNG | -0.364% | 35.5% | 2517 |
| CSU@2004-01-02 | CSU | 0.347% | -33.9% | 796 |
| FMI@2013-09-25 |  | -0.330% | 32.3% | 862 |
| GMS@2016-05-26 | GMS | -0.329% | 32.1% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04211 | 71.6% | 3.0142% | -29.5% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05510 | 42.2% | -2.3267% | 22.8% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.05567 | -34.7% | -1.9307% | 18.9% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04203 | 43.3% | 1.8208% | -17.8% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09151 | 19.5% | 1.7874% | -17.5% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03859 | -45.5% | -1.7552% | 17.2% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04443 | -37.6% | -1.6703% | 16.3% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07897 | 20.5% | -1.6226% | 15.9% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.06622 | 24.4% | 1.6132% | -15.8% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.08676 | 17.3% | -1.4992% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.43 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **64,297**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
